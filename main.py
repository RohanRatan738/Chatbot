from fastapi import FastAPI
from pydantic import BaseModel
import ollama

# Create the server app
app = FastAPI()

# This is our instruction message for the AI.
# It tells the "Chef" to *only* give us recipes.
SYSTEM_PROMPT = """
You are a recipe bot. A user will give you ingredients.
You must reply with a simple, easy-to-follow recipe.
List the ingredients first, then the instructions.
"""

# This sets up what our ingredient message should look like
class ChatRequest(BaseModel):
    ingredients: str

# This creates the main "button" for our app.
# It listens for messages at the address "/get-recipe"
@app.post("/get-recipe")
async def get_recipe(request: ChatRequest):
    try:
        # This is the "Waiter" talking to the "Chef".
        # It gives the Chef the system prompt and the user's ingredients.
        response = ollama.chat(
            model='gemma:2b',
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': request.ingredients},
            ]
        )

        # Get the recipe text from the AI's response
        recipe_text = response['message']['content']

        # Send the recipe back to the "Customer"
        return {"recipe": recipe_text}

    except Exception as e:
        # If something goes wrong, send an error
        return {"recipe": f"Sorry, the AI chef is busy. Error: {e}"}