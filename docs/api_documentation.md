# SORTEX REST API Documentation

## Overview

The SORTEX REST API provides an HTTP interface for controlling and monitoring a Python-based industrial sorting machine simulator.

The API integrates with the existing virtual sensors, conveyor control, production batch management and fault recovery functionality.

## Technology Stack

- Python 3.13
- FastAPI 0.168.0
- Uvicorn 0.56.0
- Pydantic 2.14.4
- HTTPX 0.29.0
- Swagger UI
- JSON

## Running the API

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the server:

```bash
python -m uvicorn sortex.api:app --app-dir src --reload
```

- Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI specification: http://127.0.0.1:8000/openapi.json

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /health | API availability |
| GET | /status | Current machine state |
| GET | /statistics | Production statistics |
| GET | /progress | Production progress |
| GET | /fault | Machine fault information |
| POST | /configure | Configure production targets |
| POST | /speed | Configure machine speed |
| POST | /start | Start machine |
| POST | /stop | Stop machine |
| POST | /pause | Pause machine |
| POST | /resume | Resume machine |
| POST | /sort | Process virtual cube |
| POST | /recover | Recover from machine fault |
| POST | /reset | Reset machine |

## Request Examples

### Configure Production Batch

POST /configure

```json
{
  "red_target": 3,
  "blue_target": 2
}
```

### Configure Speed

POST /speed

```json
{
  "speed": 85
}
```

### Process Virtual Cube

POST /sort

```json
{
  "color": "RED"
}
```

## Request Validation

Pydantic validates incoming request data before it reaches the machine controller.

- Production targets must be non-negative integers.
- Total production targets must be greater than zero.
- Machine speed must be an integer between 0 and 100.
- Cube color must be a string.
- Unexpected request fields are rejected.

## HTTP Response Codes

| Code | Description |
|---|---|
| 200 | Successful operation |
| 404 | Endpoint not found |
| 405 | HTTP method not allowed |
| 409 | Machine state conflict |
| 422 | Request validation failure |
| 503 | Machine operation failure or unsuccessful recovery |

## Verified Manual Test Results

A production batch containing three red cubes and two blue cubes was successfully completed.

The API returned the following production statistics:

```json
{
  "red": 3,
  "blue": 2,
  "rejected": 1,
  "total": 6
}
```

The production progress endpoint returned:

```json
{
  "progress": 100,
  "status": "COMPLETED"
}
```

An invalid speed of 150 returned HTTP 422.

An attempt to restart a completed production batch returned HTTP 409.

## Architecture

The REST API separates HTTP communication from the existing machine business logic.

Pydantic models provide request validation, while an application factory supports independent application instances for automated testing.

A reentrant lock serializes machine operations within a single application process.

## Regression Test Results

- Automated unit tests: 132 passed
- Core simulation statement and branch coverage: 100%
- Overall project coverage: 64%
- Ruff code quality checks: Passed

Automated API testing is scheduled for the next development milestone.

## Current Limitations

- Machine state is stored in memory.
- Server restarts clear machine state.
- Persistent production history is not yet implemented.
- Authentication and authorization are not implemented.
- Explicit response schemas and complete OpenAPI error documentation are pending.
- The API is intended for local simulation and development.
- The system does not control physical industrial hardware.

