# Venue Info Bot

A Flask-based chatbot application that provides information about event venues, including capacity, pricing, amenities, parking, and booking policies.

## Features

- **Interactive Chat Interface**: Web-based chat interface for querying venue information
- **Intent Detection**: Automatically detects user intent from natural language queries
- **Venue Information**: Provides details about multiple venues including:
  - Capacity (theater and banquet configurations)
  - Pricing (weekday/weekend rates)
  - Amenities and facilities
  - Parking availability
- **Booking Information**: Step-by-step booking process and cancellation policies
- **Responsive Design**: Modern, mobile-friendly user interface

## Supported Venues

1. **Grand Ballroom**
   - Theater capacity: 400
   - Banquet capacity: 250
   - Amenities: LED Wall, Projector, WiFi
   - Parking: 120 slots

2. **Skyline Terrace**
   - Theater capacity: 200
   - Banquet capacity: 150
   - Amenities: Open Air, DJ Booth, Lighting
   - Parking: 80 slots

3. **Executive Conference Hall**
   - Theater capacity: 120
   - Banquet capacity: 80
   - Amenities: Projector, Video Conferencing, WiFi
   - Parking: 40 slots

## Supported Queries

The bot can understand and respond to queries about:
- **Capacity**: "What's the capacity of Grand Ballroom?"
- **Pricing**: "How much does it cost to rent Skyline Terrace?"
- **Amenities**: "What amenities are available?"
- **Parking**: "How many parking spots are there?"
- **Booking**: "How do I book a venue?"
- **Cancellation**: "What's the cancellation policy?"

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd venue-bot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python run.py
```

2. Open your browser and navigate to `http://localhost:5000`

3. Start chatting with the bot by typing questions about venues

## Project Structure

```
venue-bot/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── routes.py            # API routes and views
│   ├── services.py          # Business logic and response generation
│   ├── intents.py           # Intent detection logic
│   ├── data_loader.py       # Data loading utilities
│   └── templates/
│       └── index.html       # Main chat interface
├── data/
│   └── venues.json          # Venue data and booking policies
├── static/
│   └── styles.css           # CSS styling
├── config.py                # Application configuration
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
└── README.md               # This file
```

## Configuration

The application can be configured using environment variables:
- `SECRET_KEY`: Flask secret key (defaults to "dev_key")
- `DATA_PATH`: Path to venue data file (defaults to "data/venues.json")

## API Endpoints

- `GET /`: Main chat interface
- `POST /chat`: Chat API endpoint
  - Request: `{"message": "user query"}`
  - Response: `{"response": "bot response"}`

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript (ES6)
- **Data Storage**: JSON files
- **Styling**: Custom CSS with modern design patterns

## Development

To run in development mode with debug enabled:
```bash
python run.py
```

The application will automatically reload when you make changes to the code.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.