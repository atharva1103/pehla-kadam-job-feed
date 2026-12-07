# Pehla Kadam – Job Feed API

A small job search API built as part of the Beep engineering assignment. It helps users find fresher-friendly job listings and filter them by city or role.

## What it does

- Shows fresher-friendly job listings by default.
- Filters jobs by city.
- Searches job titles using a keyword.
- Can also return jobs that require experience.
- Handles common city name variations.
- Removes duplicate listings.
- Shows the newest job posts first.

## Getting started

Clone the repository and open the project folder.

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API usage

| Endpoint | Purpose |
|---|---|
| `GET /` | Check whether the API is running |
| `GET /jobs` | Get fresher jobs |
| `GET /jobs?city=Pune` | Get jobs in Pune |
| `GET /jobs?q=analyst` | Search by job title |
| `GET /jobs?fresher_only=false` | Include experienced roles |

You can combine filters too:

`GET /jobs?city=Pune&q=developer`

## API documentation

FastAPI provides interactive API documentation at:

`http://127.0.0.1:8000/docs`

## Running tests

Run the tests from the project folder:

```bash
python -m pytest -q
```