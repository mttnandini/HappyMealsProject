from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from ai_helper import generate_recipe_with_ai

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <form action="/search" method="post">
        Ingredients: <input name="ingredients"><br>
        Cooking Time: <input name="cooking_time"><br>
        Craving: <input name="craving"><br>
        Health Condition: <input name="health_condition"><br>
        Language: <input name="language"><br>
        <button type="submit">Generate Recipe</button>
    </form>
    """

@app.post("/search", response_class=HTMLResponse)
def search(
    ingredients: str = Form(...),
    cooking_time: str = Form(...),
    craving: str = Form(...),
    health_condition: str = Form(...),
    language: str = Form(...),
):
    result = generate_recipe_with_ai(ingredients, cooking_time, craving, health_condition, language)
    return f"<h2>Your Recipe:</h2><pre>{result}</pre>"
