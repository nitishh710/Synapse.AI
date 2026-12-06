Markdown
#  Synapse.AI - Multi-Agent Research Sandbox

**Built for Hack Cats 2026** 
*Opted into: Best Overall Hack & [MLH] Best Use of Gemini API*

## 📖 Elevator Pitch
Analyzing complex research papers, financial reports, or dense documentation usually means relying on a single AI chatbot that might miss nuances or hallucinate facts. **Synapse.AI** fixes this by utilizing a swarm of specialized Gemini AI agents that concurrently analyze, critique, and synthesize documents in real-time.

## ✨ How It Works
Users upload a PDF, which is instantly chunked and embedded into a local ChromaDB vector space. When a query is submitted, a WebSocket connection orchestrates three distinct AI personas:
1. **The Analyst:** Retrieves RAG context and summarizes primary findings.
2. **The Skeptic:** Reviews the Analyst's output, actively searching for methodological flaws, biases, or edge cases.
3. **The Synthesizer:** Resolves the debate between the Analyst and Skeptic into a highly accurate, balanced executive summary.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, WebSockets (Asynchronous streaming)
* **AI & Orchestration:** Google Gemini 1.5 Flash API
* **Vector Database (RAG):** ChromaDB, PyPDF
* **Frontend:** Vanilla JavaScript, HTML5, Tailwind CSS

## 🚀 Run It Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/nitishh710/Synapse-AI.git](https://github.com/nitishh710/Synapse-AI.git)
   cd Synapse-AI
Set up the virtual environment and install dependencies:

Bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Add your Gemini API Key:
Create a .env file in the root directory and add: GEMINI_API_KEY=your_key_here

Start the backend:

Bash
cd backend
uvicorn main:app --reload
Serve the frontend:
Open a new terminal, navigate to /frontend, and run python -m http.server 3000. Open http://localhost:3000 in your browser.
