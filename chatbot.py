import random

def chatbot():
    chat_count = 0
    for chat in chats():
        if chat.lower() == "exit":
            print("Goodbye!")
            break

        print(f"Bot: " + random.choice(responses(chat)))
        chat_count += 1

        if chat_count == 3:
            decision = input("Do you want to exit or continue? ")
            if decision.lower() == "exit":
                print("Goodbye!")
                break
            else:
                print("Let's keep talking!")
                chat_count = 0


def chats():
    while True:
        chat = input("How can I help you? ")
        yield chat


def responses(message):
    patterns = [
        (["hi", "hello", "hey"], ["Hello!", "Hi there!", "Hey!"]),
        (["what's your", "name", "who are you"], 
         ["I'm a chatbot created by Aeon Labs.", "You can call me Chatbot."]),
        (["what can you do", "what are your capabilities"], 
         ["I can chat with   you, answer questions, and provide information on a variety of topics."]),
        (["hello", "world"], ["Hello, world!"]), (["how", "are", "you"], 
                                                  ["I'm doing well, thank you!", "I'm great, thanks for asking!"]),
        (["bye", "goodbye"], ["Goodbye!", "See you later!", "Take care!"]), 
        (["france"], ["The capital of France is Paris."]), 
        (["capital"], ["A capital is a city where the government of a country is located."]), 
        (["who"], ["I am a chatbot created by Aeon Labs."]),
    ]

    message = message.lower()
    for keywords, answers in patterns:
        if any(keyword in message for keyword in keywords):
            return answers

    return ["I'm not sure how to respond to that. Can you tell me more?"]


chatbot()