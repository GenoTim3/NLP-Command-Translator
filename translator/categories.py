def detect_category(text: str) -> str:
    text_lower = text.lower()

    if any(k in text_lower for k in ["git", "commit", "branch", "push", "merge"]):
        return "git"

    if any(k in text_lower for k in ["docker", "container", "image", "compose"]):
        return "docker"

    if any(k in text_lower for k in ["select ", "update ", "delete ", "insert ", "from "]):
        return "sql"

    if any(k in text_lower for k in ["python", "script", "function", "class", "list comprehension"]):
        return "python"

    if any(k in text_lower for k in ["curl", "http", "request", "api"]):
        return "curl"

    return "bash"  # fallback default
