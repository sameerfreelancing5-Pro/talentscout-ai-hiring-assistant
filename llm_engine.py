import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_technical_questions(tech_stack):
    prompt = f"""
    You are a professional technical interviewer.

    Generate 3 technical interview questions for each technology listed below:

    {tech_stack}

    Rules:
    - Questions must assess real-world practical knowledge.
    - Avoid yes/no questions.
    - Keep them concise.
    - Group them under each technology.
    """

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a professional hiring assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content