print("===============================================================================")

print("Welcome to Computer Science Bootcamp!")

print("===============================================================================")


while True:

    user_input = input("You: ").lower()
    user_input = user_input.replace("?", "")

    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user_input == "how are you":
        print("Bot: I am doing great!")
        print("Bot: How about you?")

    elif user_input in ["fine", "good", "i am fine", "i am good"]:
        print("Bot: That's great!")

    elif user_input == "what is your name":
        print("Bot: My name is CS Bootcamp Bot.")
        print("Bot: I am here to help you learn Computer Science.")
        print("Bot: What topic would you like to explore?")

    elif user_input in ["ai", "what is ai"]:
        print("Bot: AI stands for Artificial Intelligence.")
        print("Bot: It helps machines perform intelligent tasks.")
        print("Bot: Would you like to learn about ML?")

    elif user_input in ["ml", "what is ml"]:
        print("Bot: ML stands for Machine Learning.")
        print("Bot: It helps computers learn from data.")
        print("Bot: You can also ask me about DL.")

    elif user_input in ["dl", "what is dl"]:
        print("Bot: DL stands for Deep Learning.")
        print("Bot: It uses neural networks to learn patterns.")
        print("Bot: Would you like to explore Generative AI?")

    elif user_input in ["generative", "generative ai"]:
        print("Bot: Generative AI can create text, images and music.")
        print("Bot: ChatGPT is an example of Generative AI.")

    elif user_input == "agentic ai":
        print("Bot: Agentic AI can plan and perform tasks.")
        print("Bot: It can make decisions to achieve a goal.")

    elif user_input in ["python", "what is python"]:
        print("Bot: Python is a programming language.")
        print("Bot: It is easy to learn and widely used.")
        print("Bot: Would you like to learn about operators?")

    elif user_input in ["operators", "what are operators"]:
        print("Bot: Operators are used to perform operations.")
        print("Bot: Examples are +, -, *, /.")
        print("Bot: You can also ask about Data Types.")

    elif user_input in ["data types", "what are data types"]:
        print("Bot: Data types define the type of data.")
        print("Bot: Examples are int, float, str and bool.")

    elif user_input in ["yes", "sure", "okay"]:
        print("Bot: Great! Please type the topic name.")
        print("Bot: Example: AI, ML, Python or Operators.")

    elif user_input in ["no", "not now"]:
        print("Bot: No problem!")
        print("Bot: You can ask me something else.")

    elif user_input in ["thank you", "thanks"]:
        print("Bot: You're welcome!")
        print("Bot: Happy learning!")

    elif user_input in ["bye", "exit"]:
        print("Bot: Goodbye!")
        print("Bot: Keep learning and have a great day!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
        print("Bot: Please ask me about Computer Science.")