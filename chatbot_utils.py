import string

# Decorator to print a ready message
def chatbot_ready(func):
    def wrapper(*args, **kwargs):
        print("AI Chatbot Ready...")
        print("Type 'exit' to quit the chat.\n")
        return func(*args, **kwargs)
    return wrapper

# Lambda function to preprocess user input: lowercase & remove punctuation
preprocess_text = lambda text: text.lower().translate(str.maketrans('', '', string.punctuation))
