# Trellus API Backend

FastAPI backend wrapper for Trellus analytics platform APIs.

## Features

- **Accounts Management**: Get visible accounts and team members
- **Metrics Analytics**: Comprehensive call/session metrics with filtering
- **Pre-built Queries**: Common metric queries (total dials, connected calls, pitch calls, etc.)
- **Async HTTP Client**: Efficient async requests to Trellus API
- **Proper Error Handling**: Structured error responses
- **Auto Documentation**: Interactive API docs via FastAPI

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Setup

```bash
cp .env.example .env
# Edit .env with your Trellus API credentials
```

### 3. Run Server

```bash
python main.py
```

The server will start at `http://localhost:8000`

## API Documentation

Once running, visit:
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Available Endpoints

### Accounts
- `GET /api/v1/accounts/visible` - Get visible accounts/team members

### Metrics
- `GET /api/v1/metrics/details` - Raw metric details with custom filters
- `GET /api/v1/metrics/total-dials` - Total dials per user
- `GET /api/v1/metrics/connected-calls` - Connected calls per user
- `GET /api/v1/metrics/outbound-calls` - Outbound calls per user
- `GET /api/v1/metrics/pitch-calls` - Pitch calls per user
- `GET /api/v1/metrics/conversation-calls` - Conversation calls per user
- `GET /api/v1/metrics/booked-meetings` - Booked meetings per user
- `GET /api/v1/metrics/total-call-duration` - Total call duration per user
- `GET /api/v1/metrics/custom-definitions` - Custom definitions

## Authentication

All endpoints require a Trellus API key passed as a header:

```bash
curl -H "api_key: your_api_key_here" http://localhost:8000/api/v1/accounts/visible
```

## Time Format

All timestamps are in **microseconds**. To convert from JavaScript Date:

```javascript
const microseconds = Date.now() * 1000;
```

## Example Usage

### Get Total Dials for Last 24 Hours

```bash
curl -X GET "http://localhost:8000/api/v1/metrics/total-dials?start=1729555200000000&end=1729641600000000" \
  -H "api_key: your_api_key_here"
```

### Get Connected Calls with Team Filter

```bash
curl -X GET "http://localhost:8000/api/v1/metrics/connected-calls?start=1729555200000000&end=1729641600000000&team_id=team_123" \
  -H "api_key: your_api_key_here"
```

## Project Structure

```
├── main.py                 # FastAPI application entry point
├── app/
│   ├── __init__.py
│   ├── config.py          # Configuration settings
│   ├── routes/            # API route definitions
│   │   ├── accounts.py    # Account-related routes
│   │   └── metrics.py     # Metrics-related routes
│   ├── controllers/       # Business logic controllers
│   │   ├── accounts_controller.py
│   │   └── metrics_controller.py
│   └── services/          # External service clients
│       └── trellus_client.py  # Trellus API client
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Development

### Adding New Endpoints

1. Add method to appropriate controller in `app/controllers/`
2. Add route in `app/routes/`
3. Update router imports in `main.py` if needed

### Error Handling

All API errors are handled gracefully and return structured JSON responses with appropriate HTTP status codes.
# Trellus-API-Backend
