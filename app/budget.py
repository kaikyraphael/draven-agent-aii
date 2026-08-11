from typing import Dict, Any
import os

DEFAULT_BUDGET = float(os.getenv("DEFAULT_BUDGET", "0"))

class BudgetManager:
    def __init__(self, daily_limit: float = DEFAULT_BUDGET, monthly_limit: float = DEFAULT_BUDGET, task_limit: int = 100):
        self.daily_limit = daily_limit
        self.monthly_limit = monthly_limit
        self.task_limit = task_limit
        self.usage = {"today": 0.0, "month": 0.0, "tasks": 0}

    def can_execute(self, estimated_cost: float) -> bool:
        if self.usage["tasks"] >= self.task_limit:
            return False
        if (self.usage["today"] + estimated_cost) > self.daily_limit:
            return False
        return True

    def record(self, estimated_cost: float, actual_cost: float = 0.0):
        self.usage["today"] += actual_cost
        self.usage["month"] += actual_cost
        self.usage["tasks"] += 1
