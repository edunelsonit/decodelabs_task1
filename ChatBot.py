
def rule_based_chatbot():
    print("Hello! I am a NelsonictBot. Type 'exit' or 'bye' to quit.\n")
    
    while True:
        
        user_input = input("You: ").strip().lower()
        if user_input in ["exit", "quit", "bye", "goodbye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break 
       
        elif user_input in ["hello", "hi", "hey", "greetings"]:
            print("Chatbot: Hello there! How can I help you today?")
            
        
        elif "how are you" in user_input:
            print("Chatbot: I'm just a bundle of code, but I'm running smoothly! How about you?")
            
        elif "your name" in user_input:
            print("Chatbot: You can call me NelsonictBotbye!")
            
        elif "help" in user_input:
            print("Chatbot: I can respond to greetings, tell you my name, or say goodbye. Try asking 'how are you'!")
            
        else:
            print("Chatbot: I'm sorry, I don't understand that yet. Type 'help' to see what I can do.")

if __name__ == "__main__":
    rule_based_chatbot()