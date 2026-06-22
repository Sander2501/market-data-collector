import time

from app.main import fetch_price, save_price, SYMBOLS

print("Collector started...")

while True:
    for symbol in SYMBOLS:
        try:
            data = fetch_price(symbol)
            save_price(data)

            print(
                f"Saved {data['symbol']} "
                f"{data['price']} "
                f"{data['timestamp']}"
            )

        except Exception as error:
            print(f"Error: {error}")

    time.sleep(10)
