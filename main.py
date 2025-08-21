from fastapi import FastAPI
import random
import google.generativeai as genai

# Initialize FastAPI
app = FastAPI()

# Configure Gemini API key
genai.configure(api_key="AIzaSyBd76U1WaPgZ9nbgJeCX3uYZbr6XmX-C8k")

# Global dictionary to store generated comments
comments_bank = {}

# Function to generate 50 comments for a score using AI
def generate_comments_for_score(score: int, grade: str):
    prompt = f"""
    Generate 50 unique, professional, and encouraging one-sentence performance comments 
    for a student who scored {score} (Grade {grade}). 
    Each comment must be different, not numbered, and not repeat itself.
    """
    
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    # Split into individual comments (assuming AI returns a list separated by newlines)
    comments = [c.strip("-•. ") for c in response.text.split("\n") if c.strip()]
    
    # Store only up to 50
    comments_bank[score] = comments[:50]

# Function to calculate grade
def calculate_grade(score: int) -> str:
    if score <= 40:
        return "F"
    elif score <= 45:
        return "E"
    elif score <= 50:
        return "D"
    elif score <= 60:
        return "C"
    elif score <= 70:
        return "B"
    else:
        return "A"

# Route: Welcome
@app.get("/")
def welcome():
    return {"message": "Welcome to the Student Comment Generator API 🚀"}

# Route: Generate Comment
@app.get("/comment")
def get_comment(student: str, score: int):
    if score < 0 or score > 100:
        return {"error": "Invalid score, must be between 0 and 100."}
    
    grade = calculate_grade(score)

    # If we don't already have comments for this score, generate them
    if score not in comments_bank:
        generate_comments_for_score(score, grade)

    # Randomly pick one from the stored 50
    comment = random.choice(comments_bank[score])

    return {
        "student": student,
        "score": score,
        "grade": grade,
        "comment": comment
    }
