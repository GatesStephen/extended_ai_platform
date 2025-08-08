# Extended AI Platform

## Setup

1. Create virtual environment:
   python3 -m venv venv
   source venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Run server:
   uvicorn server.main:app --host 0.0.0.0 --port 8000

## Usage

- Visit http://localhost:8000/docs for API docs
- POST /generate with JSON body {"prompt": "your text"} to get AI-generated text.
