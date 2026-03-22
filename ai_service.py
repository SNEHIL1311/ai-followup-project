def generate_followup(query):

    query = query.lower()

    if "refund" in query:
        return "Hi, just checking on your refund request. Let me know if you need help."
    elif "price" in query:
        return "Hi, just following up on your price inquiry. Let me know if you're interested."

    else:
        return "Hi, just checking if you're still interested. Let me know how I can help!"