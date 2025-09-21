# Simple demo chatbot (replace with better NLP later)
def get_chatbot_response(user_input: str) -> str:
    if "hello" in user_input.lower():
        return "👋 Hello! I’m SenseAI. How can I help you today?"
    elif "disease" in user_input.lower():
        return "I can explain symptoms or check images if you upload them."
    return "I’m not sure, but I’ll learn more soon!"
