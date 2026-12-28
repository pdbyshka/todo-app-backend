from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import TaskORM


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[TaskORM]:
        return list(self.db.scalars(select(TaskORM)).all())

    def get_by_id(self, task_id: str) -> TaskORM | None:
        return self.db.get(TaskORM, task_id)

    def create(self, title: str) -> TaskORM:
        task = TaskORM(title=title, completed=False)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def update(self, task: TaskORM, title: str | None, completed: bool | None) -> TaskORM:
        if title is not None:
            task.title = title
        if completed is not None:
            task.completed = completed
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task: TaskORM) -> None:
        self.db.delete(task)
        self.db.commit()

    def stats_by_completed(self):
        from sqlalchemy import func

        stmt = (
            select(TaskORM.completed, func.count(TaskORM.id))
            .group_by(TaskORM.completed)
        )
        return self.db.execute(stmt).all()