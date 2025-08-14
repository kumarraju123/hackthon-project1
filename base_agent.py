# base_agent.py
import re
from typing import Any, Dict

class BaseAgent:
    def __init__(self, name: str, product: Dict[str, Any]):
        self.name = name
        self.product = product
        self.round = 0

    def extract_price(self, text: str) -> int:
        """Extract the smallest number from text, defaulting to market price."""
        numbers = re.findall(r"₹?\s?(\d+)", text.replace(",", ""))
        return min(map(int, numbers)) if numbers else self.product["market_price"]

    def step(self, other_msg: str) -> Dict[str, Any]:
        raise NotImplementedError("Subclasses must implement step()")
