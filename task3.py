# Basic Chatbot Program (Improved Version)
# This chatbot can reply to more user inputs

def chatbot_reply(user_text):
    
    user_text = user_text.lower()
    
    # greetings
    if user_text == "hello" or user_text == "hi":
        return "Hi!"
    
    elif user_text == "good morning":
        return "Good morning!"
    
    elif user_text == "good evening":
        return "Good evening!"
    
    # asking about bot
    elif user_text == "how are you":
        return "I'm fine, thanks!"
    
    elif user_text == "what is your name":
        return "I am a simple chatbot."
    
    elif user_text == "who created you":
        return "I was created by a student."
    
    # basic conversation
    elif user_text == "thank you":
        return "You're welcome!"
    
    elif user_text == "sorry":
        return "It's okay!"
    
    elif user_text == "help":
        return "You can say hello, ask how I am, or say bye."
    
    # exit condition
    elif user_text == "bye":
        return "Goodbye! Have a nice day."
    
    # default reply
    else:
        return "I don't understand that yet, but I'm learning!"

# main program
print("Chatbot started (type 'bye' to exit)")

while True:
    user_input = input("You: ")
    
    reply = chatbot_reply(user_input)
    
    print("Bot:", reply)
    
    if user_input.lower() == "bye":
        break

print("Chatbot ended")