# Item Management REST API

A REST API built with Python and FastAPI to create, view, update, and delete items. It stores item data in SQLite.

## Features

- Create items with a name and price
- List items or fetch one by ID
- Partially update an item with PATCH
- Replace an item with PUT
- Delete an item
- Validate item names and prices
- Run automated endpoint tests

## Technologies

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pytest

## Run locally

Create and activate a virtual environment, then install the packages:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn sqlalchemy pytest httpx

## Live demo

Interactive API docs: https://item-management-rest-api-lezq.onrender.com/docs