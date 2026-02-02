from fastapi import APIRouter, HTTPException, status
from typing import List, Optional
from src.models.schemas import Task, TaskCreate, TaskUpdate, TaskStatus, SearchResult
from src.services.tasks_service import tasks_service
from src.services.ai_service import ai_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# CRUD Operations

@router.get("/", response_model=List[Task])
def list_tasks(status: Optional[TaskStatus] = None):
    return tasks_service.get_tasks(status)

@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    return tasks_service.create_task(task)

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: str, task_update: TaskUpdate):
    """更新任务详情"""
    updated_task = tasks_service.update_task(task_id, task_update)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    success = tasks_service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")

# --- Sklearn Features ---

@router.get("/search/smart", response_model=List[SearchResult])
def smart_search(query: str):
    """语义搜索接口"""
    return ai_service.smart_search(query)

@router.get("/{task_id}/similar", response_model=List[SearchResult])
def get_similar_tasks(task_id: str):
    """相似任务检测接口"""
    results = ai_service.find_similar_tasks(task_id)
    return results