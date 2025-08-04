import requests
import time
import os
import telegram
from datetime import datetime

# Environment variables (set these in Railway)
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")  # Example: @ONLINE_DEALS_ZONEX
FLIPKART_ID = os.getenv("FLIPKART_ID")
FLIPKART_TOKEN = os.getenv("FLIPKART_TOKEN")

bot = telegram.Bot(token=BOT_TOKEN)

def get_flipkart_deals():
    url = "https://affiliate-api.flipkart.net/affiliate/offers/v1/top.json"
    headers = {
        "Fk-Affiliate-Id": FLIPKART_ID,
        "Fk-Affiliate-Token": FLIPKART_TOKEN
    }
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Error fetching Flipkart deals:", response.text)
        return []
    
    data = response.json()
    products = data.get("topOffersList", [])
    
    deals = []
    for product in products[:10]:  # Top 10 deals
        title = product.get("title", "No Title")
        price = product.get("price", {}).get("amount", "N/A")
        mrp = product.get("mrp", {}).get("amount", "N/A")
        discount = product.get("discount", "N/A")
        link = product.get("url", "")
        
        # Append affiliate ID to the link
        if FLIPKART_ID not in link:
            link += f"&affid={FLIPKART_ID}"
        
        deal_text = f"🔥 {title}\n💰 Price: ₹{price}  ~~₹{mrp}~~  ({discount} OFF)\n🛒 [Buy Now]({link})"
        deals.append(deal_text)
    
    return deals

def post_deals():
    deals = get_flipkart_deals()
    if not deals:
        bot.send_message(chat_id=CHANNEL_ID, text="⚠️ No deals found right now.")
        return
    
    message = "💥 *Top Flipkart Deals* 💥\n\n" + "\n\n".join(deals)
    bot.send_message(chat_id=CHANNEL_ID, text=message, parse_mode="Markdown", disable_web_page_preview=True)

if __name__ == "__main__":
    while True:
        print(f"[{datetime.now()}] Posting deals...")
        post_deals()
        time.sleep(2 * 60 * 60)  # 2 hours