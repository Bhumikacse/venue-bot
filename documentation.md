# Venue Bot Documentation

## Overview

The Venue Bot is a comprehensive API for venue information and event planning. It integrates AI-powered chat capabilities with practical calculation tools to assist event planners.

## Architecture

The application consists of:
- **Backend**: FastAPI server handling API requests
- **AI Integration**: Ollama for natural language processing, Scaledown for text compression
- **Frontend**: HTML/CSS/JavaScript interface
- **Data**: JSON-based venue database

## API Reference

### Chat Endpoint

**POST /chat**

Interact with the AI venue assistant.

**Request Body:**
```json
{
  "question": "string"
}
```

**Response:**
```json
{
  "response": "string"
}
```

### Capacity Calculation

**POST /calculate-capacity**

Calculate venue capacity and utilization.

**Request Body:**
```json
{
  "venue": "string",
  "guests": "integer"
}
```

**Response:**
```json
{
  "recommended_hall": "string",
  "capacity": "integer",
  "utilization_percent": "number",
  "safety_warning": "string"
}
```

### Price Estimation

**POST /estimate-price**

Estimate total event cost.

**Request Body:**
```json
{
  "venue": "string",
  "guests": "integer",
  "addons": ["string"],
  "is_weekend": "boolean",
  "early_booking": "boolean"
}
```

**Response:**
```json
{
  "breakdown": {
    "base_hall_price": "number",
    "catering": "number",
    "addons": "number",
    "multipliers_applied": "number",
    "discounts_applied": "number",
    "subtotal": "number",
    "tax": "number",
    "service_fee": "number",
    "total": "number"
  }
}
```

### Event Optimization

**POST /optimize-event**

Find optimal venues based on constraints.

**Request Body:**
```json
{
  "budget": "number",
  "guests": "integer",
  "event_type": "string"
}
```

**Response:**
```json
{
  "summary": "string",
  "options": [
    {
      "name": "string",
      "estimated_cost": "number"
    }
  ]
}
```

### Metrics

**GET /metrics**

Retrieve performance metrics.

**Response:**
```json
{
  "total_inquiries": "integer",
  "avg_response_time": "number",
  "conversion_rate": "number",
  "estimated_revenue": "number",
  "sales_time_saved": "number"
}
```

## Data Structure

The venue data is stored in `data.json` with the following structure:

```json
{
  "venues": [
    {
      "name": "string",
      "sqft": "number",
      "base_price": "number",
      "catering_per_plate": "number",
      "av_addons": {
        "addon_name": "number"
      },
      "multipliers": {
        "weekend": "number"
      },
      "discounts": {
        "early_booking": "number",
        "bulk_guests": "number"
      }
    }
  ],
  "sqft_per_person": "number",
  "pricing_rules": {
    "tax_rate": "number",
    "service_fee": "number"
  }
}
```

## Environment Variables

- `OLLAMA_BASE_URL`: URL for Ollama API (default: http://localhost:11434)
- `SCALEDOWN_API_KEY`: API key for Scaledown text compression service

## Error Handling

The API returns standard HTTP status codes:
- 200: Success
- 404: Venue not found
- 500: Internal server error

## Performance Considerations

- AI responses are cached and compressed using Scaledown
- Metrics tracking for response times and usage
- CORS enabled for web interface integration

## Future Enhancements

- User authentication and session management
- Database integration for persistent data
- Advanced AI models for better recommendations
- Real-time availability checking
- Payment integration