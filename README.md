# LOBB URL Shortener

A simple URL shortening REST API built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- Create a short URL from a valid URL
- Generate a unique 6-character short code
- Store URL mappings in PostgreSQL
- Redirect short URLs to their original URLs
- Track click counts
- Validate incoming URLs
- Return 404 for unknown short codes
- Automated tests using pytest
- Interactive API documentation using Swagger UI

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Psycopg
- Pydantic
- Pytest
- Uvicorn

## Project Structure

```text
lobb-url-shortener/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── base.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── url.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── url.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── url_service.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── short_code.py
│
├── tests/
│   ├── __init__.py
│   └── test_urls.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md