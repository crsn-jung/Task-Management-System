from typing import List, Optional
from datetime import datetime
from src.models.schemas import Task, TaskCreate, TaskUpdate, TaskStatus
from src.utils.json_db import db_client


class TaskService:
    def get_tasks(self, status: Optional[TaskStatus] = None) -> List[Task]:
        data = db_client.read_all()
        tasks = [Task(**item) for item in data]
        if status:
            tasks = [t for t in tasks if t.status == status]
        return tasks

    def create_task(self, task_in: TaskCreate) -> Task:
        tasks_data = db_client.read_all()
        new_task = Task(**task_in.model_dump())
        tasks_data.append(new_task.model_dump(mode='json'))
        db_client.write_all(tasks_data)
        return new_task

    # Update 逻辑
    def update_task(self, task_id: str, task_update: TaskUpdate) -> Optional[Task]:
        tasks_data = db_client.read_all()

        # 查找索引
        task_index = next((index for (index, d) in enumerate(tasks_data) if d["id"] == task_id), None)

        if task_index is None:
            return None

        current_task_data = tasks_data[task_index]

        # 提取非空字段进行更新
        update_data = task_update.model_dump(exclude_unset=True)

        # 合并数据
        updated_task_data = {**current_task_data, **update_data}
        updated_task_data['updated_at'] = datetime.now()

        # 验证并转换
        updated_task = Task(**updated_task_data)

        # 保存
        tasks_data[task_index] = updated_task.model_dump(mode='json')
        db_client.write_all(tasks_data)

        return updated_task

    def delete_task(self, task_id: str) -> bool:
        tasks_data = db_client.read_all()
        initial_len = len(tasks_data)
        tasks_data = [t for t in tasks_data if t['id'] != task_id]

        if len(tasks_data) < initial_len:
            db_client.write_all(tasks_data)
            return True
        return False


tasks_service = TaskService()