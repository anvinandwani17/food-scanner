import os
import json
from google import genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API Client
API_KEY = os.getenv("GEMINI_API_KEY")

def predict_food(img_path):
    if not API_KEY:
        return {"error": "Gemini API key is not configured."}

    try:
        img = Image.open(img_path)
        client = genai.Client(api_key=API_KEY)
        
        prompt = """
        Analyze this image and identify the food. Provide the nutritional information per standard serving size.
        You MUST respond in valid JSON format ONLY, without any markdown formatting such as ```json or ```. 
        Ensure the response is a single JSON object with the following exact keys:
        - food_name: The name of the food
        - calories: e.g., "52 kcal"
        - protein: e.g., "0.3 g"
        - carbs: e.g., "14 g"
        - fat: e.g., "0.2 g"
        - advice: A short, helpful piece of dietary advice or fact about this food
        - vitamins: e.g., "Vitamin C, Potassium"
        - health_score: A number between 1 and 10 representing how healthy it is (10 being incredibly healthy, 1 being very unhealthy)
        - health_category: A string. Use exactly one of: "Highly Nutritious", "Moderate", or "Indulgent". (8-10 goes to Highly Nutritious, 5-7 to Moderate, 1-4 to Indulgent)
        """
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[prompt, img]
        )
        
        text_response = response.text.strip()
        
        # Clean up possible markdown wrappers
        if text_response.startswith('```json'):
            text_response = text_response[7:-3].strip()
        elif text_response.startswith('```'):
            text_response = text_response[3:-3].strip()
            
        result = json.loads(text_response)
        
        return result
        
    except Exception as e:
        print(f"Error during Gemini processing: {e}")
        return {"error": "Failed to analyze the image using Gemini."}