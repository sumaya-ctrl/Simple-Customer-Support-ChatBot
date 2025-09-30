# Simple Customer Support Chatbot

# Step 2: Define keywords
keywords = {
    "billing": ["payment", "invoice", "bill", "charge", "refund"],
    "technical": ["error", "problem", "not working", "issue", "bug"],
    "general": ["hours", "location", "contact", "open", "address"]
}

# Step 4: Predefined responses
responses = {
    "billing": "For billing questions, please check your account settings or contact billing support.",
    "technical": "Please try restarting your device. If the problem persists, contact technical support.",
    "general": "Our business hours are 9 AM to 5 PM, Monday to Friday.",
    "unknown": "I'm not sure I understand. Could you rephrase?",
    "escalate": "I understand this is frustrating. Let me connect you with a human representative."
}

# Step 5: Classification logic
def classify_question(question):
    question = question.lower()
    
    # Bonus: detect frustration
    if any(word in question for word in ["angry", "frustrated", "not happy", "upset"]):
        return "escalate"
    
    scores = {cat: 0 for cat in keywords}
    for category, words in keywords.items():
        for word in words:
            if word in question:
                scores[category] += 1
    
    best_category = max(scores, key=scores.get)
    if scores[best_category] > 0:
        return best_category
    else:
        return "unknown"

# Step 6: Chatbot loop
def chatbot():
    print("Welcome to Customer Support! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Chatbot: Goodbye!")
            break
        
        category = classify_question(user_input)
        print("Chatbot:", responses[category])

# Step 7: Run chatbot
if __name__ == "__main__":
    chatbot()
