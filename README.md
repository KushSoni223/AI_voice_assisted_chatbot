# AI Voice Assistant

The existing terminal assistant still runs with `python -m app.main`. The web
version adds a FastAPI backend and a separate Next.js frontend.

## Run the web app

1. Set `GEMINI_API_KEY` in `.env` at the project root.
2. Start the API from the project root:

   ```bash
   ./venv/bin/uvicorn app.api:app --reload
   ```

3. In another terminal, start the frontend:

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

Open `http://localhost:3000`. The frontend uses browser speech recognition for
voice input when supported; typed input is always available. Assistant audio is
streamed from `POST /api/chat/stream`.

Set `NEXT_PUBLIC_API_URL` in `frontend/.env.local` to use an API running at a
different address.
