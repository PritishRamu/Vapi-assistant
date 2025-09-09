# main.py
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Dict, Any

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# --- 1. SETUP ---
DB_PATH = "vapi_db"

# Initialize embeddings and ChromaDB from the persisted directory
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
db = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)

# Initialize the Language Model we will use
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Define the RAG prompt template
PROMPT_TEMPLATE = """
Answer the question based only on the following context:

{context}

---
Question: {question}
"""

# --- 2. FASTAPI APP ---
app = FastAPI()

# --- 3. Pydantic Models for OpenAI-compatible Payloads ---
# This defines the structure of the incoming request from Vapi
class OpenAIMessage(BaseModel):
    role: str
    content: str

class OpenAIRequest(BaseModel):
    model: str
    messages: List[OpenAIMessage]
    stream: bool = False

# This defines the structure of the response we must send back
class Choice(BaseModel):
    message: OpenAIMessage
    index: int = 0
    finish_reason: str = "stop"

class OpenAIResponse(BaseModel):
    id: str = "chatcmpl-123" # Dummy ID
    object: str = "chat.completion"
    created: int = 1677652288 # Dummy timestamp
    model: str = "gpt-4o"
    choices: List[Choice]

# --- 4. API ENDPOINT ---
# Note: We change the endpoint path to "/" because some platforms
# send requests to the base URL when a custom URL is provided.
@app.post("/chat/completions")
async def handle_llm_request(payload: OpenAIRequest):
    """
    This endpoint mimics the OpenAI Chat Completions API.
    Vapi will send its requests here.
    """
    # Extract the last user message from the payload
    user_query = payload.messages[-1].content
    print(f"Received user query: {user_query}")

    # --- 5. RAG LOGIC ---
    # Retrieve relevant documents from ChromaDB
    retrieved_docs = db.similarity_search(query=user_query, k=3)
    context_text = "\n\n---\n\n".join([doc.page_content for doc in retrieved_docs])
    print(f"Retrieved context: \n{context_text}")
    
    # Construct the prompt for the LLM
    prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    prompt = prompt_template.format(context=context_text, question=user_query)
    
    # Generate the response using the LLM
    response_text = llm.invoke(prompt).content
    print(f"Generated response: {response_text}")

    # Format the response to be OpenAI-compatible
    assistant_message = OpenAIMessage(role="assistant", content=response_text)
    choice = Choice(message=assistant_message)
    return OpenAIResponse(choices=[choice])