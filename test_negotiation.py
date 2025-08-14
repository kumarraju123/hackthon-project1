
from buyer_agent import BuyerAgent
from seller_agent import SellerAgent

if __name__ == "__main__":
    product_name = input("Enter product name: ").strip()
    market_price = int(input("Enter market price (₹): "))
    budget = int(input("Enter buyer's budget (₹): "))
    min_price = int(input("Enter seller's minimum price (₹): "))

    product = {"name": product_name, "market_price": market_price}

    buyer = BuyerAgent("DiplomaticBuyer", product, budget)
    seller = SellerAgent("FriendlySeller", product, min_price)

    # Seller starts
    seller_turn = seller.step("Let's start the negotiation.")
    print(f"Seller: {seller_turn['message']} (₹{seller_turn['price']})")

    message_for_buyer = seller_turn["message"]

    for round_num in range(2, 10):
        print(f"\n--- Round {round_num} ---")

        buyer_turn = buyer.step(message_for_buyer)
        print(f"Buyer: {buyer_turn['message']} (₹{buyer_turn['price']})")
        if buyer_turn["action"] == "accept":
            print("✅ Deal closed by buyer!")
            break

        seller_turn = seller.step(buyer_turn["message"])
        print(f"Seller: {seller_turn['message']} (₹{seller_turn['price']})")
        if seller_turn["action"] == "accept":
            print("✅ Deal closed by seller!")
            break

        message_for_buyer = seller_turn["message"]

