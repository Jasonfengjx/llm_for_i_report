import json
from datetime import datetime
from typing import List, Dict

class TaskManager:
    def __init__(self, storage_path: str = "tasks.json"):
        self.storage_path = storage_path
        self.tasks = self._load_tasks()

    def _load_tasks(self) -> Dict:
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"done": [], "todo": []}

    def _save_tasks(self):
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)

    def add_done(self, content: str):
        task = {
            "id": len(self.tasks["done"]) + 1,
            "content": content,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "timestamp": datetime.now().isoformat()
        }
        self.tasks["done"].append(task)
        self._save_tasks()
        return task

    def add_todo(self, content: str):
        task = {
            "id": len(self.tasks["todo"]) + 1,
            "content": content,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "timestamp": datetime.now().isoformat()
        }
        self.tasks["todo"].append(task)
        self._save_tasks()
        return task

    def get_tasks_by_date_range(self, start_date: str, end_date: str) -> Dict:
        """
        获取指定日期范围内的任务 (格式: YYYY-MM-DD)
        """
        filtered_done = [t for t in self.tasks["done"] if start_date <= t["date"] <= end_date]
        filtered_todo = [t for t in self.tasks["todo"] if start_date <= t["date"] <= end_date]
        return {"done": filtered_done, "todo": filtered_todo}
