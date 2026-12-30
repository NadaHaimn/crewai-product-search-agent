"""Streamlit UI for the CrewAI Product Search Multi-Agent Workflow."""

import os
from typing import List

import streamlit as st
from pydantic import BaseModel, Field

st.set_page_config(page_title="CrewAI Product Search Agent", page_icon="🤖", layout="wide")

st.title("🤖 CrewAI Product Search Multi-Agent Workflow")
st.write(
    "Runs a two-agent **CrewAI** pipeline powered by **Gemini 2.5 Flash** and **Tavily Search** to generate targeted e-commerce queries and retrieve product listings."
)

with st.sidebar:
    st.header("API Keys")
    gemini_key = st.text_input("Google Gemini API Key", type="password", value=os.getenv("GOOGLE_API_KEY", ""))
    tavily_key = st.text_input("Tavily API Key", type="password", value=os.getenv("TAVILY_API_KEY", ""))

with st.form("crew_form"):
    c1, c2 = st.columns(2)
    with c1:
        product_name = st.text_input("Product Name", value="Coffee machine for the office")
        country_name = st.text_input("Country", value="Egypt")
        language = st.selectbox("Language", ["English", "Arabic"])
    with c2:
        websites_raw = st.text_area(
            "Target Websites (one per line)",
            value="www.amazon.eg\nwww.jumia.com.eg\nwww.noon.com/egypt-en",
            height=105,
        )
        num_keywords = st.slider("Number of Search Queries", 3, 15, 6)
    run_btn = st.form_submit_button("Run CrewAI Agents", type="primary")

if run_btn:
    if not gemini_key or not tavily_key:
        st.error("Please provide both your Google Gemini API Key and Tavily API Key in the sidebar.")
        st.stop()

    os.environ["GEMINI_API_KEY"] = gemini_key
    from crewai import Agent, Crew, LLM, Process, Task
    from crewai.tools import tool
    from tavily import TavilyClient

    search_client = TavilyClient(api_key=tavily_key)

    class SuggestedSearchQueries(BaseModel):
        queries: List[str] = Field(..., description="Targeted e-commerce search queries")

    @tool
    def search_engine_tool(query: str):
        """Search the web for product listings matching the given query."""
        return search_client.search(query)

    llm = LLM(model="gemini/gemini-2.5-flash", temperature=0)

    query_agent = Agent(
        role="Search Queries Recommendation Agent",
        goal="Generate focused e-commerce search queries for product discovery.",
        backstory="Specialist in e-commerce product search optimization.",
        llm=llm,
    )
    search_agent = Agent(
        role="Search Engine Agent",
        goal="Search target websites and summarize the best matching product results.",
        backstory="Experienced procurement researcher.",
        llm=llm,
        tools=[search_engine_tool],
    )

    websites = [w.strip() for w in websites_raw.splitlines() if w.strip()]
    t1 = Task(
        description=(
            f"Generate {num_keywords} specific search queries in {language} to find '{product_name}' "
            f"in {country_name} across these websites: {websites}."
        ),
        expected_output="A JSON object containing the list of suggested search queries.",
        output_json=SuggestedSearchQueries,
        agent=query_agent,
    )
    t2 = Task(
        description="Use the search tool on the generated queries and summarize the top relevant product listings with URLs.",
        expected_output="A clean Markdown summary of top product matches and links.",
        agent=search_agent,
    )

    crew = Crew(agents=[query_agent, search_agent], tasks=[t1, t2], process=Process.sequential)
    with st.spinner("Agents are generating queries and searching..."):
        result = crew.kickoff()
    st.subheader("Agent Output")
    st.markdown(str(result))
