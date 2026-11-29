# User Management REST API

A lightweight, fast RESTful API built with **FastAPI**, **SQLAlchemy**, and **Pydantic** for registering and retrieving users with duplicate email validation and automatic timestamp generation.

---

## Features

- **User Registration (`POST /add_users`):** Validates incoming user payloads with Pydantic, checks for duplicate Gmail addresses, and persists new user records with automatic `created_at` timestamps.
- **User Retrieval (`GET /data`):** Fetches all registered users from the database.
- **Duplicate Prevention:** Enforces unique Gmail checks before insertion and returns `409 Conflict` when an email is already registered.
- **Database Session Management:** Uses FastAPI dependency injection (`Depends(get_db)`) with automatic transaction rollback on database errors.

---

## Tech Stack

- **Framework:** FastAPI
- **ORM:** SQLAlchemy (2.0 style `select()`)
- **Validation:** Pydantic
- **Server:** Uvicorn

---

## Project Structure

```text
.
├── main.py              # FastAPI app, routes, and dependency injection
├── database_models.py   # SQLAlchemy engine, SessionLocal, and User ORM model
├── schemas.py           # Pydantic request/response schemas
└── README.md            # Project documentation
