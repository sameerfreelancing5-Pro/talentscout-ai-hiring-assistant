TalentScout AI Hiring Assistant
📌 Project Overview

TalentScout AI Hiring Assistant is an intelligent chatbot built using Python and Streamlit.
It assists a fictional recruitment agency in conducting initial candidate screening.

The chatbot collects essential candidate information and dynamically generates technical questions based on the candidate's declared tech stack using a Large Language Model (LLM).

This project demonstrates:

Prompt engineering
Context-aware conversation handling
LLM integration
AI-driven question generation
Secure API handling using environment variables
🚀 Features
✔ Candidate Information Collection
Full Name
Email Address
Phone Number
Years of Experience
Desired Position(s)
Current Location
Tech Stack
✔ Tech Stack-Based Question Generation
Generates 3–5 technical questions per technology
Dynamically adapts to different stacks
Maintains conversation context
✔ Context Handling
Sequential data collection
Session-based memory using Streamlit session state
✔ Fallback Mechanism
Handles invalid or unexpected input
Prevents application crashes using exception handling
✔ Secure API Handling
API key stored securely using .env
No hardcoded credentials
🛠 Tech Stack
Python
Streamlit
OpenAI API (LLM)
python-dotenv
Virtual Environment (venv)
🧠 Prompt Design Strategy

The system prompt is carefully crafted to:

Stay within recruitment domain
Generate relevant technical screening questions
Avoid off-topic responses
Maintain professional tone

Prompt structure includes:

Role definition (Hiring Assistant)
Context injection (candidate tech stack)
Clear instruction to generate structured questions
🔐 Data Privacy Considerations
No permanent storage of candidate data
All inputs remain session-based
API key managed via environment variables
Simulated usage environment (no real data persistence)
📦 Installation & Setup
1️⃣ Clone the repository
git clone <your-repo-link>
cd talentscout-chatbot
2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Add API Key

Create a .env file:

OPENAI_API_KEY=your_api_key_here
5️⃣ Run the application
streamlit run app.py
📂 Project Structure
talentscout-chatbot/
│
├── app.py
├── llm_engine.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env
⚙️ Architectural Design
UI Layer → Streamlit
Business Logic → app.py
LLM Interaction → llm_engine.py
Prompt Templates → prompts.py
Secure Config → .env

The architecture separates UI from LLM logic for modularity and scalability.

🚧 Challenges Faced
Managing conversation flow without losing context
Designing flexible prompts for diverse tech stacks
Handling API errors gracefully
Avoiding hallucinated responses
🔮 Future Improvements
Sentiment analysis integration
Candidate answer scoring system
Database integration
Cloud deployment (AWS/GCP)
Multi-language support
🎥 Demo

(Attach Loom link here)

👨‍💻 Author

Developed as part of AI/ML Internship Assignment.
