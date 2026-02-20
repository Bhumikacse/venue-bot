# Venue Bot

A FastAPI-based Venue Information Bot that provides intelligent venue recommendations, capacity calculations, price estimations, and event optimization for event planning.

## Features

- **Chat Interface**: AI-powered chat using Ollama for venue inquiries
- **Capacity Calculator**: Calculate venue capacity based on square footage and guest count
- **Price Estimator**: Estimate event costs including base price, catering, add-ons, and discounts
- **Event Optimizer**: Find optimal venues based on budget, guest count, and event type
- **Metrics Dashboard**: Track inquiries, response times, and conversion rates
- **Web Interface**: HTML-based frontend for easy interaction

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd venue-bot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   Create a `.env` file with:
   ```
   OLLAMA_BASE_URL=http://localhost:11434
   SCALEDOWN_API_KEY=your_api_key_here
   ```

4. Start Ollama server (if using local Ollama):
   ```bash
   ollama serve
   ```

5. Run the application:
   ```bash
   python main.py
   ```

6. Open your browser and go to `http://localhost:8000` or open the HTML files directly.

## API Endpoints

- `GET /` - Root endpoint
- `POST /chat` - Chat with the venue bot
- `POST /calculate-capacity` - Calculate venue capacity
- `POST /estimate-price` - Estimate event price
- `POST /optimize-event` - Optimize event planning
- `GET /metrics` - Get performance metrics

## Technologies Used

- FastAPI
- Python
- Ollama (for AI responses)
- HTML/CSS/JavaScript (frontend)
- JSON (data storage)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License