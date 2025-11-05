from dotenv import load_dotenv
load_dotenv()  # loads .env into environment

import os

# Gemini LLM config
GEMINI_MODEL = "gemini/gemini-2.0-flash"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
SERPER_SEARCH_URL = "https://google.serper.dev/search"

MAX_TEXT_CHARS = 10000  
