# 🤖 CrewAI Product Search Multi-Agent Workflow

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NadaHaimn/crewai-product-search-agent/blob/main/CrewAI_Search_Agents_v1.ipynb)

A two-agent **CrewAI** workflow powered by **Gemini 2.5 Flash** (`litellm` + `google-genai`) and **Tavily Search** that generates targeted e-commerce queries and retrieves product listings across regional shopping sites, complete with a **Streamlit** web interface and Colab notebook.

## Repository Contents

| File | Description |
| --- | --- |
| [`app.py`](app.py) | Interactive Streamlit web UI for configuring product, country, target websites, and API keys |
| [`CrewAI_Search_Agents_v1.ipynb`](CrewAI_Search_Agents_v1.ipynb) | Updated Google Colab notebook using `gemini/gemini-2.5-flash` and `TavilyClient` |
| [`requirements.txt`](requirements.txt) | Validated Python dependencies (`streamlit`, `crewai[tools]`, `litellm`, `google-genai`, `tavily-python`, `pydantic`) |

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Provide your **Google Gemini API Key** (`GOOGLE_API_KEY`) and **Tavily API Key** (`TAVILY_API_KEY`) in the sidebar or as environment variables / Streamlit Secrets.
