import traceback
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from google.generativeai import configure
import config

def main():
    print("Testing Embedding Models formats")
    formats = [
        "models/gemini-embedding-001",
        "models/gemini-embedding-2",
        "models/text-embedding-004",
    ]
    
    for fmt in formats:
        try:
            print(f"Testing format: {fmt}")
            m = GoogleGenerativeAIEmbeddings(model=fmt, google_api_key=config.GOOGLE_API_KEY)
            res = m.embed_query("test query")
            print(f"Success! {fmt} output length: {len(res)}\n")
            return
        except Exception as e:
            print(f"Failed {fmt}: {e}\n")

if __name__ == "__main__":
    main()
