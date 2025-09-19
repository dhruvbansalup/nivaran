# Nivaran Backend

This document explains the structure of the Nivaran backend application.

## Project Structure

```
backend/
├── app.py                  # Main application entry point
├── .env                    # Environment variables
├── .dockerignore           # Docker ignore file
├── dockerfile              # Dockerfile for containerization
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── application/
│   ├── __init__.py
│   ├── config.py           # Configuration settings
│   ├── api/                # API endpoints
│   ├── models/             # Data Models
│   ├── schemas/            # Data validation schemas
│   ├── services/           # Business logic
│   └── utils/              # Utility functions
│   └── middleware/         # Custom middlewares
```