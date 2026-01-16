from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from schemas import ExecutionCreate, ExecutionUpdate, ExecutionResponse
from database import db

app = FastAPI(title="Execution API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"message": "Welcome to Execution API"}


@app.post("/api/executions", response_model=ExecutionResponse, status_code=201)
def create_execution(execution: ExecutionCreate):
    """Create a new execution"""
    new_execution = db.create_execution(
        name=execution.name,
        status=execution.status,
        description=execution.description
    )
    return new_execution


@app.get("/api/executions", response_model=List[ExecutionResponse])
def get_all_executions():
    """Get all executions"""
    return db.get_all_executions()


@app.get("/api/executions/{execution_id}", response_model=ExecutionResponse)
def get_execution(execution_id: int):
    """Get a specific execution by ID"""
    execution = db.get_execution(execution_id)
    if not execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    return execution


@app.put("/api/executions/{execution_id}", response_model=ExecutionResponse)
def update_execution(execution_id: int, execution: ExecutionUpdate):
    """Update an existing execution"""
    updated_execution = db.update_execution(
        execution_id=execution_id,
        name=execution.name,
        status=execution.status,
        description=execution.description
    )
    if not updated_execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    return updated_execution


@app.delete("/api/executions/{execution_id}", status_code=204)
def delete_execution(execution_id: int):
    """Delete an execution"""
    success = db.delete_execution(execution_id)
    if not success:
        raise HTTPException(status_code=404, detail="Execution not found")
    return None
