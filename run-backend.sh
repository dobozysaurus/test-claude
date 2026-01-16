#!/bin/bash

echo "Starting FastAPI Backend..."
echo "API will be available at: http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""

cd backend
uvicorn main:app --reload
