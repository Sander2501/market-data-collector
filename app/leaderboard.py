from app.database import SessionLocal
from app.models import PriceTick

db = SessionLocal()

symbols = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]

latest_prices = []
volatility_data = []

for symbol in symbols:
    ticks = (
        db.query(PriceTick)
        .filter(PriceTick.symbol == symbol)
        .order_by(PriceTick.timestamp.asc())
        .all()
    )

    if not ticks:
        continue

    prices = [tick.price for tick in ticks]

    latest_prices.append({
        "symbol": symbol,
        "price": prices[-1],
    })

    highest_price = max(prices)
    lowest_price = min(prices)

    volatility_percent = ((highest_price - lowest_price) / lowest_price) * 100

    volatility_data.append({
        "symbol": symbol,
        "volatility_percent": volatility_percent,
    })

if not latest_prices:
    print("No market data found.")
    db.close()
    exit()

highest_price_asset = max(latest_prices, key=lambda item: item["price"])
lowest_price_asset = min(latest_prices, key=lambda item: item["price"])
most_volatile_asset = max(volatility_data, key=lambda item: item["volatility_percent"])

print("Asset Leaderboard")
print("-----------------")

print("\nHighest Current Price:")
print(f"{highest_price_asset['symbol']} -> {highest_price_asset['price']}")

print("\nLowest Current Price:")
print(f"{lowest_price_asset['symbol']} -> {lowest_price_asset['price']}")

print("\nMost Volatile Asset:")
print(
    f"{most_volatile_asset['symbol']} -> "
    f"{round(most_volatile_asset['volatility_percent'], 4)}%"
)

print("\nLatest Prices:")
for asset in latest_prices:
    print(f"{asset['symbol']} -> {asset['price']}")

db.close()
