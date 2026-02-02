import json
import os
from typing import List, Dict, Any
from src.config import settings

class JsonDB:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        """当文件不存在，初始化一个空列表"""
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def read_all(self) -> List[Dict[str, Any]]:
        """读取所有数据"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def write_all(self, data: List[Dict[str, Any]]):
        """写入所有数据"""
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, default=str)

db_client = JsonDB(settings.DB_FILE_PATH)