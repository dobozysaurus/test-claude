from typing import Dict, List, Optional
from datetime import datetime
from models import Execution


class Database:
    def __init__(self):
        self.executions: Dict[int, Execution] = {}
        self.next_id: int = 1

    def create_execution(self, name: str, status: str, description: Optional[str] = None) -> Execution:
        execution = Execution(
            id=self.next_id,
            name=name,
            status=status,
            description=description,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.executions[self.next_id] = execution
        self.next_id += 1
        return execution

    def get_execution(self, execution_id: int) -> Optional[Execution]:
        return self.executions.get(execution_id)

    def get_all_executions(self) -> List[Execution]:
        return list(self.executions.values())

    def update_execution(self, execution_id: int, name: Optional[str] = None,
                        status: Optional[str] = None, description: Optional[str] = None) -> Optional[Execution]:
        execution = self.executions.get(execution_id)
        if not execution:
            return None

        if name is not None:
            execution.name = name
        if status is not None:
            execution.status = status
        if description is not None:
            execution.description = description

        execution.updated_at = datetime.now()
        return execution

    def delete_execution(self, execution_id: int) -> bool:
        if execution_id in self.executions:
            del self.executions[execution_id]
            return True
        return False


# Global database instance
db = Database()
