import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Execution, ExecutionCreate, ExecutionUpdate } from '../models/execution.model';

@Injectable({
  providedIn: 'root'
})
export class ExecutionService {
  private apiUrl = 'http://localhost:8000/api/executions';

  constructor(private http: HttpClient) {}

  getAllExecutions(): Observable<Execution[]> {
    return this.http.get<Execution[]>(this.apiUrl);
  }

  getExecution(id: number): Observable<Execution> {
    return this.http.get<Execution>(`${this.apiUrl}/${id}`);
  }

  createExecution(execution: ExecutionCreate): Observable<Execution> {
    return this.http.post<Execution>(this.apiUrl, execution);
  }

  updateExecution(id: number, execution: ExecutionUpdate): Observable<Execution> {
    return this.http.put<Execution>(`${this.apiUrl}/${id}`, execution);
  }

  deleteExecution(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/${id}`);
  }
}
