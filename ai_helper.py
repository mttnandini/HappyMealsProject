import openai

# 1️⃣ Add your real OpenAI API key here
openai.api_key = "sk-xxxxxxxxxxxxxxxxxxxxxxxxx"  # replace this

def generate_recipe_with_ai(ingredients, cooking_time, craving, health_condition, language):
    prompt = f"""
    You are a world-class chef. Based on the following details, suggest a unique recipe:
    - Ingredients: {ingredients}
    - Cooking Time: {cooking_time} minutes
    - Craving: {craving}
    - Health Condition: {health_condition}
    - Language: {language}

    Return:
    1. Recipe Title
    2. Ingredient List with measurements
    3. Step-by-step Instructions
    4. Approximate Nutrition Info
    """

    # 2️⃣ Call OpenAI to generate text
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8,
        max_tokens=500,
    )

    return response["choices"][0]["message"]["content"]
