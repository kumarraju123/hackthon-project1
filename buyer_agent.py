
from base_agent import BaseAgent
from utils import llama_complete

class BuyerAgent(BaseAgent):
    def __init__(self, name: str, product, budget: int):
        super().__init__(name, product)
        self.budget = budget

    def step(self, seller_msg: str):
        self.round += 1
        prompt = (
            f"Product: {self.product['name']}\n"
            f"Market Price: ₹{self.product['market_price']}\n"
            f"Your budget: ₹{self.budget}\n"
            f"Seller says: '{seller_msg}'\n"
            "Make a polite offer or accept if price is good."
        )
        system_prompt = (
            "You are a diplomatic buyer. "
            "Stay within budget and keep a friendly tone."
        )
        reply = llama_complete(prompt, system_prompt)
        price = self.extract_price(reply)
        action = "accept" if price <= self.budget else "counter"
        return {"action": action, "message": reply, "price": price}
