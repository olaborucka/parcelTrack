from datetime import datetime
from typing import List, Optional

class Package:
    def __init__(self, package_id: str, weight: float, owner_type: str = "Standard"):
        self.package_id = package_id
        self.weight = weight
        self.owner_type = owner_type
        self.status = "CREATED"
        self.history = []
        self._add_to_history("Package initialized")

    def _add_to_history(self, message: str):
        self.history.append({
            "timestamp": datetime.now().isoformat(),
            "status": self.status,
            "message": message
        })

    def calculate_cost(self) -> float:
        base_price = self.weight * 5
        if self.owner_type == "Premium":
            return round(base_price * 0.8, 2)  # 20% zniżki
        return round(base_price, 2)