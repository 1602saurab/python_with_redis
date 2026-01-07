
from chat_memory import add_message, get_recent_messages 

if __name__ == "__main__":
    user_id = "Mohit" 

    add_message(user_id, "Hi")
    add_message(user_id, "What is your name?")
    add_message(user_id, "Is this product available?") 
    add_message(user_id, "I love pizza") 

    messages = get_recent_messages(user_id) 

    print("Recent Chat History:") 
    for i in messages:
        print("-", i) 