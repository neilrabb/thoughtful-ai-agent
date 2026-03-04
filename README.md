# Thoughtful AI Support Agent

A conversational customer support agent for Thoughtful AI, built with [Streamlit](https://streamlit.io) and the [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python).

The agent answers questions about Thoughtful AI's healthcare automation products using **hardcoded, verbatim responses** for known topics and falls back to Claude for everything else.

---

## Deploy on Replit (recommended)

1. Go to [replit.com](https://replit.com) and create a new Repl — choose **"Import from GitHub"** and paste your repo URL (or upload the files manually via **"Import from ZIP"**).
2. Open the **Secrets** tab (padlock icon in the left sidebar) and add:
   - Key: `OPENAI_API_KEY`
   - Value: your key from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
3. Click **Run** — Replit installs dependencies and starts the app automatically.
4. The live URL appears at the top of the webview pane (format: `https://<repl-name>.<username>.repl.co`).

> The `.replit`, `replit.nix`, and `.streamlit/config.toml` files in this repo handle all server configuration automatically.

---

## Run Locally

### 1. Prerequisites

- Python 3.9+
- An [Anthropic API key](https://console.anthropic.com/)

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your API key

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### 4. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8080**.

---

## Project Structure

```
thoughtful-ai-agent/
├── app.py                  # Streamlit chat UI
├── agent.py                # Claude API integration (streaming)
├── data.py                 # Hardcoded Q&A dataset
├── requirements.txt
├── .replit                 # Replit run configuration
├── replit.nix              # Replit Nix environment
├── .streamlit/config.toml  # Streamlit server settings
└── README.md
```

## How It Works

1. **Predefined answers** — The hardcoded Q&A dataset (`data.py`) is injected into Claude's system prompt. Claude is instructed to return these answers verbatim when a user's question matches.

2. **LLM fallback** — For questions outside the predefined dataset, Claude answers from its general knowledge.

3. **Streaming** — Responses stream token-by-token for a responsive feel.

4. **Error handling** — Authentication, rate limit, connection, and unexpected errors are caught and shown as user-friendly messages.

---

## Predefined Topics

| Agent | Question |
|-------|----------|
| EVA   | What does the eligibility verification agent do? |
| CAM   | What does the claims processing agent do? |
| PHIL  | How does the payment posting agent work? |
| —     | Tell me about Thoughtful AI's Agents |
| —     | What are the benefits of using Thoughtful AI's agents? |
