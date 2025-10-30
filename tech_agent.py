
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_response(student_name, manager_name, category, ticket):
    """
    Generate a concise, personalized, and example-rich response email for the learner.
    """

    prompt = f"""
    You are {manager_name}, a professional Data Science program manager and instructor.
    A learner named {student_name} has asked a question related to {category}:
    "{ticket}"

    Write a short, friendly, and clear email addressed to the student.

    Guidelines:
    - Start with a warm greeting using the student's name.
    - Provide a direct and precise explanation of the concept in 2–3 short paragraphs.
    - Include one simple example or code snippet for clarity.
    - Share 1–2 useful reference links (such as documentation, tutorial, or article) for further learning.
    - End with an encouraging closing line and sign off as {manager_name}.
    - Do not use bold or markdown formatting.
    - Keep the language simple, natural, and student-friendly.
    """

    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)
    return response.text.strip()
