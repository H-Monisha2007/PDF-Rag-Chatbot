import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

def test_embedding(model_name):
    print(f"Testing model: {model_name}")
    try:
        embeddings = GoogleGenerativeAIEmbeddings(model=model_name)
        vector = embeddings.embed_query("Hello world")
        print(f"Success! Vector length: {len(vector)}")
    except Exception as e:
        print(f"Error with {model_name}: {e}")

test_embedding("models/text-embedding-004")
test_embedding("text-embedding-004")
test_embedding("models/embedding-001")
test_embedding("embedding-001")
