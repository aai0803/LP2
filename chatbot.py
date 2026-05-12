chat_data = {
    "hello": "Hello! Welcome to our customer support chat.",
    "hi": "Hi! How can I help you today?",
    "what products do you have": "We have bags, watches, clothes, electronics, mobile accessories, laptops, headphones, sunglasses, perfumes, jewelry, wallets, belts, sports items, and home appliances.",
    "where is my order": "Please share your order ID to check the order status.",
    "order status": "Please enter your order number for order details.",
    "delivery time": "Delivery usually takes 3 to 5 working days.",
    "return policy": "You can return the product within 7 days of delivery.",
    "refund policy": "Refund will be processed within 5 to 7 working days.",
    "contact number": "Our customer care number is 7499542760.",
    "customer care": "You can contact customer care at 7499542760.",
    "thank you": "You are welcome!",
    "bye": "Thank you for visiting. Have a nice day!"
}

def chatbot():

    print("Chatbot: Hello! Type 'bye' to exit.")

    while True:

        user_input = input("You: ").lower().strip()

        found = False

        for question in chat_data:

            if question in user_input:

                print("Chatbot:", chat_data[question])

                found = True

                break

        if user_input == "bye":

            print("Chatbot: Thank you for visiting. Goodbye!")

            break

        if not found and user_input != "bye":

            print("Chatbot: Sorry, I do not understand your question. Please contact support.")

chatbot()



#OUTPUT
/* Chatbot: Hello! Type 'bye' to exit.
You: hi
Chatbot: Hi! How can I help you today?
You: what products do you have
Chatbot: We have bags, watches, clothes, electronics, mobile accessories, laptops, headphones, sunglasses, perfumes, jewelry, wallets, belts, sports items, and home appliances.
You: where is my order
Chatbot: Please share your order ID to check the order status.
You: order status
Chatbot: Please enter your order number for order details.
You: : return policy
Chatbot: You can return the product within 7 days of delivery.
You: refund policy
Chatbot: Refund will be processed within 5 to 7 working days.
You: : thank you
Chatbot: You are welcome!
You: bye
Chatbot: Thank you for visiting. Have a nice day!
Chatbot: Thank you for visiting. Goodbye!
PS C:\Users\morep\OneDrive\Desktop\TE\LP-II>  */