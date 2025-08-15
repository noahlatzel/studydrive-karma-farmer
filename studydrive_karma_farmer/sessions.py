from typing import Dict
import requests


def build_session(headers: Dict[str, str], cookies: Dict[str, str]) -> requests.Session:
    s = requests.Session()
    if headers:
        s.headers.update(headers)
    if cookies:
        s.cookies.update(cookies)
    return s

