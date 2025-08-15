import json
from pathlib import Path
from typing import Any, Dict, Optional


class ConfigError(Exception):
    pass


def load_config(path: str | Path) -> Dict[str, Any]:
    p = Path(path)
    if not p.exists():
        raise ConfigError(f"Config file not found: {p}")
    try:
        with p.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        raise ConfigError(f"Failed to read config: {e}")

    required = [
        "email",
        "password",
        "course_id",
        "question_text",
    ]
    missing = [k for k in required if k not in data]
    if missing:
        raise ConfigError(f"Config missing keys: {', '.join(missing)}")
    return data


def get_optional_int(data: Dict[str, Any], key: str) -> Optional[int]:
    val = data.get(key)
    if val is None:
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        raise ConfigError(f"Config key '{key}' should be an integer if provided")
