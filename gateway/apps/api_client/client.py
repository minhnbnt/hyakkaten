import os
from typing import Any

import requests


class ServiceClient:
    def __init__(self) -> None:
        self.staff_base = os.getenv("STAFF_SERVICE_URL", "http://localhost:8001")
        self.customer_base = os.getenv("CUSTOMER_SERVICE_URL", "http://localhost:8002")
        self.laptop_base = os.getenv("LAPTOP_SERVICE_URL", "http://localhost:8003")
        self.clothes_base = os.getenv("CLOTHES_SERVICE_URL", "http://localhost:8005")
        self.cart_base = os.getenv("CART_SERVICE_URL", "http://localhost:8006")
        self.timeout = 10

    def _url(self, base: str, path: str) -> str:
        return f"{base.rstrip('/')}/{path.lstrip('/')}"

    def _safe_json(self, response: requests.Response) -> Any:
        response.raise_for_status()
        return response.json()

    def list_items(self, base: str, endpoint: str, search: str = "") -> list[dict[str, Any]]:
        try:
            params = {"search": search} if search else None
            res = requests.get(self._url(base, endpoint), params=params, timeout=self.timeout)
            payload = self._safe_json(res)
            if isinstance(payload, dict) and "results" in payload:
                return payload["results"]
            if isinstance(payload, list):
                return payload
            return []
        except requests.RequestException:
            return []

    def get_item(self, base: str, endpoint: str, item_id: int) -> dict[str, Any] | None:
        try:
            res = requests.get(self._url(base, f"{endpoint}{item_id}/"), timeout=self.timeout)
            return self._safe_json(res)
        except requests.RequestException:
            return None

    def create_item(self, base: str, endpoint: str, data: dict[str, Any]) -> bool:
        try:
            res = requests.post(self._url(base, endpoint), json=data, timeout=self.timeout)
            res.raise_for_status()
            return True
        except requests.RequestException:
            return False

    def update_item(self, base: str, endpoint: str, item_id: int, data: dict[str, Any]) -> bool:
        try:
            res = requests.put(self._url(base, f"{endpoint}{item_id}/"), json=data, timeout=self.timeout)
            res.raise_for_status()
            return True
        except requests.RequestException:
            return False

    def delete_item(self, base: str, endpoint: str, item_id: int) -> bool:
        try:
            res = requests.delete(self._url(base, f"{endpoint}{item_id}/"), timeout=self.timeout)
            res.raise_for_status()
            return True
        except requests.RequestException:
            return False
