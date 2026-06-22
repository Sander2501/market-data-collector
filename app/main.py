import requests
from datetime import datetime

from app.database import SessionLocal, engine
from app.models import Base, PriceTick

Base.metadata.create_all(bind=engine)

SYMBOLS = [
    "BTCUSDT",
    "ETHUSDT",
    "SOLUSDT"
]


def fetch_price(symbol):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    return {
        "symbol": data["symbol"],
        "price": float(data["price"]),
        "timestamp": datetime.now()
    }


def save_price(price_data):
    db = SessionLocal()

    tick = PriceTick(
        symbol=price_data["symbol"],
        price=price_data["price"],
        timestamp=price_data["timestamp"]
    )

    db.add(tick)
    db.commit()
    db.close()


if __name__ == "__main__":
    for symbol in SYMBOLS:
        price_data = fetch_price(symbol)
        save_price(price_data)

        print(
            f"Saved {price_data['symbol']} price: "
            f"{price_data['price']} at {price_data['timestamp']}"
        )
