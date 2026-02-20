# Venue Info Bot - Technical Documentation

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Application Structure](#application-structure)
3. [API Documentation](#api-documentation)
4. [Data Models](#data-models)
5. [Intent Detection System](#intent-detection-system)
6. [Frontend Architecture](#frontend-architecture)
7. [Configuration](#configuration)
8. [Error Handling](#error-handling)
9. [Performance Considerations](#performance-considerations)
10. [Testing](#testing)

## Architecture Overview

The Venue Info Bot is built using a modular Flask application architecture with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Flask App     │    │   Data Layer    │
│   (HTML/CSS/JS) │◄──►│   (Routes &     │◄──►│   (JSON Files)  │
│                 │    │    Services)    │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Key Components:

- **Flask Application**: Web framework handling HTTP requests and responses
- **Intent Detection**: Natural language processing to understand user queries
- **Data Layer**: JSON-based data storage for venue information
- **Frontend**: Single-page application with real-time chat interface
- **Services Layer**: Business logic for response generation

## Application Structure

### Core Modules

#### `app/__init__.py`
Flask application factory pattern implementation:
```python
def create_app():
    app = Flask(__name__,
                template_folder="templates",
                static_folder="../static")
    app.register_blueprint(main)
    return app
```

#### `app/routes.py`
HTTP route definitions and request handling:
- `GET /`: Serves the main chat interface
- `POST /chat`: Processes chat messages and returns bot responses

#### `app/services.py`
Core business logic containing:
- `generate_response()`: Main response generation function
- `detect_venue()`: Venue identification from user queries

#### `app/intents.py`
Intent classification system mapping user queries to predefined categories:
- capacity, pricing, amenities, parking, booking, cancellation

#### `app/data_loader.py`
Data access layer for loading venue information from JSON files.

### Data Flow

1. User submits query via frontend
2. Flask route receives POST request
3. Intent detection analyzes the message
4. Venue detection identifies relevant venue
5. Response generation creates appropriate reply
6. JSON response sent back to frontend
7. Frontend updates chat interface

## API Documentation

### Endpoints

#### GET /
**Description**: Serves the main chat interface
**Response**: HTML page with chat interface
**Content-Type**: text/html

#### POST /chat
**Description**: Processes user chat messages and returns bot responses
**Request Body**:
```json
{
  "message": "What's the capacity of Grand Ballroom?"
}
```
**Response**:
```json
{
  "response": "Grand Ballroom Capacity:\nTheater: 400\nBanquet: 250"
}
```
**Content-Type**: application/json
**Status Codes**:
- 200: Success
- 400: Bad request (missing message)
- 500: Internal server error

### Request/Response Examples

**Capacity Query**:
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "capacity of Grand Ballroom"}'
```

**Response**:
```json
{
  "response": "Grand Ballroom Capacity:\nTheater: 400\nBanquet: 250"
}
```

## Data Models

### Venue Data Structure

The venue data is stored in `data/venues.json` with the following schema:

```json
{
  "venues": [
    {
      "name": "string",
      "capacity": {
        "theater": "number",
        "banquet": "number"
      },
      "amenities": ["string"],
      "parking": "number",
      "rental": {
        "weekday": "number",
        "weekend": "number"
      }
    }
  ],
  "booking_policy": {
    "steps": ["string"]
  }
}
```

### Venue Object Properties

| Property | Type | Description |
|----------|------|-------------|
| name | string | Venue name |
| capacity.theater | number | Theater-style seating capacity |
| capacity.banquet | number | Banquet-style seating capacity |
| amenities | array | List of available amenities |
| parking | number | Number of parking spaces |
| rental.weekday | number | Hourly weekday rental rate (₹) |
| rental.weekend | number | Hourly weekend rental rate (₹) |

## Intent Detection System

### Supported Intents

| Intent | Keywords | Response Type |
|--------|----------|---------------|
| capacity | capacity | Venue capacity information |
| pricing | price, cost | Rental pricing details |
| amenities | amenities, facilities | Available amenities list |
| parking | parking | Parking availability |
| booking | book | Booking process steps |
| cancellation | cancel | Cancellation policy |
| general | * | Default help message |

### Detection Logic

The intent detection uses simple keyword matching:

```python
def detect_intent(query):
    query = query.lower()

    if "capacity" in query:
        return "capacity"
    elif "price" in query or "cost" in query:
        return "pricing"
    # ... additional checks
```

### Venue Detection

Venue identification uses word matching against venue names:

```python
def detect_venue(query, venues):
    query = query.lower()
    for venue in venues:
        if any(word in query for word in venue["name"].lower().split()):
            return venue
    return venues[0]  # Default to first venue
```

## Frontend Architecture

### Technologies
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with flexbox and gradients
- **Vanilla JavaScript**: DOM manipulation and API calls

### Key Components

#### Chat Interface
- Message display area (`#messages`)
- Input field with send button
- Real-time message updates

#### JavaScript Functionality
```javascript
function send() {
    const message = document.getElementById("input").value;

    // Display user message
    document.getElementById("messages").innerHTML +=
        `<div class='user'>${message}</div>`;

    // Send to API
    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    })
    .then(res => res.json())
    .then(data => {
        // Display bot response
        document.getElementById("messages").innerHTML +=
            `<div class='bot'>${data.response.replace(/\n/g, "<br>")}</div>`;
    });
}
```

### Styling Features
- Responsive design
- Gradient backgrounds
- Message bubbles with different styles for user/bot
- Smooth scrolling message area

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| SECRET_KEY | "dev_key" | Flask secret key for sessions |
| DATA_PATH | "data/venues.json" | Path to venue data file |

### Flask Configuration

The application uses a simple configuration class:

```python
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_key")
    DATA_PATH = os.getenv("DATA_PATH", "data/venues.json")
```

## Error Handling

### Application-Level Errors

- **Invalid JSON**: Returns 400 Bad Request
- **Missing message field**: Returns 400 Bad Request
- **File not found**: Returns 500 Internal Server Error
- **JSON parsing errors**: Returns 500 Internal Server Error

### Frontend Error Handling

- Network errors are not explicitly handled
- Invalid responses may cause JavaScript errors
- No offline functionality

### Data Validation

- Basic input sanitization through intent detection
- No advanced validation of venue data
- Assumes JSON structure is correct

## Performance Considerations

### Current Limitations

1. **Data Loading**: JSON file loaded on every request
2. **Intent Detection**: Simple keyword matching, no ML/AI
3. **No Caching**: No response caching mechanism
4. **Single-threaded**: Flask development server limitations

### Optimization Opportunities

1. **Data Caching**: Load venue data once at startup
2. **Advanced NLP**: Implement more sophisticated intent detection
3. **Database**: Migrate from JSON to proper database
4. **Response Caching**: Cache common responses
5. **Async Processing**: Handle multiple concurrent requests

### Scalability

- Current implementation suitable for low-traffic applications
- For high traffic, consider:
  - Load balancer
  - Database migration
  - Caching layer (Redis)
  - Message queue for processing

## Testing

### Manual Testing

Test the following scenarios:
1. Capacity queries for each venue
2. Pricing inquiries
3. Amenities questions
4. Parking availability
5. Booking process
6. Cancellation policy
7. Invalid/unknown queries

### API Testing

Use tools like Postman or curl to test endpoints:

```bash
# Test capacity query
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "capacity"}'

# Test empty message
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Unit Testing Structure

Recommended test structure:
```
tests/
├── test_intents.py
├── test_services.py
├── test_routes.py
└── test_data_loader.py
```

Example test for intent detection:
```python
def test_capacity_intent():
    assert detect_intent("What's the capacity?") == "capacity"
    assert detect_intent("How many people fit?") == "capacity"
```

## Future Enhancements

### Short-term
- Add more sophisticated intent detection
- Implement response caching
- Add input validation
- Improve error handling

### Long-term
- Database integration
- User authentication
- Multi-language support
- Advanced NLP with machine learning
- Voice interface
- Mobile application

---

*Last updated: February 20, 2026*</content>
