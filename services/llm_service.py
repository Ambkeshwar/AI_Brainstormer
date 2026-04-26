from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_essay(answers):
    prompt = f"""
    Generate a 350-word college essay.

    Structure:
    Hook + Story + Reflection + Skills + Future + Conclusion

    Data:
    Experience: {answers[0]}
    Learning: {answers[1]}
    Skills: {answers[2]}
    Goal: {answers[3]}
    Connection: {answers[4]}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content