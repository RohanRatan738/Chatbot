import requests

# This is the address of our "Waiter" (the main.py server)
API_URL = "http://127.0.0.1:8000/get-recipe"

print("--- Recipe Chatbot ---")
print("Enter your ingredients (e.g., 'Egg, Onions'). Type 'quit' to exit.")

while True:
    # Ask you for ingredients
    user_input = input("\nYou: ")

    if user_input.lower() == 'quit':
        break

    try:
        # This is "You" placing an order with the "Waiter".
        # It sends your ingredients (user_input) to the API_URL.
        response = requests.post(API_URL, json={"ingredients": user_input})

        # Get the recipe back from the "Waiter"
        recipe = response.json()['recipe']

        # Print the recipe on your screen
        print(f"Recipe Bot: {recipe}")

    except:
        # This happens if the "Waiter" (main.py) is not running
        print("Error: Cannot connect to the recipe server.")
        print("Please make sure 'main.py' is running in another terminal.")
        break