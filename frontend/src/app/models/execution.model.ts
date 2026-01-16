export interface Execution {
  id: number;
  name: string;
  status: string;
  description?: string;
  created_at: string;
  updated_at: string;
}

export interface ExecutionCreate {
  name: string;
  status: string;
  description?: string;
}

export interface ExecutionUpdate {
  name?: string;
  status?: string;
  description?: string;
}
