# 🤖 Auto-SDR — Autonomous Sales Development Agent

A multi-agent system built with LangGraph that researches a company,
finds a decision maker, and writes a personalized cold email — fully autonomously.

## Architecture

```
Supervisor → Researcher → Contact Finder → Email Writer → Critic → Subject Writer
                                                ↑               |
                                                └───────────────┘ (rewrite loop)
```

## Setup

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your API keys
```

## API Keys needed
- GROQ_API_KEY → https://console.groq.com
- TAVILY_API_KEY → https://app.tavily.com
- APOLLO_API_KEY → https://apollo.io
- LANGCHAIN_API_KEY → https://smith.langchain.com (optional, for tracing)

## Run

**Single company (CLI):**
```bash
python main.py "Notion"
```

**Batch mode:**
```bash
python main.py --batch companies.csv
```
CSV format: one column named `company`

**Streamlit UI:**
```bash
streamlit run ui.py
```

## Stack
- LangGraph — agent orchestration
- Groq (Llama 3.3 70B) — LLM
- Tavily — web search
- Apollo.io — contact enrichment
- Streamlit — UI
- LangSmith — tracing