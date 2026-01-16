# Execution Manager - Angular Frontend

An Angular application for managing executions through a RESTful API.

## Features

- View all executions
- Create new executions
- Update existing executions
- Delete executions
- Responsive UI with status badges

## Setup

1. Install dependencies:
```bash
npm install
```

2. Make sure the backend is running at `http://localhost:8000`

3. Start the development server:
```bash
npm start
```

The application will be available at `http://localhost:4200`

## Project Structure

```
src/
├── app/
│   ├── models/
│   │   └── execution.model.ts    # TypeScript interfaces
│   ├── services/
│   │   └── execution.service.ts  # API service
│   ├── app.component.ts          # Main component logic
│   ├── app.component.html        # Main component template
│   └── app.component.css         # Component styles
├── index.html                     # Entry HTML
├── main.ts                        # Application bootstrap
└── styles.css                     # Global styles
```

## Usage

1. Click "Create New Execution" to add a new execution
2. Fill in the name, status, and optional description
3. Click "Create" to save
4. Use "Edit" to modify an existing execution
5. Use "Delete" to remove an execution

## Status Options

- Pending (yellow)
- Running (blue)
- Completed (green)
- Failed (red)
