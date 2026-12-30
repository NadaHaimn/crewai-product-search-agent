# 🤖 CrewAI Product Search Multi-Agent Workflow

A two-agent **CrewAI** workflow powered by **Gemini 2.5 Flash** and **Tavily Search** that generates targeted e-commerce queries and retrieves product listings across regional shopping sites, complete with a **Streamlit** web interface and Colab notebook.

## Contents
- [`app.py`](app.py) — Interactive Streamlit web UI to configure target websites, product name, country, and API keys, and run the multi-agent crew.
- [`CrewAI_Search_Agents_v1.ipynb`](CrewAI_Search_Agents_v1.ipynb) — Updated Google Colab notebook using `gemini/gemini-2.5-flash` and `TavilyClient`.
- [`requirements.txt`](requirements.txt) — Python dependencies.

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Provide your **Google Gemini API Key** (`GOOGLE_API_KEY`) and **Tavily API Key** (`TAVILY_API_KEY`) in the sidebar or environment variables.
