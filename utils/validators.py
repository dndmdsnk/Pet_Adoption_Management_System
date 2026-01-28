def require_non_empty(value: str, field_name: str) -> str:
    value = (value or "").strip()
    if not value:
        raise ValueError(f"{field_name} is required.")
    return value

def to_int(value: str, field_name: str, default: int = 0) -> int:
    v = (value or "").strip()
    if not v:
        return default
    try:
        return int(v)
    except ValueError:
        raise ValueError(f"{field_name} must be an integer.")
