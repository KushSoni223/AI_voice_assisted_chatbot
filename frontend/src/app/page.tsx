"use client";

import { FormEvent, useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";

interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
}

interface RecognitionResultEvent {
  resultIndex: number;
  results: ArrayLike<ArrayLike<{ transcript: string }>>;
}

interface SpeechRecognitionLike {
  lang: string;
  interimResults: boolean;
  onresult: ((event: RecognitionResultEvent) => void) | null;
  onerror: ((event: { error: string }) => void) | null;
  onend: (() => void) | null;
  start(): void;
  stop(): void;
}

type SpeechWindow = Window & {
  SpeechRecognition?: new () => SpeechRecognitionLike;
  webkitSpeechRecognition?: new () => SpeechRecognitionLike;
};

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

function decodeHeader(value: string | null): string {
  if (!value) return "";
  const bytes = Uint8Array.from(atob(value), (character) =>
    character.charCodeAt(0),
  );
  return new TextDecoder().decode(bytes);
}

export default function Home() {
  const [text, setText] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [status, setStatus] = useState("Ready");
  const [busy, setBusy] = useState(false);
  const [listening, setListening] = useState(false);
  const audioRef = useRef<HTMLAudioElement>(null);
  const recognitionRef = useRef<SpeechRecognitionLike | null>(null);
  const threadIdRef = useRef<string | null>(null);
  const conversationEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    conversationEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const message = text.trim();
    if (!message || busy) return;

    setMessages((current) => [
      ...current,
      { id: crypto.randomUUID(), role: "user", content: message },
    ]);
    setBusy(true);
    setStatus("Thinking…");

    try {
      threadIdRef.current ??= crypto.randomUUID();
      const response = await fetch(`${apiUrl}/api/chat/stream`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: message, thread_id: threadIdRef.current }),
      });

      if (!response.ok || !response.body) {
        throw new Error(`The assistant returned an error (${response.status}).`);
      }

      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: decodeHeader(response.headers.get("X-Assistant-Response")),
        },
      ]);
      setText("");
      setStatus("Streaming voice response…");
      await playResponse(response);
      setStatus("Ready");
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Request failed.");
    } finally {
      setBusy(false);
    }
  }

  async function playResponse(response: Response) {
    const audio = audioRef.current;
    if (!audio || !response.body) return;
    const mediaType = response.headers.get("Content-Type") ?? "audio/mpeg";

    if (
      typeof MediaSource !== "undefined" &&
      MediaSource.isTypeSupported(mediaType)
    ) {
      const mediaSource = new MediaSource();
      const objectUrl = URL.createObjectURL(mediaSource);
      audio.src = objectUrl;
      await new Promise<void>((resolve, reject) => {
        mediaSource.addEventListener("sourceopen", () => resolve(), {
          once: true,
        });
        mediaSource.addEventListener(
          "error",
          () => reject(new Error("Audio playback is not supported.")),
          { once: true },
        );
      });

      const sourceBuffer = mediaSource.addSourceBuffer(mediaType);
      const reader = response.body!.getReader();
      const queue: Uint8Array[] = [];
      let finished = false;
      let started = false;

      const appendNext = () => {
        if (sourceBuffer.updating) return;
        const next = queue.shift();
        if (next) {
          const mediaBuffer = new ArrayBuffer(next.byteLength);
          new Uint8Array(mediaBuffer).set(next);
          sourceBuffer.appendBuffer(mediaBuffer);
          if (!started) {
            started = true;
            void audio.play().catch(() => setStatus("Press play to hear audio."));
          }
        } else if (finished && mediaSource.readyState === "open") {
          mediaSource.endOfStream();
        }
      };

      sourceBuffer.addEventListener("updateend", appendNext);
      audio.addEventListener(
        "ended",
        () => URL.revokeObjectURL(objectUrl),
        { once: true },
      );

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        queue.push(value);
        appendNext();
      }
      finished = true;
      appendNext();
      return;
    }

    const reader = response.body.getReader();
    const chunks: BlobPart[] = [];
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      chunks.push(value);
    }
    const objectUrl = URL.createObjectURL(new Blob(chunks, { type: mediaType }));
    audio.src = objectUrl;
    audio.addEventListener(
      "ended",
      () => URL.revokeObjectURL(objectUrl),
      { once: true },
    );
    await audio.play();
  }

  function toggleListening() {
    if (listening) {
      recognitionRef.current?.stop();
      return;
    }

    const speechWindow = window as SpeechWindow;
    const Recognition =
      speechWindow.SpeechRecognition ?? speechWindow.webkitSpeechRecognition;
    if (!Recognition) {
      setStatus("Voice input is not supported in this browser.");
      return;
    }

    const recognition = new Recognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.onresult = (event) => {
      const transcript = Array.from(event.results)
        .slice(event.resultIndex)
        .map((result) => result[0].transcript)
        .join(" ");
      setText((current) => `${current} ${transcript}`.trim());
    };
    recognition.onerror = (event) => setStatus(`Microphone: ${event.error}`);
    recognition.onend = () => {
      setListening(false);
      recognitionRef.current = null;
      setStatus("Ready");
    };

    recognitionRef.current = recognition;
    setListening(true);
    setStatus("Listening…");
    recognition.start();
  }

  return (
    <main className="shell">
      <section className="assistant">
        <div className="eyebrow">VOICE ASSISTANT</div>
        <h1>A little more human.</h1>
        <p className="intro">
          Ask a question by voice or text. Your reply will speak as it streams.
        </p>

        <div
          className={`conversation${messages.length ? " has-messages" : ""}`}
          aria-live="polite"
        >
          {messages.length === 0 ? (
            <div className="empty-state">
              <span className="orb" aria-hidden="true" />
              <p>Your next conversation starts here.</p>
            </div>
          ) : (
            messages.map((message) => (
              <article
                className={`chat-message ${message.role}`}
                key={message.id}
              >
                <div className="message-label">
                  {message.role === "user" ? "You" : "Assistant"}
                </div>
                <div className="message-content">
                  {message.role === "assistant" ? (
                    <div className="answer">
                      <ReactMarkdown>{message.content}</ReactMarkdown>
                    </div>
                  ) : (
                    message.content
                  )}
                </div>
              </article>
            ))
          )}
          {busy && messages[messages.length - 1]?.role === "user" && (
            <div className="thinking" role="status">Thinking…</div>
          )}
          <div ref={conversationEndRef} />
        </div>

        <form className="composer" onSubmit={submit}>
          <label className="sr-only" htmlFor="message">
            Your message
          </label>
          <textarea
            id="message"
            value={text}
            onChange={(event) => setText(event.target.value)}
            placeholder="Ask me anything…"
            rows={2}
            maxLength={5000}
          />
          <div className="actions">
            <button
              className={`mic-button${listening ? " active" : ""}`}
              type="button"
              onClick={toggleListening}
              aria-label={listening ? "Stop voice input" : "Start voice input"}
            >
              {listening ? "Stop listening" : "Use voice"}
            </button>
            <button className="send-button" type="submit" disabled={busy || !text.trim()}>
              {busy ? "Working…" : "Send"}
            </button>
          </div>
        </form>

        <div className="status" role="status">{status}</div>
        <audio ref={audioRef} controls className="audio-player" />
      </section>
    </main>
  );
}
