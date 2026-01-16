# Execution API - FastAPI Backend

A RESTful API built with FastAPI for managing execution entities.

## Features

- Create executions
- Get all executions
- Get execution by ID
- Update executions
- Delete executions
- CORS enabled for frontend integration

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Create Execution
- **POST** `/api/executions`
- Body: `{"name": "string", "status": "string", "description": "string"}`

### Get All Executions
- **GET** `/api/executions`

### Get Execution by ID
- **GET** `/api/executions/{id}`

### Update Execution
- **PUT** `/api/executions/{id}`
- Body: `{"name": "string", "status": "string", "description": "string"}`

### Delete Execution
- **DELETE** `/api/executions/{id}`

## Status Values

Supported status values:
- `pending`
- `running`
- `completed`
- `failed`
