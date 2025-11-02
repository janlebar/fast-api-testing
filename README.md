# FastAPI with Pytest

This project is set up with FastAPI and Pydantic, ready for pytest testing.

## Installation

Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

```bash
uvicorn app.main:app --reload
```

## Running Tests

Run all tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

Run tests with coverage:
```bash
pytest --cov=app
```

## Project Structure

```
.
├── app/
│   └── main.py          # FastAPI application
├── tests/
│   └── test_main.py     # Test files
├── requirements.txt     # Dependencies
└── pytest.ini          # Pytest configuration
```

