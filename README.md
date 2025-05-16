# MultiDocQA

A FastAPI-based backend for answering questions from uploaded documents using a custom DocQA module.

## Features

- Upload a document and ask a question about its content.
- Returns an answer using the `DocQA` class.
- CORS enabled for frontend integration.

## Requirements

- Python 3.8+
- [FastAPI](https://fastapi.tiangolo.com/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [uvicorn](https://www.uvicorn.org/) (for running the server)
- Your custom `base_app.py` with a `DocQA` class.

## Setup

1. **Clone the repository:**
    ```sh
    git clone https://github.com/yourusername/MultiDocQA.git
    cd MultiDocQA
    ```

2. **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

3. **Create a `.env` file** (if needed for your `DocQA` logic).

4. **Run the server:**
    ```sh
    uvicorn app:app --reload
    ```

## API Usage

### POST `/ask`

- **Form Data:**
  - `file`: The document file to upload (PDF, DOCX, etc.).
  - `question`: The question to ask about the document.

- **Response:**
    - `{"answer": "..."}` on success
    - `{"error": "..."}` on error

#### Example (using `curl`):

```sh
curl -F "file=@yourdoc.pdf" -F "question=What is the summary?" http://localhost:8000/ask
```

## Notes

- Adjust CORS settings in `app.py` for production.
- Ensure your `base_app.py` contains the required `DocQA` class.
