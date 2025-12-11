# Simple Search Engine

A simple yet powerful search engine built with Python (FastAPI) for the backend and vanilla JavaScript for the frontend. This project implements basic search functionality with TF-IDF ranking.

## Features

- Full-text search with relevance ranking
- TF-IDF algorithm for document scoring
- Simple and clean user interface
- Responsive design that works on mobile and desktop
- Sample dataset included for testing

## Project Structure

```
search-engine/
├── backend/               # Backend server
│   ├── app/              
│   │   └── main.py       # FastAPI application
│   ├── search/           
│   │   ├── __init__.py
│   │   ├── preprocess.py # Text preprocessing
│   │   └── indexer.py    # Search index and ranking
│   └── data/             
│       └── sample_documents.json  # Sample data
└── frontend/             # Frontend files
    ├── index.html        # Main HTML file
    ├── styles.css        # Styling
    └── app.js            # Frontend JavaScript
```

## Prerequisites

- Python 3.8+
- Node.js (for serving the frontend, or use any static file server)
- pip (Python package manager)

## Installation

1. **Clone the repository**
   ```bash
   git clone [your-repo-url]
   cd search-engine
   ```

2. **Set up the backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Install NLTK data**
   ```python
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```

## Running the Application

1. **Start the backend server**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```
   The backend will be available at `http://localhost:8000`

2. **Serve the frontend**
   You can use any static file server to serve the frontend. For example, using Python's built-in server:
   ```bash
   cd frontend
   python -m http.server 3000
   ```
   The frontend will be available at `http://localhost:3000`

## Using the Search Engine

1. Open your browser and navigate to `http://localhost:3000`
2. Enter your search query in the search box
3. Press Enter or click the Search button
4. View the search results with relevance scores

## API Endpoints

- `GET /` - Welcome message
- `POST /search` - Search endpoint
  - Request body: `{"query": "your search term", "top_k": 10}`
  - Response: `{"status": "success", "results": [...]}`

## Customization

### Adding Your Own Documents

1. Edit or replace `backend/data/sample_documents.json` with your own documents in the following format:
   ```json
   [
     {
       "id": "unique_id",
       "title": "Document Title",
       "content": "Document content goes here...",
       "url": "optional-url"
     }
   ]
   ```

2. Restart the backend server to rebuild the index

### Modifying the UI

- Edit files in the `frontend` directory:
  - `index.html` - HTML structure
  - `styles.css` - Styling
  - `app.js` - Frontend logic

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Built with FastAPI and NLTK
- Inspired by modern search engine UIs
- Sample data is for demonstration purposes only
