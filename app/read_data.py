from app.database import SessionLocal
from app.models import PriceTick

db = SessionLocal()

ticks = db.query(PriceTick).order_by(PriceTick.timestamp.desc()).limit(10).all()

for tick in ticks:
    print(f"{tick.id} | {tick.symbol} | {tick.price} | {tick.timestamp}")

db.close()

