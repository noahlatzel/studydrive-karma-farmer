from __future__ import annotations

import requests


LOGIN_URL = "https://www.studydrive.net/login"


class AuthError(Exception):
    pass


def login(email: str, password: str) -> tuple[requests.Session, str]:
    """Login with credentials and return an authenticated session and bearer token.

    Adds headers needed for XHR endpoints and sets the Authorization header using the sd_at token.
    """
    s = requests.Session()
    # Default XHR header for subsequent requests
    s.headers.update({
        "x-requested-with": "XMLHttpRequest",
    })

    payload = {
        "email": email,
        "password": password,
        "sduni": None,
        "remember": False,
    }

    r = s.post(LOGIN_URL, json=payload, headers={"Content-Type": "application/json"})
    if r.status_code != 200:
        raise AuthError(f"Login failed: HTTP {r.status_code}")

    token = s.cookies.get("sd_at") or r.cookies.get("sd_at")
    if not token:
        # In some setups, token might be in Set-Cookie only; ensure we read from session too
        token = s.cookies.get("sd_at")
    if not token:
        raise AuthError("Login succeeded but no sd_at token found in cookies")

    # Attach Authorization by default for subsequent calls where it’s required
    s.headers["authorization"] = f"Bearer {token}"
    # Keep XHR header; content-type can be overridden per request
    return s, token
