from app.budget import BudgetManager

def test_budget():
    b = BudgetManager(daily_limit=0, monthly_limit=0, task_limit=1)
    assert not b.can_execute(0)
    b2 = BudgetManager(daily_limit=10, monthly_limit=10, task_limit=10)
    assert b2.can_execute(0)
