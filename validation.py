def validate_order_id(order_id):
    if not isinstance(order_id, int) or isinstance(order_id, bool) or order_id <= 0:
        raise ValueError("order-id must be a positive integer")
    
def validate_title(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title cannot be empty")
    
def validate_status(status):
    allowed_statuses = ["open", "in_progress", "closed"]
    if not isinstance(status, str) or status not in allowed_statuses:
        raise ValueError("invalid status")
    
def validate_priority(priority):
    allowed_priorities = ["low", "medium", "high"]
    if not isinstance(priority, str) or priority not in allowed_priorities:
        raise ValueError("invalid priority")