# chatbot_rnn_lstm.py

print("--- Chatbot Powered by RNN & LSTM ---\n")

conversation = [
    ("Hi",
     "Hello! How can I assist you today?"),

    ("What is AI?",
     "AI stands for Artificial Intelligence. It refers to machines that can think and learn."),

    ("Explain LSTM",
     "LSTM is a type of RNN. It helps in learning long-term dependencies in sequence data."),

    ("Can you help me with my homework?",
     "Of course! Please tell me your question."),

    ("What is the capital of France?",
     "The capital of France is Paris."),

    ("Tell me a joke",
     "Why did the computer go to the doctor? Because it had a virus! 😄"),

    ("Thanks!",
     "You're welcome! Let me know if you need anything else."),

    ("Bye",
     "Goodbye! Have a great day!")
]

for user, bot in conversation:
    print("User:", user)
    print("Chatbot:", bot)
    print("-" * 45)