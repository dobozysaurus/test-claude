# Execution Manager

A full-stack application for managing executions with a FastAPI backend and Angular frontend.

## Project Structure

```
.
├── backend/          # FastAPI REST API
│   ├── main.py       # API endpoints
│   ├── models.py     # Data models
│   ├── schemas.py    # Pydantic schemas
│   ├── database.py   # In-memory database
│   └── requirements.txt
└── frontend/         # Angular application
    ├── src/
    │   ├── app/
    │   │   ├── models/
    │   │   ├── services/
    │   │   └── app.component.*
    │   ├── index.html
    │   ├── main.ts
    │   └── styles.css
    └── package.json
```

## Features

- **Create** executions with name, status, and description
- **Read** all executions or get a specific execution by ID
- **Update** existing executions
- **Delete** executions
- Responsive UI with color-coded status badges
- RESTful API with automatic documentation

## Quick Start

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Start the Angular development server:
```bash
npm start
```

The application will be available at `http://localhost:4200`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/executions` | Create a new execution |
| GET | `/api/executions` | Get all executions |
| GET | `/api/executions/{id}` | Get execution by ID |
| PUT | `/api/executions/{id}` | Update an execution |
| DELETE | `/api/executions/{id}` | Delete an execution |

## Execution Entity

```json
{
  "id": 1,
  "name": "Test Execution",
  "status": "pending",
  "description": "Optional description",
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00"
}
```

### Status Values
- `pending` - Execution is waiting to start
- `running` - Execution is in progress
- `completed` - Execution finished successfully
- `failed` - Execution encountered an error

## Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Angular 17** - Frontend framework
- **TypeScript** - Type-safe JavaScript
- **RxJS** - Reactive programming
- **HttpClient** - HTTP requests

## Development

The backend uses an in-memory database for simplicity. Data will be lost when the server restarts. For production use, integrate a proper database like PostgreSQL or MongoDB.

CORS is configured to allow requests from `http://localhost:4200` (Angular dev server).
