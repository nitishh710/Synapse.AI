import os
import google.generativeai as genai
from chromadb import PersistentClient
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize Gemini Model 
model = genai.GenerativeModel('gemini-3.5-flash-lite') 

# Initialize ChromaDB in the root directory (so it gets ignored by .gitignore)
client = PersistentClient(path="../chroma_db")
collection = client.get_or_create_collection(name="research_papers")

def ingest_pdf(file_path: str):
    reader = PdfReader(file_path)
    text_chunks = []
    
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            # Chunking by page to save time, storing in list
            text_chunks.append({"id": f"page_{i}", "text": text})
    
    # Insert chunks into ChromaDB
    for chunk in text_chunks:
        collection.upsert(
            documents=[chunk["text"]],
            ids=[chunk["id"]]
        )
    return len(text_chunks)

def retrieve_context(query: str, n_results=3):
    # Search ChromaDB for chunks matching the query
    results = collection.query(query_texts=[query], n_results=n_results)
    if results['documents'] and results['documents'][0]:
        return " ".join(results['documents'][0])
    return "No relevant document context found."