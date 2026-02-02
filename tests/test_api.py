from fastapi.testclient import TestClient
from src.main import app
import os
import json
import pytest

client = TestClient(app)
TEST_DB = "test_tasks.json"


@pytest.fixture(autouse=True)
def run_around_tests():
    from src.utils.json_db import db_client
    original_path = db_client.file_path
    db_client.file_path = TEST_DB

    # 初始化空文件
    with open(TEST_DB, 'w') as f:
        json.dump([], f)

    yield

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)
    db_client.file_path = original_path


def test_crud_flow():
    # Create
    res = client.post("/tasks/", json={"title": "Test Task", "priority": "low"})
    assert res.status_code == 201
    task_id = res.json()["id"]

    # Update
    update_res = client.put(f"/tasks/{task_id}", json={"status": "completed"})
    assert update_res.status_code == 200
    assert update_res.json()["status"] == "completed"

    # Delete
    del_res = client.delete(f"/tasks/{task_id}")
    assert del_res.status_code == 204


def test_sklearn_search():
    # 准备数据
    client.post("/tasks/", json={"title": "Fix Python bug", "description": "Backend issue"})
    client.post("/tasks/", json={"title": "Buy groceries", "description": "Milk and eggs"})

    # 搜索
    response = client.get("/tasks/search/smart?query=Python")
    assert response.status_code == 200
    results = response.json()

    assert len(results) > 0
    assert "Python" in results[0]["task"]["title"]
    assert results[0]["similarity_score"] > 0