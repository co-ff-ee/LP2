# Simple AI Chatbot (No libraries required)

def simple_chatbot():
    # Dictionary of patterns and responses
    # Key = Keyword, Value = Response
    responses = {
        "hi": "Hello! How can I help you?",
        "hello": "Hey there!",
        "name": "I am a simple AI chatbot.",
        "product": "We offer laptops, smartphones, and tablets.",
        "service": "We provide 24/7 technical support and free shipping.",
        "warranty": "Our products have a 1-year replacement warranty.",
        "payment": "We accept all major credit cards and UPI.",
        "order": "You can track your order using your ID on our website.",
        "weather": "It looks like a great day for a practical exam!",
        "bye": "Goodbye! Good luck with your exam.",
        "investment": "You can invest in Stocks, Mutual Funds, or Gold.",
        "stock": "Popular stocks are Google, Amazon, and Apple."
    }

    print("Chatbot: Hello! Type 'bye' to exit.")

    while True:
        # Get input and make it lowercase
        user_input = input("You: ").lower()

        if user_input == "bye":
            print("Chatbot:", responses["bye"])
            break

        # Check if any keyword from our dictionary is in the user's input
        found = False
        for word in responses:
            if word in user_input:
                print("Chatbot:", responses[word])
                found = True
                break
        
        # If no keywords match
        if not found:
            print("Chatbot: I'm sorry, I don't understand that. Can you ask about stocks or investments?")

# Run the bot
simple_chatbot()
