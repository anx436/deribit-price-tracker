# Deribit Price Tracker

Application that fetches **BTC_USD** and **ETH_USD** index prices from Deribit every minute and exposes them via a FastAPI.

** Characteristics :**
- Real-time price fetching with Celery
- Full FastAPI external API (3 GET endpoints)
- PostgreSQL database
- Docker deployment
- Unit + integration tests

---

## Quick Start

### Using Docker

```bash
# Start the containers
docker compose up --build
```
## API Endpoints

All endpoints require the mandatory query parameter "ticker" (e.g. BTC_USD or ETH_USD).

| Method | Endpoint                                      | Description                                |
|--------|-----------------------------------------------|--------------------------------------------|
| GET    | /prices/all?ticker=BTC_USD                    | Get all saved prices                       |
| GET    | /prices/latest?ticker=BTC_USD                 | Get the latest price                       |
| GET    | /prices/filter?ticker=BTC_USD&start=...       | Get prices with UNIX timestamp filter      |

## Testing

docker compose exec api pytest -v

## Tech Stack

-   FastAPI - Modern async API
-   Celery - Periodic price fetching
-   RabbitMQ - Message broker
-   PostgreSQL - Database
-   SQLAlchemy - ORM
-   aiohttp - Deribit client
-   Pydantic - Settings & validation
-   Docker - 2-container deployment
-   pytest - Testing
