#Rule based AI Python Chatbot
import datetime
print("=" * 45)
print("       🤖 WELCOME TO PYTHON CHATBOT")
print("=" * 45)
print("")

# Time-Based Greeting Function

def timeBasedGreeting():
    currentHour = datetime.datetime.now().hour
    if currentHour >= 5 and currentHour < 12:
        return "Good Morning! Have a wonderful day."

    elif currentHour >= 12 and currentHour < 17:
        return "Good Afternoon! How can I help you?"

    elif currentHour >= 17 and currentHour < 21:
        return "Good Evening! Nice to see you."

    else:
        return "Good Night! Hope you are doing well."
    
print("Bot:", timeBasedGreeting())
print("  I am your personal AI assistant.")
print("")

responses = {
    # Greetings
    "hello": "Hi! Welcome. How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey there! How can I assist you?",
    "good morning": "Good morning! Have a wonderful day.",
    "good afternoon": "Good afternoon! How can I help you?",
    "good evening": "Good evening! Hope you are doing well.",

    # General conversation
    "how are you": "I am very fine. Thank you! How about you?",
    "what are you doing": "I am here, waiting to chat with you.",
    "who are you": "I am your personal chatbot, created using Python.",
    "what is your name": "My name is PyBot. You can call me your AI assistant.",
    "are you human": "No, I am a chatbot created using Python.",
    "are you ai": "Yes! I am a simple AI chatbot.",
    "how old are you": "I don't have an age. I am a computer program.",
    "where are you from": "I live inside your computer!",

    # Personal questions
    "what can you do": "I can answer questions, have conversations and help you with basic tasks.",
    "can you help me": "Of course! Tell me what you need help with.",
    "are you intelligent": "I am still learning. My goal is to become smarter!",
    "do you have feelings": "I don't have feelings, but I can understand and respond to your messages.",
    "do you sleep": "No! I am always ready to chat.",

    # Positive responses
    "thank you": "You're most welcome!",
    "thanks": "Happy to help!",
    "nice": "Glad you liked it!",
    "great": "That's wonderful!",
    "awesome": "Absolutely awesome!",
    "good": "Great! Keep it up.",

    # Negative responses
    "sorry": "No problem! Don't worry.",
    "i am sad": "I am sorry to hear that. Would you like to talk about it?",
    "i am happy": "That's amazing! Keep smiling.",
    "i am bored": "Let's have a fun conversation!",
    "i am tired": "You should take some rest. Your health matters.",

    # Technology
    "what is python": "Python is a popular, high-level programming language.",
    "what is ai": "AI stands for Artificial Intelligence. It enables machines to perform tasks that typically require human intelligence.",
    "what is chatbot": "A chatbot is a computer program designed to communicate with humans.",
    "what is machine learning": "Machine Learning is a branch of AI that allows computers to learn from data.",
    "what is programming": "Programming is the process of writing instructions for computers.",

    # Fun
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "tell me something interesting": "Honey never spoils. Archaeologists have found ancient honey that is thousands of years old.",
    "do you like me": "Of course! I enjoy chatting with you.",
    "are you funny": "I try my best! My jokes sometimes need debugging.",

    # Ending conversation
    "bye": "Goodbye! Have a wonderful day.",
    "goodbye": "See you soon! Take care.",
    "see you": "See you again! Have a great day.",
    "exit": "Thank you for chatting with me. Goodbye!"
}

#Method or Function to get response of ChatBot
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion: 
            return responses[eachKey]
    return "Sorry, I don't know the answer yet."

#Take user input
while True:
    userInput = input("Please ask your question: ").lower().strip()
    if userInput in ["bye", "goodbye", "see you", "exit"]:
        print("Bot Response:", responses[userInput])
        break
    reply = getResponseOfBot(userInput)
    print("Bot Response:", reply)