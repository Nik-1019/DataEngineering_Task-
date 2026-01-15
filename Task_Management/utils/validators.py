def validate_not_empty(value):
    return value.strip() != ""

def validate_priority(priority):
    return priority in ["Low", "Medium", "High"]
