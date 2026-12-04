
from analytics import show_analytics

work_orders = [
    {"id": 1, "title": "Fix login", "status": "open", "priority": "high"},
    {"id": 2, "title": "Fix payment", "status": "in_progress", "priority": "medium"},
    {"id": 3, "title": "Update database", "status": "closed", "priority": "high"},
    {"id": 4, "title": "Fix dashboard", "status": "open", "priority": "low"},
]

show_analytics(work_orders)
