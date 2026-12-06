from fastapi import FastAPI, UploadFile, File, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import asyncio
from rag import ingest_pdf, retrieve_context
from agents import run_analyst, run_skeptic, run_synthesizer
app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Save the uploaded PDF temporarily
    os.makedirs("../uploads", exist_ok=True)
    file_path = f"../uploads/{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process and store in ChromaDB
    chunks = ingest_pdf(file_path)
    return {"message": f"Successfully embedded {chunks} pages into ChromaDB."}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            query = await websocket.receive_text()
            await websocket.send_text(f"System: Received query '{query}'. Fetching document context...")
            
            # 1. Retrieve Context from ChromaDB
            context = retrieve_context(query)
            
            # 2. Analyst Agent works
            await websocket.send_text("System: Analyst is thinking...")
            await asyncio.sleep(0.1) # Tiny pause for UI effect
            analyst_res = run_analyst(context, query)
            await websocket.send_text(f"Analyst:\n{analyst_res}")
            
            # 3. Skeptic Agent critiques
            await websocket.send_text("System: Skeptic is reviewing...")
            await asyncio.sleep(0.1)
            skeptic_res = run_skeptic(analyst_res)
            await websocket.send_text(f"Skeptic:\n{skeptic_res}")
            
            # 4. Synthesizer Agent finalizes
            await websocket.send_text("System: Synthesizer is finalizing...")
            await asyncio.sleep(0.1)
            final_res = run_synthesizer(query, analyst_res, skeptic_res)
            await websocket.send_text(f"Synthesizer:\n{final_res}")
            
            await websocket.send_text("System: Workflow complete. Ready for next query.")
            
    except Exception as e:
        print(f"WebSocket disconnected: {e}")