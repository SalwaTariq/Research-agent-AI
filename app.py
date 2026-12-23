"""The web page. Run by Streamlit Cloud."""
import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")

# The API key is read from Streamlit "Secrets", never written in the code.
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings > Secrets.")
    st.stop()

with st.form("research_form"):
    topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")
    submitted = st.form_submit_button("Write report")

if submitted:
    if not topic.strip():
        st.warning("Please type a topic first.")
    else:
        st.session_state.pop("report", None)
        with st.spinner("Researching... this can take a minute or two."):
            try:
                report, sources = run_research(topic.strip(), api_key)
                st.session_state["report"] = report
                st.session_state["sources"] = sources
            except Exception as error:
                st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after you click Download.
if "report" in st.session_state:
    if not st.session_state["sources"]:
        st.warning("No web results were retrieved, so do not trust this report. Try again.")
    st.markdown(st.session_state["report"])
    st.download_button(
        "Download report",
        data=st.session_state["report"],
        file_name="research_report.md",
        mime="text/markdown",
    )
    with st.expander("Links the search tool returned"):
        for link in st.session_state["sources"]:
            st.write(link)
