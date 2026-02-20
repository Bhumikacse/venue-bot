def detect_intent(query):
    query = query.lower()

    if "capacity" in query:
        return "capacity"
    elif "price" in query or "cost" in query:
        return "pricing"
    elif "amenities" in query or "facilities" in query:
        return "amenities"
    elif "parking" in query:
        return "parking"
    elif "book" in query:
        return "booking"
    elif "cancel" in query:
        return "cancellation"
    else:
        return "general"