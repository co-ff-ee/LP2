def customer_bot():
    # Simple Knowledge Base
    data = {
        "laptop": "Laptops have 16GB RAM, starting at $800.",
        "warranty": "We offer a 1-year hardware warranty.",
        "payment": "We accept Cards, PayPal, and UPI.",
        "return": "7-day return policy for unopened items.",
        "product": "We offer laptops, smartphones, and tablets.",
        "service": "We provide 24/7 technical support and free shipping.",
        "warranty": "Our products have a 1-year replacement warranty.",
        "order": "You can track your order using your ID on our website.",
    }

    print("Customer Bot: Hello! Ask me about products or services (type 'exit')")

    while True:
        user = input("You: ").lower()
        if user == "exit": break

        # Check for keywords
        found = False
        for key in data:
            if key in user:
                print("Bot:", data[key])
                found = True
                break
        
        if not found:
            print("Bot: Sorry, try asking about: Laptop, Warranty, or Payment.")

customer_bot()
