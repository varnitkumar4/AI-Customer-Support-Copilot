
from dotenv import load_dotenv
import os

load_dotenv()

# First, read API key from local .env file
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# If not found, read from Streamlit Cloud Secrets
if not GROQ_API_KEY:
    try:
        import streamlit as st
        GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
    except Exception:
        GROQ_API_KEY = None

# Raise a clear error if API key is missing
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Add it to .env or Streamlit Cloud Secrets."
    )
