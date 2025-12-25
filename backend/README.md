# AI Study Assistant Backend

This directory contains the backend for the AI Study Assistant, a RAG-powered chatbot for the "Physical AI & Humanoid Robotics" book.

The backend is built with FastAPI and Gradio, designed for dual-mode operation:
- **Local Development**: A FastAPI server provides API endpoints for chat and data ingestion.
- **Production (Hugging Face)**: A Gradio UI is served directly for embedding in the frontend via an `<iframe>`.

## Technology Stack

- Python 3.10+
- FastAPI
- Gradio
- Qdrant (Vector Database)
- Cohere (for embeddings and language generation)

## File Structure

- `main.py`: The main application file containing both the FastAPI server and the Gradio UI.
- `rag.py`: Contains the core RAG (Retrieval-Augmented Generation) logic.
- `vector_store.py`: Manages interactions with the Qdrant vector database.
- `cohere_client.py`: A client for interacting with the Cohere API.
- `ingest_book.py`: Script for ingesting the book content into the vector database.
- `models.py`: Pydantic models for API requests and responses.
- `requirements.txt`: Python dependencies.
- `.env`: For storing environment variables (API keys, etc.).

## Setup

1.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Create a `.env` file** in the `backend` directory and add the following environment variables:
    ```
    COHERE_API_KEY="your_cohere_api_key"
    QDRANT_URL="your_qdrant_url"
    QDRANT_API_KEY="your_qdrant_api_key"
    COLLECTION_NAME="physical_ai_book"
    ```

## Running the Backend

### Local Development Mode

In this mode, a Uvicorn server runs the FastAPI application, which also serves the Gradio UI. The API endpoints are available for testing.

Run the following command from the `backend` directory:
```bash
uvicorn main:app --host 0.0.0.0 --port 7860 --reload
```
- The API documentation will be available at `http://127.0.0.1:7860/docs`.
- The Gradio UI will be available at `http://127.0.0.1:7860/`.

### Production Mode (Hugging Face)

For deployment on Hugging Face Spaces, the `main.py` file is executed directly. The `iface.launch()` command starts the Gradio server.

Hugging Face automatically detects the `gradio` dependency in `requirements.txt` and runs the app accordingly.

**Configuration for Hugging Face Spaces:**
- **SDK**: Gradio
- **Port**: 7860
- **Secrets**: Make sure to add your `COHERE_API_KEY`, `QDRANT_URL`, and `QDRANT_API_KEY` to the Space secrets.

## API Endpoints (for Local Development)

### `POST /ingest`

Triggers the data ingestion process. This will scrape the book content, generate embeddings, and store them in the Qdrant vector database.

- **Request Body**: None
- **Response**: `{"message": "Ingestion completed successfully"}`

### `POST /chat`

Sends a query to the chatbot and receives a response from the RAG pipeline.

- **Request Body**:
  ```json
  {
    "query": "Your question about the book"
  }
  ```
- **Response**:
  ```json
  {
    "answer": "The AI's answer based on the book.",
    "sources": [
      {
        "url": "URL of the source page",
        "title": "Title of the source page"
      }
    ]
  }
  ```
