# AI Research Agent

A single CrewAI agent that searches the web (DuckDuckGo) and writes a research report.
Built with Streamlit and Groq (`openai/gpt-oss-120b`).

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. Create an app at https://share.streamlit.io with `app.py` as the main file.
3. In Advanced settings choose Python 3.12 and add this secret:

```
GROQ_API_KEY = "your_key_here"
```

AI reports can contain mistakes. Check important facts against the sources.
