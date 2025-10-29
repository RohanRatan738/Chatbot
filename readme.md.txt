Local AI Recipe Chatbot
This project is a fully local chatbot that suggests recipes based on ingredients you provide. It runs entirely on your machine without needing any external APIs.

It's built with three main parts:

Ollama (The "Chef"): A local service that runs an open-source AI model (gemma:2b) to generate the recipes.

FastAPI Server (The "Waiter"): A Python script (main.py) that creates a local API. It takes your ingredient list and passes it to the AI "Chef."

CLI Chatbot (The "Customer"): A Python script (chatbot_cli.py) that provides a simple command-line interface for you to talk to the "Waiter."

How It Works
You run the chatbot_cli.py script in your terminal.

You type in your ingredients (e.g., "Chicken, Tomato, Garlic").

The chatbot script sends your message to the main.py server (the "Waiter").

The server receives the message and passes it to the Ollama AI (the "Chef").

The AI generates a recipe and sends it back to the server.

The server sends the recipe back to your chatbot script.

The chatbot prints the recipe for you to see.

Files in This Project
main.py: The FastAPI server (the "Waiter"). It listens for requests, communicates with the Ollama AI, and sends back responses.

chatbot_cli.py: The command-line chatbot (the "Customer"). This is the script you run to interact with the bot.

requirements.txt: A list of all the Python libraries needed for this project (FastAPI, Uvicorn, Ollama, Requests).

venv/ (Folder): The Python virtual environment that holds all the installed libraries just for this project.

Setup and Installation
Follow these steps exactly to set up the project.

Step 1: Install Ollama (The AI "Chef")
You only need to do this step once.

Go to https://ollama.com/ and download the installer for Windows.

Run the installer.

Once installed, open a Command Prompt and download the gemma:2b AI model. This is our "cookbook."

Bash

ollama pull gemma:2b
Ollama will now run in the background on your computer.

Step 2: Set Up the Python Project
Open this RecipeChatbot folder in VS Code.

Open a new terminal in VS Code (Terminal > New Terminal).

Click the dropdown arrow next to the + icon and select Command Prompt.

Create the virtual environment "bubble":

Bash

py -m venv venv
Activate the "bubble":

Bash

.\venv\Scripts\activate.bat
(You will see (venv) appear in your terminal line)

Install all the required tools:

Bash

pip install -r requirements.txt
How to Run the Chatbot
This project requires two terminals to be running at the same time.

Terminal 1: Start the "Waiter" (Server)
Open your first Command Prompt terminal in VS Code.

Make sure your (venv) is active. (If not, run .\venv\Scripts\activate.bat).

Start the FastAPI server:

Bash

uvicorn main:app --reload
Leave this terminal running. It will show Application startup complete.

Terminal 2: Start the "Customer" (Chatbot)
Open a second Command Prompt terminal by clicking the + icon.

Make sure to activate the (venv) in this terminal too:

Bash

.\venv\Scripts\activate.bat
Run the chatbot client script:

Bash

py chatbot_cli.py
Sample Usage
You will type in Terminal 2.

(venv) C:\Users\YourName\Desktop\RecipeChatbot> py chatbot_cli.py
--- Recipe Chatbot ---
Enter your ingredients (e.g., 'Egg, Onions'). Type 'quit' to exit.

You: Egg, Onions
Recipe Bot: Here's a simple recipe for an Onion Omelette:

**Ingredients:**
* 2 large eggs
* 1/4 cup finely chopped onion
* 1 tbsp milk (optional)
* 1 tbsp butter
* Salt and pepper to taste

**Instructions:**
1.  Crack the eggs into a bowl. Add milk, salt, and pepper. Whisk well.
2.  Heat the butter in a pan over medium heat.
3.  Add the onions and cook until soft (about 2-3 minutes).
4.  Pour the whisked eggs over the onions.
5.  Cook until the edges are set, then fold the omelette in half.
6.  Serve hot!

You: chicken, rice, soy sauce
Recipe Bot: Here's a quick recipe for Chicken Fried Rice:
...