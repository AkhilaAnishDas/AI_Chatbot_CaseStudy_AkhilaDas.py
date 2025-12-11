import json
from chatbot_utils import preprocess_text

class ChatBot:
    def __init__(self, name, knowledge_file="knowledge_base.json", history_file="chat_history.txt"):
        self.name = name
        self.knowledge_file = knowledge_file
        self.history_file = history_file
        self.conversation_log = []
        self.knowledge_base = self.load_knowledge_base()

    def load_knowledge_base(self):
        try:
            with open(self.knowledge_file, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            print("Knowledge base not found. Starting empty.")
            return {}

    def get_response(self, user_input):
        user_input_processed = preprocess_text(user_input)
        response = None

        # Exact match first
        if user_input_processed in self.knowledge_base:
            response = self.knowledge_base[user_input_processed]
        else:
            # Keyword-based responses
            if any(greet in user_input_processed for greet in ["hello", "hi", "hey"]):
                response = "Hi! How can I help you today?"
            elif "python" in user_input_processed:
                response = "Python is a high-level programming language used in web development, AI, data science, and more."
            elif "joke" in user_input_processed:
                response = "Why did the computer show up at work late? It had a hard drive!"
            elif any(smalltalk in user_input_processed for smalltalk in ["how are you", "how are you doing"]):
                response = "I'm just a bot, but I'm doing great! How about you?"
            else:
                response = "I'm not sure about that. Can you ask something else?"

        # Log conversation
        self.conversation_log.append(f"User: {user_input}\nBot: {response}")
        return response

    def save_history(self):
        with open(self.history_file, "a") as f:
            for line in self.conversation_log:
                f.write(line + "\n")
        self.conversation_log = []

    def chat(self):
        from chatbot_utils import chatbot_ready

        @chatbot_ready
        def start_chat():
            while True:
                user_input = input("User: ")
                if user_input.lower() in ["exit", "quit"]:
                    print("Bot: Goodbye! Have a great day.")
                    self.save_history()
                    break
                response = self.get_response(user_input)
                print(f"Bot: {response}")

        start_chat()
