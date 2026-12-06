import google.generativeai as genai
from rag import model # Re-use the configured Gemini model

def run_analyst(context: str, query: str):
    prompt = f"""You are the Analyst Agent. Based strictly on this document context: {context}
    Answer the user's query: {query}
    Keep it clear, factual, and highlight the main data points."""
    response = model.generate_content(prompt)
    return response.text

def run_skeptic(analyst_response: str):
    prompt = f"""You are the Skeptic Agent. Critique this analysis:
    {analyst_response}
    Find potential flaws, point out missing edge cases, and ask hard questions about these findings. Be critical but constructive."""
    response = model.generate_content(prompt)
    return response.text

def run_synthesizer(query: str, analyst_response: str, skeptic_response: str):
    prompt = f"""You are the Synthesizer Agent. The user asked: {query}
    Analyst findings: {analyst_response}
    Skeptic critique: {skeptic_response}
    Provide a final, balanced executive summary that resolves the critique and gives the user a definitive answer."""
    response = model.generate_content(prompt)
    return response.text