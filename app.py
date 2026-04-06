import streamlit as st
from datetime import datetime

# -------------------------------
# QUESTIONS
# -------------------------------
questions = [
    ("How comfortable do you feel studying under warm, dim lighting in the evening?",
     ["Very comfortable", "Comfortable", "Neutral", "Uncomfortable", "Very uncomfortable"]),

    ("How often do you adjust lighting for relaxation?",
     ["Always", "Often", "Sometimes", "Rarely", "Never"]),

    ("How does soft lighting affect your concentration?",
     ["Greatly improves", "Improves", "No effect", "Reduces", "Greatly reduces"]),

    ("How relaxed do you feel under bright lighting?",
     ["Very relaxed", "Relaxed", "Neutral", "Tense", "Very tense"]),

    ("How often does lighting affect your mood?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How easy is it to focus in soft lighting?",
     ["Very easy", "Easy", "Moderate", "Difficult", "Very difficult"]),

    ("How often do you feel tired under bright light?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How effective is dim lighting for relaxation?",
     ["Very effective", "Effective", "Slightly effective", "Ineffective", "Not effective"]),

    ("How often do you experience eye strain?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How satisfied are you with your lighting setup?",
     ["Very satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very dissatisfied"]),

    ("Do you prefer darker environments for studying?",
     ["Always", "Often", "Sometimes", "Rarely", "Never"]),

    ("How does lighting affect your motivation?",
     ["Strongly increases", "Increases", "No effect", "Decreases", "Strongly decreases"]),

    ("How often are you distracted due to lighting?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How balanced is your lighting environment?",
     ["Perfectly", "Mostly", "Moderately", "Poorly", "Not at all"]),

    ("How often do you feel calm and focused together?",
     ["Always", "Often", "Sometimes", "Rarely", "Never"]),

    ("How does lighting affect long study sessions?",
     ["Greatly improves", "Improves", "No effect", "Reduces", "Greatly reduces"]),

    ("How often do you change lighting during study?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How comfortable are your eyes after studying?",
     ["Very comfortable", "Comfortable", "Neutral", "Uncomfortable", "Very uncomfortable"]),

    ("Does lighting affect your performance?",
     ["Never", "Rarely", "Sometimes", "Often", "Always"]),

    ("How well does lighting help you relax without losing focus?",
     ["Very well", "Well", "Moderately", "Poorly", "Very poorly"])
]

# scoring
scores = [0,1,2,3,4]

# states
def interpret(score):
    if score <= 12:
        return "Optimal Lighting & High Relaxation"
    elif score <= 25:
        return "Good Lighting & Effective Study"
    elif score <= 40:
        return "Moderate Comfort & Focus Issues"
    elif score <= 55:
        return "Low Comfort & Reduced Productivity"
    elif score <= 70:
        return "Poor Lighting Impact"
    else:
        return "Critical Lighting Condition"

# -------------------------------
# UI
# -------------------------------
st.title("Soft Lighting & Study Effectiveness Survey")

name = st.text_input("Name")
surname = st.text_input("Surname")
dob = st.text_input("Date of Birth (YYYY-MM-DD)")
student_id = st.text_input("Student ID")

answers = []

for i, (q, opts) in enumerate(questions):
    choice = st.radio(f"Q{i+1}: {q}", opts)
    answers.append(opts.index(choice))

if st.button("Submit"):
    # validation
    if not name or not surname or not student_id:
        st.error("Please fill all fields")
    else:
        total = sum(answers)
        result = interpret(total)

        st.success(f"Score: {total}")
        st.success(f"Result: {result}")