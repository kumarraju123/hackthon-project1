

# # import ollama
# # from typing import Any, Dict
# # import re

# # class SellerAgent:
# #     def __init__(self, name: str, product: Dict[str, Any], min_price: int):
# #         self.name = name
# #         self.product = product
# #         self.min_price = min_price
# #         self.round = 0

# #     def llama_complete(self, prompt: str) -> str:
# #         """Generate negotiation text using Ollama LLaMA 3.1:8b."""
# #         response = ollama.chat(
# #             model="llama3.1:8b",
# #             messages=[
# #                 {"role": "system", "content": (
# #                     "You are a mango seller. "
# #                     "You aim to sell above your minimum price while being polite. "
# #                     "Always try to justify your price with quality arguments."
# #                 )},
# #                 {"role": "user", "content": prompt}
# #             ]
# #         )

# #         if "message" in response and "content" in response["message"]:
# #             return response["message"]["content"].strip()
# #         elif "response" in response:
# #             return response["response"].strip()
# #         else:
# #             return str(response).strip()

# #     def step(self, observation: Dict[str, Any]) -> Dict[str, Any]:
# #         self.round += 1
# #         buyer_msg = observation.get("buyer_offer", "")

# #         prompt = (
# #             f"Product: {self.product['name']}\n"
# #             f"Market Price: ₹{self.product['market_price']}\n"
# #             f"Your minimum selling price: ₹{self.min_price}\n"
# #             f"Buyer says: '{buyer_msg}'\n"
# #             "Respond with either a counter-offer above your minimum price or accept if it meets your minimum."
# #         )

# #         model_reply = self.llama_complete(prompt)

# #         # Extract price from model reply
# #         numbers = re.findall(r"₹?\s?(\d+)", model_reply.replace(",", ""))
# #         if numbers:
# #             offer_price = min(map(int, numbers))
# #         else:
# #             offer_price = self.product["market_price"]

# #         if offer_price < self.min_price:
# #             offer_price = self.min_price

# #         action = "accept" if offer_price <= self.min_price else "counter"

# #         return {
# #             "action": action,
# #             "message": model_reply,
# #             "price": offer_price
# #         }


# # # ---------- Standalone test ----------
# # if __name__ == "__main__":
# #     product = {"name": "Mangoes", "market_price": 120}
# #     seller = SellerAgent("FriendlySeller", product, min_price=95)

# #     buyer_msg = "I can offer ₹100 for a dozen."
# #     for round_num in range(1, 6):
# #         print(f"\n--- Round {round_num} ---")
# #         decision = seller.step({"buyer_offer": buyer_msg})
# #         print(f"Seller: {decision['message']} (₹{decision['price']})")

# #         if decision["action"] == "accept":
# #             print(" Deal closed!")
# #             break
# #         buyer_msg = f"Would you consider ₹{decision['price'] - 5}?"

# import ollama
# from typing import Any, Dict
# import re

# class SellerAgent:
#     def __init__(self, name: str, product: Dict[str, Any], min_price: int):
#         self.name = name
#         self.product = product
#         self.min_price = min_price
#         self.round = 0

#     def llama_complete(self, prompt: str) -> str:
#         """Generate negotiation text using Ollama LLaMA 3.1:8b."""
#         response = ollama.chat(
#             model="llama3.1:8b",
#             messages=[
#                 {"role": "system", "content": (
#                     "You are a mango seller. "
#                     "You aim to sell above your minimum price while being polite. "
#                     "Always try to justify your price with quality arguments."
#                 )},
#                 {"role": "user", "content": prompt}
#             ]
#         )

#         if "message" in response and "content" in response["message"]:
#             return response["message"]["content"].strip()
#         elif "response" in response:
#             return response["response"].strip()
#         else:
#             return str(response).strip()

#     def step(self, observation: Dict[str, Any]) -> Dict[str, Any]:
#         self.round += 1
#         buyer_msg = observation.get("buyer_offer", "")

#         prompt = (
#             f"Product: {self.product['name']}\n"
#             f"Market Price: ₹{self.product['market_price']}\n"
#             f"Your minimum selling price: ₹{self.min_price}\n"
#             f"Buyer says: '{buyer_msg}'\n"
#             "Respond with either a counter-offer above your minimum price or accept if it meets your minimum."
#         )

#         model_reply = self.llama_complete(prompt)

#         # Extract price from model reply
#         numbers = re.findall(r"₹?\s?(\d+)", model_reply.replace(",", ""))
#         if numbers:
#             offer_price = min(map(int, numbers))
#         else:
#             offer_price = self.product["market_price"]

#         # Seller accepts only if buyer's offer meets or exceeds min_price
#         action = "accept" if offer_price >= self.min_price else "counter"

#         return {
#             "action": action,
#             "message": model_reply,
#             "price": offer_price
#         }


# # ---------- Standalone test ----------
# if __name__ == "__main__":
#     product = {"name": "Mangoes", "market_price": 120}
#     seller = SellerAgent("FriendlySeller", product, min_price=95)

#     buyer_msg = "I can offer ₹90 for a dozen."
#     for round_num in range(1, 6):
#         print(f"\n--- Round {round_num} ---")
#         decision = seller.step({"buyer_offer": buyer_msg})
#         print(f"Seller: {decision['message']} (₹{decision['price']})")

#         if decision["action"] == "accept":
#             print("✅ Deal closed!")
#             break

#         # Buyer lowers or raises the offer slightly
#         new_offer = decision['price'] - 5
#         buyer_msg = f"Would you consider ₹{new_offer}?"

# # class SellerAgent:
# #     def __init__(self, name, product, min_price):
# #         self.name = name
# #         self.product = product
# #         self.min_price = min_price

# #     def step(self, context):
# #         prompt = (
# #             f"You are {self.name}, selling {self.product['name']}.\n"
# #             f"Minimum price: ₹{self.min_price}.\n"
# #             f"Buyer says: {context['buyer_offer']} (₹{context['price']})\n"
# #             "Reply with your counter-offer, price, and whether you accept or reject."
# #         )

# #         import subprocess
# #         result = subprocess.run(
# #             ["ollama", "run", "llama3.1:8b", prompt],
# #             capture_output=True,
# #             text=True
# #         )

# #         raw_output = result.stdout.strip()
# #         extracted_price = self._extract_price(raw_output)
# #         extracted_action = self._extract_action(raw_output)

# #         return {
# #             "message": raw_output,  # Plain string
# #             "price": extracted_price,
# #             "action": extracted_action
# #         }

# #     def _extract_price(self, text):
# #         import re
# #         match = re.search(r"₹\s*(\d+)", text)
# #         return int(match.group(1)) if match else None

# #     def _extract_action(self, text):
# #         text_lower = text.lower()
# #         if "accept" in text_lower:
# #             return "accept"
# #         elif "reject" in text_lower:
# #             return "reject"
# #         return "counter"
# seller_agent.py
from base_agent import BaseAgent
from utils import llama_complete

class SellerAgent(BaseAgent):
    def __init__(self, name: str, product, min_price: int):
        super().__init__(name, product)
        self.min_price = min_price

    def step(self, buyer_msg: str):
        self.round += 1
        prompt = (
            f"Product: {self.product['name']}\n"
            f"Market Price: ₹{self.product['market_price']}\n"
            f"Your minimum price: ₹{self.min_price}\n"
            f"Buyer says: '{buyer_msg}'\n"
            "Make a polite counter-offer or accept if price is good."
        )
        system_prompt = (
            "You are a polite seller. "
            "Always justify price with product quality."
        )
        reply = llama_complete(prompt, system_prompt)
        price = self.extract_price(reply)
        action = "accept" if price >= self.min_price else "counter"
        return {"action": action, "message": reply, "price": price}
