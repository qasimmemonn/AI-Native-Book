from fastapi import FastAPI, HTTPException
import gradio as gr
from dotenv import load_dotenv

from rag import get_rag_response
from ingest_book import ingest_book_content
from models import ChatRequest, ChatResponse

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="AI Study Assistant API",
    description="API for the AI Study Assistant chatbot.",
    version="1.0.0",
)

# -----------------------------
# FastAPI Endpoints (DEV ONLY)
# -----------------------------
@app.post("/ingest", tags=["Ingestion"])
def ingest():
    """
    Loads book content, embeds it, and stores it in the vector database.
    This is a long-running process.
    """
    try:
        ingest_book_content()
        return {"message": "Ingestion completed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
def chat(payload: ChatRequest):
    """
    Handles chat requests by querying the RAG pipeline.
    """
    try:
        query = payload.query
        rag_result = get_rag_response(query)
        return ChatResponse(
            answer=rag_result.get("answer", "No answer found."),
            sources=rag_result.get("sources", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# -----------------------------
# Gradio UI (PRODUCTION)
# -----------------------------
def gradio_chat(query: str):
    """
    The function that the Gradio interface will call.
    It directly invokes the RAG logic.
    """
    try:
        rag_result = get_rag_response(query)
        # Ensure we return a single string as expected by the 'text' output
        return rag_result.get("answer", "I am sorry, I could not find an answer.")
    except Exception as e:
        # In a production UI, we might want to log the error
        # and return a user-friendly message.
        print(f"Error in Gradio chat: {e}")
        return "An error occurred while processing your request."

# Define the Gradio interface
iface = gr.Interface(
    fn=gradio_chat,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Ask a question about Physical AI & Humanoid Robotics...",
        label="Question"
    ),
    outputs=gr.Textbox(label="Answer"),
    title="🤖 AI Study Assistant",
    description="Ask questions about the 'Physical AI & Humanoid Robotics' book. The AI will use the book's content to answer.",
    allow_flagging="never",
    theme=gr.themes.Default(primary_hue="blue", secondary_hue="neutral"),
)


# Mount the Gradio app
# This allows running both FastAPI and Gradio with a single `uvicorn` command in dev
app = gr.mount_gradio_app(app, iface, path="/")

# The following is for Hugging Face Spaces direct execution
if __name__ == "__main__":
    iface.launch(server_name="0.0.0.0", server_port=7860)