# src/utils/http_client.py

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Optional

def create_session(retries: int = 3, backoff_factor: float = 0.3, status_forcelist=(500, 502, 503, 504)) -> requests.Session:
    """Tạo một requests.Session với cấu hình retry/backoff để xử lý lỗi mạng."""
    session = requests.Session()
    retry = Retry(
        total=retries, 
        backoff_factor=backoff_factor, 
        status_forcelist=status_forcelist, 
        allowed_methods=("GET",)
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session