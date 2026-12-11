# 🤖 PyBot – Rule-Based AI Chatbot Using Python

**PyBot** is a simple interactive, rule-based chatbot developed using Python. It simulates basic human-like conversations by identifying keywords in user messages and responding with predefined answers.

The chatbot provides time-based greetings, answers general questions, responds to technology-related queries, shares jokes, and handles basic conversations through a command-line interface.

## ✨ Features

- **Time-Based Greetings:** Automatically greets users based on the current time (Morning, Afternoon, Evening, or Night).
- **Interactive Conversations:** Allows users to communicate with the chatbot through text input.
- **Keyword-Based Responses:** Identifies keywords in user messages and provides relevant predefined responses.
- **General Conversation:** Responds to greetings and common personal questions.
- **Technology Knowledge:** Answers basic questions about Python, AI, Machine Learning, Chatbots, and Programming.
- **Emotional Responses:** Recognizes basic expressions such as happiness, sadness, boredom, and tiredness.
- **Fun Conversations:** Tells programming jokes and shares interesting facts.
- **Exit Functionality:** Allows users to end the conversation using commands like `bye`, `goodbye`, `see you`, or `exit`.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| datetime | Time-based greetings |
| Dictionary | Stores predefined chatbot responses |
| Functions | Organizes chatbot logic |
| Loops | Maintains continuous conversations |
| Conditional Statements | Handles greeting and exit conditions |
| String Methods | Processes and matches user input |

## 📂 Project Structure

```text
Python-Rule-Based-Chatbot/
│
└── main.py
```

## ⚙️ Installation & Execution

**Step 1: Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**Step 2: Navigate to the project directory**

```bash
cd Python-Rule-Based-Chatbot
```

**Step 3: Run the Python application**

```bash
python main.py
```

No external libraries are required. The project uses Python's built-in `datetime` module.

## 💬 Sample Conversation

```text
=============================================
       🤖 WELCOME TO PYTHON CHATBOT
=============================================

Bot: Good Evening! Nice to see you.
I am your personal AI assistant.

Please ask your question: hello

Bot Response: Hi! Welcome. How can I help you?

Please ask your question: who are you

Bot Response: I am your personal chatbot, created using Python.

Please ask your question: what is python

Bot Response: Python is a popular, high-level programming language.

Please ask your question: tell me a joke

Bot Response: Why do programmers prefer dark mode?
Because light attracts bugs!

Please ask your question: bye

Bot Response: Goodbye! Have a wonderful day.
```

## 🧠 How It Works

PyBot follows a simple rule-based approach:

1. Displays a welcome message.
2. Detects the current system time and displays an appropriate greeting.
3. Accepts questions from the user.
4. Converts user input into lowercase.
5. Searches for matching keywords in the predefined response dictionary.
6. Returns the corresponding response if a match is found.
7. Displays a default response if no matching keyword is found.
8. Continues the conversation until the user enters an exit command.

## 🎯 Learning Outcomes

This project helped me practice and understand:

- Python fundamentals and syntax.
- Dictionary operations and key-value pairs.
- Defining and calling functions.
- Using `while` loops and `for` loops.
- Conditional statements (`if`, `elif`, `else`).
- User input handling.
- String manipulation and keyword matching.
- Working with Python's built-in modules.

## 🚀 Future Improvements

Some features planned for future versions:

- Add random responses for more natural conversations.
- Implement a built-in calculator.
- Add current date and time information.
- Introduce a help command to display available chatbot commands.
- Improve keyword matching and response accuracy.
- Save conversation history in a text file.

## 👨‍💻 Author

**Python Beginner Project**

Developed as a hands-on project to strengthen Python programming fundamentals and understand the working of a basic rule-based chatbot.

---

⭐ If you find this project interesting, feel free to star this repository!
