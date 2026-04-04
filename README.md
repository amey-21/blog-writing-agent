# 🖊️ Blog Writing Agent

A multi-agent AI pipeline that takes a topic and generates a fully written, research-backed technical blog post — saved as a Markdown file. Built with LangGraph, LangChain, Groq, and Streamlit.

---

## How It Works

The agent runs a sequential pipeline of specialized nodes:

```
Router → (Research?) → Orchestrator → Workers → Reducer
```

1. **Router** — Decides if web research is needed. Classifies the topic as `closed_book` (evergreen), `hybrid` (needs some current examples), or `open_book` (latest news/events).
2. **Research** *(optional)* — Searches the web via Tavily and returns a curated list of evidence items with URLs and snippets.
3. **Orchestrator** — Plans the blog: generates a title, audience, tone, and a list of sections (tasks) with goals and bullet points.
4. **Workers** — Each section is written sequentially by the LLM using the plan and evidence. Workers run one at a time to respect Groq's free-tier rate limits.
5. **Reducer** — Merges all sections into a single Markdown file and saves it to disk.

---

## Features

- Smart routing — only fetches web research when the topic actually needs it
- Structured blog planning with per-section goals, bullets, and word targets
- Citation support — workers can inline evidence URLs for hybrid/open-book topics
- Streamlit frontend with live progress, plan viewer, evidence table, and Markdown preview
- Download the blog as `.md` or as a `.zip` bundle
- Past blogs sidebar — load any previously generated `.md` file

---

## Project Structure

```
blog-writing-agent/
├── backend.py        # LangGraph pipeline (router, research, orchestrator, workers, reducer)
├── frontend.py       # Streamlit UI
├── requirements.txt  # All dependencies (pinned)
├── .env              # API keys (not committed)
└── 1_basic.ipynb     # Notebook: basic pipeline walkthrough
└── 2_research.ipynb  # Notebook: research-enabled pipeline
└── 3_image.ipynb     # Notebook: image generation pipeline (experimental)
```

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/amey-21/blog-writing-agent.git
cd blog-writing-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up API keys

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key       # optional, needed for research mode
GOOGLE_API_KEY=your_google_api_key       # optional, needed for image generation
```

Get your keys from:
- Groq: https://console.groq.com
- Tavily: https://app.tavily.com
- Google AI Studio: https://aistudio.google.com

### 4. Run the app

```bash
streamlit run frontend.py
```

---

## Usage

1. Enter a topic in the sidebar (e.g. *"Self-Attention in Transformers"*)
2. Select the as-of date (used for recency filtering in research mode)
3. Click **Generate Blog**
4. Watch the pipeline run step by step
5. View the plan, evidence, and preview in the tabs
6. Download the result as Markdown or a zip bundle

---

## Tech Stack

| Component | Library |
|---|---|
| Agent orchestration | LangGraph |
| LLM | Groq (`llama-3.1-8b-instant`) |
| Web research | Tavily via LangChain |
| Data validation | Pydantic v2 |
| Frontend | Streamlit |
| Image generation | Google Gemini (disabled by default) |

---

## Notes

- **Free Groq tier**: The pipeline runs workers sequentially with a delay between calls to stay within Groq's 6,000 TPM free-tier limit. If you have a paid Groq account, you can switch back to parallel fanout.
- **Image generation**: The image generation subgraph (Gemini) is currently disabled to reduce token usage. It can be re-enabled in `backend.py`.
- **Model**: Using `llama-3.1-8b-instant`. The router uses plain JSON output instead of structured tool calls to work around the model's tendency to return incorrect types.

---

## License

MIT
