from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.task import TaskORM
from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreateSchema, TaskSchema, TaskUpdatesSchema


def task_to_model(task_orm: TaskORM) -> TaskSchema:
    return TaskSchema(
        id=task_orm.id,
        title=task_orm.title,
        completed=task_orm.completed,
    )


class TaskService:
    def __init__(self, db: Session):
        self.repo = TaskRepository(db)

    def list_tasks(self) -> list[TaskSchema]:
        return [task_to_model(task) for task in self.repo.get_all()]

    def create_task(self, payload: TaskCreateSchema) -> TaskSchema:
        task = self.repo.create(payload.title)
        return task_to_model(task)

    def update_task(self, task_id: str, payload: TaskUpdatesSchema) -> TaskSchema:
        task = self.repo.get_by_id(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        task = self.repo.update(task, payload.title, payload.completed)
        return task_to_model(task)

    def delete_task(self, task_id: str) -> None:
        task = self.repo.get_by_id(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        self.repo.delete(task)

    def stats_by_completed(self) -> list[dict]:
        return [
            {"completed": completed, "count": count}
            for completed, count in self.repo.stats_by_completed()
        ]