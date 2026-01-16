import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ExecutionService } from './services/execution.service';
import { Execution, ExecutionCreate, ExecutionUpdate } from './models/execution.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  executions: Execution[] = [];
  loading = false;
  error = '';

  showForm = false;
  editMode = false;
  editingId: number | null = null;

  formData = {
    name: '',
    status: 'pending',
    description: ''
  };

  constructor(private executionService: ExecutionService) {}

  ngOnInit() {
    this.loadExecutions();
  }

  loadExecutions() {
    this.loading = true;
    this.error = '';
    this.executionService.getAllExecutions().subscribe({
      next: (data) => {
        this.executions = data;
        this.loading = false;
      },
      error: (err) => {
        this.error = 'Failed to load executions. Make sure the backend is running.';
        this.loading = false;
        console.error('Error loading executions:', err);
      }
    });
  }

  showCreateForm() {
    this.showForm = true;
    this.editMode = false;
    this.resetForm();
  }

  showEditForm(execution: Execution) {
    this.showForm = true;
    this.editMode = true;
    this.editingId = execution.id;
    this.formData = {
      name: execution.name,
      status: execution.status,
      description: execution.description || ''
    };
  }

  resetForm() {
    this.formData = {
      name: '',
      status: 'pending',
      description: ''
    };
    this.editingId = null;
  }

  cancelForm() {
    this.showForm = false;
    this.resetForm();
  }

  submitForm() {
    if (!this.formData.name || !this.formData.status) {
      this.error = 'Name and status are required';
      return;
    }

    if (this.editMode && this.editingId !== null) {
      this.updateExecution();
    } else {
      this.createExecution();
    }
  }

  createExecution() {
    const executionData: ExecutionCreate = {
      name: this.formData.name,
      status: this.formData.status,
      description: this.formData.description || undefined
    };

    this.executionService.createExecution(executionData).subscribe({
      next: (data) => {
        this.executions.push(data);
        this.cancelForm();
        this.error = '';
      },
      error: (err) => {
        this.error = 'Failed to create execution';
        console.error('Error creating execution:', err);
      }
    });
  }

  updateExecution() {
    if (this.editingId === null) return;

    const executionData: ExecutionUpdate = {
      name: this.formData.name,
      status: this.formData.status,
      description: this.formData.description || undefined
    };

    this.executionService.updateExecution(this.editingId, executionData).subscribe({
      next: (data) => {
        const index = this.executions.findIndex(e => e.id === this.editingId);
        if (index !== -1) {
          this.executions[index] = data;
        }
        this.cancelForm();
        this.error = '';
      },
      error: (err) => {
        this.error = 'Failed to update execution';
        console.error('Error updating execution:', err);
      }
    });
  }

  deleteExecution(id: number) {
    if (!confirm('Are you sure you want to delete this execution?')) {
      return;
    }

    this.executionService.deleteExecution(id).subscribe({
      next: () => {
        this.executions = this.executions.filter(e => e.id !== id);
        this.error = '';
      },
      error: (err) => {
        this.error = 'Failed to delete execution';
        console.error('Error deleting execution:', err);
      }
    });
  }

  getStatusClass(status: string): string {
    return `status-${status.toLowerCase()}`;
  }
}
