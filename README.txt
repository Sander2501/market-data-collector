# Market Data Collector & Analytics Engine

A Python-based market data engineering project that collects real-time cryptocurrency prices from the Binance API, stores historical market data in a SQLite database, and generates analytics and asset rankings.

The project demonstrates API integration, database design, time-series data processing, and quantitative market analysis using modern Python tools.

---

## Overview

This application continuously collects cryptocurrency market prices and stores them for later analysis. Historical data can be used to calculate performance metrics, volatility, price movements, and asset rankings.

The system currently tracks:

* BTCUSDT
* ETHUSDT
* SOLUSDT

Using stored market data, the analytics engine generates insights such as price trends, percentage returns, volatility measurements, and market leaderboards.

---

## Features

### Real-Time Market Data Collection

* Binance REST API integration
* Multi-asset tracking
* Automated market snapshots
* Historical price collection
* Continuous monitoring mode

### Data Storage

* SQLite database
* SQLAlchemy ORM
* Timestamped market records
* Historical data persistence

### Market Analytics

For each tracked asset:

* Highest recorded price
* Lowest recorded price
* Average price
* Price change
* Percentage return
* Volatility analysis

### Asset Leaderboards

Generate rankings based on:

* Highest current price
* Lowest current price
* Most volatile asset
* Latest market performance

---

## Technology Stack

| Technology       | Purpose                     |
| ---------------- | --------------------------- |
| Python           | Core application logic      |
| Requests         | Binance API communication   |
| SQLite           | Data storage                |
| SQLAlchemy       | ORM and database management |
| Binance REST API | Market data source          |

---

## Project Structure

```text
market-data-collector/
│
├── app/
│   ├── main.py
│   ├── collector.py
│   ├── analytics.py
│   ├── leaderboard.py
│   ├── database.py
│   └── models.py
│
├── requirements.txt
├── market_data.db
└── README.md
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/market-data-collector.git

cd market-data-collector
```

### Create a Virtual Environment

```bash
python3 -m venv venv
```

### Activate the Environment

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Collect a Single Market Snapshot

```bash
python -m app.main
```

### Run Continuous Market Collection

```bash
python -m app.collector
```

### Generate Analytics

```bash
python -m app.analytics
```

### Generate Asset Leaderboards

```bash
python -m app.leaderboard
```

---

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

---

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

---

## Skills Demonstrated

This project showcases:

* REST API integration
* Financial market data collection
* Time-series data processing
* Database design and management
* SQLAlchemy ORM
* Data aggregation and analysis
* Python automation
* Quantitative finance concepts
* Software architecture and modular design

---

## Future Improvements

Planned enhancements include:

* PostgreSQL support
* Docker containerization
* Grafana dashboards
* FastAPI web interface
* Binance WebSocket integration
* Technical indicators (RSI, MACD, Moving Averages)
* Portfolio tracking
* Backtesting framework
* Statistical arbitrage research tools

---

## Learning Objectives

The goal of this project was to gain hands-on experience with:

* Market data engineering
* Financial analytics
* Quantitative trading concepts
* Database-driven applications
* API-based software systems
* Python project architecture

By building the application from scratch, I developed practical experience working with real-world financial data pipelines and analytical workflows.
