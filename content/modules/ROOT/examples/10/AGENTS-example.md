# Project Context

This is a Python REST API project using FastAPI and SQLAlchemy.

## Coding Standards
- Use type hints on all functions
- Write docstrings for public functions
- Use async/await for database operations
- Follow PEP 8 naming conventions

## Architecture
- `src/` contains application code
- `tests/` contains pytest test files
- `alembic/` contains database migrations

## Known Issues
- The user authentication module needs rate limiting (TODO)
- Database connection pooling is not yet configured
