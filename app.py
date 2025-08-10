import streamlit as st
import requests
import json
import os

# List of scholarships

SCHOLARSHIP_LIST = 'sample_scholarships.json'
OLLAMA_MODEL = 'mistral'
OLLAMA_URL = 'http://localhost:11434/api/generate'

def load_scholarships():

# Finds and returns schoalrships

    if os.path.exists(SCHOLARSHIP_LIST):
        with open (SCHOLARSHIP_LIST, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def call_ollama(prompt, system_message="you are a helpful assistant"):
        try:
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "system": system_message,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=payload, timeout=1500)# Increased timeout
        response.raise_for_status()
        return response.json().get('response', '').strip()
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to Ollama: {e}. Please ensure the Ollama application is running.")
        return None

    # Seperates and organizes your workflow

st.set_page_config(layout = "wide", page_title = "AI Scholarship Assitant")
st.title("AI Powered Scholar Maker")
st.write("This tool assists with your search for scholarships and improves your essays")

tab1, tab2 = st.tabs(["Resume Analyzer & Scholarship Finder", "Essay Reviewer"])

with tab1:
    st.header("Lets Analyze Your Resume & Find Matches For You")

with tab2:
    st.header("Lets Review Your Essays")
    st.write("Paste your essay text below to get detailed, constructive feedback from your local AI")

    resume_text = st.text_area("Resume Text", height=300, placeholder="Paste your resume here...")
    if st.button("Analyze and Find Matches"):
        if resume_text:
            with st.spinner("Local AI is analyzing your resume..."):
                skill_prompt = f"""
                You are a professional resume parsing assistant.  
                Your task is to extract **only relevant, concrete skills** from the resume text below.  

                Rules:
                - Output ONLY a **comma-separated list** (e.g., Python, React, SQL, Project Management)
                - Do NOT include soft skills unless they are directly tied to a measurable achievement (e.g., 'Leadership' is acceptable if tied to a specific role)
                - Do NOT invent skills not explicitly stated
                - Keep capitalization for proper nouns and programming languages (e.g., Python, JavaScript)
                - Focus on hard skills, technical tools, certifications, and domain expertise
                - Remove duplicates

                RESUME TEXT:
                {resume_text}
                """
                extracted_skills_str = call_ollama(skill_prompt, "You are an expert resume parser.")
                
                if extracted_skills_str:
                    extracted_skills = [skill.strip().lower() for skill in extracted_skills_str.split(',')]
                    st.success("**Extracted Skills:** " + ", ".join(extracted_skills))
                    st.header("2. Top Scholarship Matches")
                    with st.spinner("Finding the best scholarships for you..."):
                        all_scholarships = load_scholarships()
                        scored_scholarships = []
                        for scholarship in all_scholarships:
                            scholarship_keywords = [kw.strip().lower() for kw in scholarship['keywords'].split(',')]
                            score = len(set(extracted_skills) & set(scholarship_keywords))
                            if score > 0:
                                scored_scholarships.append({'score': score, 'details': scholarship})
                        scored_scholarships.sort(key=lambda x: x['score'], reverse=True)
                        if scored_scholarships:
                            for match in scored_scholarships:
                                st.subheader(f"{match['details']['title']} (Match Score: {match['score']})")
                                st.write(f"**Provider:** {match['details']['provider']}")
                                st.write(f"**Amount:** {match['details']['amount']}")
                                st.write(f"**Eligibility:** {match['details']['eligibility']}")
                                st.write(f"**Deadline:** {match['details']['deadline']}")
                                st.divider()
                        else:
                            st.warning("No matching scholarships found based on your extracted skills.")
        else:

    
    essay_prompt_text = st.text_input("Optional: What is the essay prompt?", placeholder="e.g., Describe a time you demonstrated leadership.")
essay_text = st.text_area("Essay Text", height=400)
    if st.button("Get Essay Feedback"):
        if essay_text:
            with st.spinner("Local AI is reviewing your essay... This may take a moment."):
                feedback_prompt = f"""
                You are an expert university admissions advisor and essay coach.

                Your job is to:
                1. **Evaluate the essay for admissions competitiveness** using the essay prompt: '{essay_prompt_text}'.
                2. Provide a **numerical score from 1 to 10** for:
                   - Storytelling & Engagement
                   - Relevance to Prompt
                   - Emotional Impact
                   - Grammar & Clarity
                   - Structure & Flow
                3. Identify **3–5 key strengths** with short explanations.
                4. Identify **3–5 areas for improvement** with examples from the essay.
                5. Give **specific, actionable rewrite suggestions** for each weakness.
                6. Provide a **revised sample paragraph** that demonstrates your improvements.
                7. Summarize the overall impression and **admissions likelihood**.

                Essay text:
                {essay_text}
                """
                feedback = call_ollama(feedback_prompt)
                if feedback:
                    st.markdown("### AI Feedback:")
                    st.markdown(feedback)
        else:
            st.warning("Please paste your essay text to get feedback.")

