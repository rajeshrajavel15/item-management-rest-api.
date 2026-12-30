# Item Management REST API

A REST API built with Python and FastAPI to create, view, update, and delete items. Item data is stored in SQLite.

## Features

- Create items with a name and price
- List items or fetch one by ID
- Search items by name
- Filter items by minimum and maximum price
- Paginate results with `skip` and `limit`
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

Create a virtual environment and install the required packages:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open the interactive API docs:

```text
http://127.0.0.1:8000/docs
```

The `items.db` SQLite database file is created automatically in the project folder.

## API endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Check that the API is running |
| GET | `/about` | View API information |
| GET | `/items` | List items with optional filters and pagination |
| GET | `/items/{item_id}` | Get one item by ID |
| POST | `/items` | Create an item |
| PATCH | `/items/{item_id}` | Update selected fields |
| PUT | `/items/{item_id}` | Replace an item's name and price |
| DELETE | `/items/{item_id}` | Delete an item |

Example item data:

```json
{
  "name": "Notebook",
  "price": 4.5
}
```

Names must contain at least one character, and prices must be greater than zero.

### List filters

`GET /items` supports these optional query parameters:

- `search`: find items whose names contain the text
- `min_price`: return items at or above this price
- `max_price`: return items at or below this price
- `skip`: number of matching items to skip; defaults to `0`
- `limit`: maximum number of items to return; defaults to `10` and cannot exceed `100`

Example:

```text
/items?search=Notebook&min_price=5&max_price=10&skip=0&limit=10
```

## Run tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Live demo

[Open the interactive API documentation](https://item-management-rest-api-lezq.onrender.com/docs)