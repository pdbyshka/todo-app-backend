from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreateSchema, TaskSchema, TaskUpdatesSchema
from app.services.task import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[TaskSchema])
async def read_tasks(db: Session = Depends(get_db)) -> list[TaskSchema]:
    return TaskService(db).list_tasks()


@router.post("", status_code=status.HTTP_201_CREATED, response_model=TaskSchema)
def create_task(payload: TaskCreateSchema, db: Session = Depends(get_db)) -> TaskSchema:
    return TaskService(db).create_task(payload)


@router.patch("/{task_id}", response_model=TaskSchema)
def update_task(
    task_id: str, payload: TaskUpdatesSchema, db: Session = Depends(get_db)
) -> TaskSchema:
    return TaskService(db).update_task(task_id, payload)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, db: Session = Depends(get_db)) -> None:
    TaskService(db).delete_task(task_id)

@router.get("/stats/by-completed", response_model=list[dict])
def stats_by_completed(db: Session = Depends(get_db)):
    return TaskService(db).stats_by_completed()