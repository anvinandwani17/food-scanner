# AI Smart Food Scanner

An AI-powered web application that analyzes images of food using Google's Gemini Vision API. It identifies the food, estimates nutritional values (calories, protein, carbs, fat, vitamins), provides a health score, and categorizes the food into health categories.

## Features

- **Drag and Drop Interface:** Easy-to-use modern glassmorphism UI for image upload.
- **Nutrition Analysis:** Automatically calculates calories, protein, carbs, fat, and more.
- **Dietary Advice:** Offers helpful dietary advice or facts about the identified food.
- **Health Scoring Systems:** Ranks the food on a 1-10 health score with a categorization (e.g., "Highly Nutritious", "Moderate", "Indulgent").

## Technology Stack

- **Frontend:** HTML5, Vanilla JavaScript, CSS3 (Custom Glass-morphic design).
- **Backend:** Python, Flask, Flask-CORS.
- **AI Model:** Google Gemini API (`gemini-2.5-flash`).

## Prerequisites

- Python 3.8+
- [Git](https://git-scm.com/)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/anvinandwani17/food-scanner.git
   cd food-scanner
   ```

2. **Set up the virtual environment & install dependencies:**
   ```bash
   cd backend
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   
   pip install Flask flask-cors python-dotenv google-genai pillow
   ```

3. **Configure Environment Variables:**
   Create a `.env` file inside the `backend` folder and add your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Running the Application

1. **Start the Backend Server:**
   ```bash
   cd backend
   # Ensure your virtual environment is still activated
   python app.py
   ```
   The Flask server should now be running locally securely at `http://localhost:5000`.

2. **Open the Frontend:**
   Simply open the `frontend/index.html` file in any modern web browser.

## How to use

1. Open `index.html` on your browser.
2. Drag and drop a clear picture of an item of food or click to browse.
3. Click on the "Analyze Nutrition Now" button.
4. Review your food name, precise macros, vitamins, and health score!

## License

This project is licensed under the MIT License.
