from .intents import detect_intent
from .data_loader import load_data

def detect_venue(query, venues):
    query = query.lower()
    for venue in venues:
        if any(word in query for word in venue["name"].lower().split()):
            return venue
    return venues[0]

def generate_response(query):
    if not query:
        return "Please type your question."

    data = load_data()
    venues = data["venues"]
    policy = data["booking_policy"]

    intent = detect_intent(query)
    venue = detect_venue(query, venues)

    if intent == "capacity":
        return f"{venue['name']} Capacity:\nTheater: {venue['capacity']['theater']}\nBanquet: {venue['capacity']['banquet']}"

    elif intent == "pricing":
        return f"{venue['name']} Price:\nWeekday: ₹{venue['rental']['weekday']}/hr\nWeekend: ₹{venue['rental']['weekend']}/hr"

    elif intent == "amenities":
        return f"Amenities: {', '.join(venue['amenities'])}"

    elif intent == "parking":
        return f"Parking Slots: {venue['parking']}"

    elif intent == "booking":
        return "Booking Steps:\n" + "\n".join(policy["steps"])

    elif intent == "cancellation":
        return "Cancellation Policy:\n30+ days: Full refund\n15 days: 50% refund\n7 days: No refund"

    else:
        return "Ask about capacity, price, amenities, booking or cancellation."