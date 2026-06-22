# Market Data Collector & Analytics Engine

A Python-based market data collection and analytics system that retrieves real-time cryptocurrency prices from the Binance API, stores historical data in SQLite, and generates market analytics and asset rankings.

## Features

### Market Data Collection

* Real-time Binance API integration
* Multi-asset support

  * BTCUSDT
  * ETHUSDT
  * SOLUSDT
* Historical price storage
* Automated data collection
* Continuous market monitoring

### Data Storage

* SQLite database
* SQLAlchemy ORM
* Historical price tracking
* Timestamped market data

### Analytics

* Highest recorded price
* Lowest recorded price
* Average price
* Price change analysis
* Percentage returns
* Asset volatility calculation

### Leaderboards

* Highest priced asset
* Lowest priced asset
* Most volatile asset
* Latest market prices

## Technology Stack

* Python
* Requests
* SQLite
* SQLAlchemy
* Binance REST API

## Project Structure

```text
market-data-collector
├── app
│   ├── main.py
│   ├── collector.py
│   ├── analytics.py
│   ├── leaderboard.py
│   ├── database.py
│   └── models.py
├── requirements.txt
├── market_data.db
└── README.md
```

## Example Analytics Output

```text
Market Data Analytics
---------------------

BTCUSDT
Total ticks: 50
First price: 65456.00
Last price: 65542.10
Highest price: 65590.50
Lowest price: 65420.15
Average price: 65501.28
Price change: 86.10
Price change %: 0.1315%
```

## Example Leaderboard Output

```text
Asset Leaderboard
-----------------

Highest Current Price:
BTCUSDT -> 65542.10

Lowest Current Price:
SOLUSDT -> 145.32

Most Volatile Asset:
ETHUSDT -> 1.84%
```

## Installation

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Collector

Collect a single market snapshot:

```bash
python -m app.main
```

Start continuous market collection:

```bash
python -m app.collector
```

## Running Analytics

Generate market statistics:

```bash
python -m app.analytics
```

Generate asset rankings:

```bash
python -m app.leaderboard
```

## Skills Demonstrated

* API integration
* Market data collection
* Time-series data processing
* SQLAlchemy ORM
* Database design
* Data analytics
* Python automation
* Financial data engineering
* Data aggregation and ranking algorithms

## Future Improvements

* PostgreSQL support
* Docker deployment
* Grafana dashboards
* Web API interface
* WebSocket market feeds
* Technical indicators (RSI, MACD, Moving Averages)
* Portfolio tracking
* Statistical arbitrage research
* Backtesting framework

## Goal

This project was built to explore market data engineering, financial analytics, and quantitative trading concepts while gaining hands-on experience with APIs, databases, and time-series data processing.
