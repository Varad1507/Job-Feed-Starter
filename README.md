# Job Feed Starter – Backend Implementation

A Python-based job feed that cleans and filters job listings for freshers.

## Features
- Case-insensitive city normalization.
- Duplicate job removal.
- Experience-based fresher filtering.
- Search by city and job title.
- Newest-first sorting.
- REST-style HTTP endpoint returning JSON.

## Setup
Activate your Python virtual environment and install pytest:

```bash
pip install pytest
```

## Run Tests
```bash
pytest -q
```

## Run the API
```bash
python -m jobfeed.api
```

The API runs locally at `http://localhost:8000`.

### Example Request
```text
http://localhost:8000/jobs?city=Pune&q=analyst
```

The endpoint returns matching job listings in JSON format.

To include experienced jobs:
```text
http://localhost:8000/jobs?city=Pune&q=analyst&fresher_only=false
```