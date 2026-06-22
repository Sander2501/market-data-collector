from app.database import SessionLocal
from app.models import PriceTick

db = SessionLocal()

symbols = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]

print("Market Data Analytics")
print("---------------------")

for symbol in symbols:
    ticks = (
        db.query(PriceTick)
        .filter(PriceTick.symbol == symbol)
        .order_by(PriceTick.timestamp.asc())
        .all()
    )

    if not ticks:
        print(f"\nNo data found for {symbol}")
        continue

    prices = [tick.price for tick in ticks]

    first_price = prices[0]
    last_price = prices[-1]
    highest_price = max(prices)
    lowest_price = min(prices)
    average_price = sum(prices) / len(prices)
    price_change = last_price - first_price
    price_change_percent = (price_change / first_price) * 100

    print(f"\n{symbol}")
    print(f"Total ticks: {len(ticks)}")
    print(f"First price: {first_price}")
    print(f"Last price: {last_price}")
    print(f"Highest price: {highest_price}")
    print(f"Lowest price: {lowest_price}")
    print(f"Average price: {round(average_price, 2)}")
    print(f"Price change: {round(price_change, 2)}")
    print(f"Price change %: {round(price_change_percent, 4)}%")

db.close()
