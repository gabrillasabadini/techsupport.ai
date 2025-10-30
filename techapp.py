import streamlit as st
from tech_agent import generate_response
from email_utils import send_email

st.set_page_config(page_title="Tech Assistance Agent", page_icon="🎓")

st.title("🎓 Tech Assistance Ticket Agent")
st.write("Submit your technical question and receive a personalized email response from the Program Manager.")

# --- Input Fields ---
student_name = st.text_input("Student Name")
email = st.text_input("Student Email ID")
manager_name = st.text_input("Program Manager Name")
category = st.selectbox("Category", ["SQL", "Python", "Statistics", "Machine Learning", "Data Science"])
ticket = st.text_area("Describe your issue or question")

# --- Step 1: Generate AI Response ---
if st.button("Raise Ticket"):
    if not student_name or not email or not manager_name or not ticket:
        st.error("⚠️ Please fill in all fields.")
    else:
        with st.spinner("Generating personalized AI response..."):
            ai_response = generate_response(student_name, manager_name, category, ticket)
            st.session_state['ai_response'] = ai_response
            st.session_state['email'] = email
            st.session_state['category'] = category

        st.subheader("📩 Generated Email:")
        st.write(ai_response)

# --- Step 2: Send Email ---
if 'ai_response' in st.session_state:
    st.subheader("📬 Send Response Email")
    if st.button("Send Email"):
        with st.spinner("Sending email..."):
            success = send_email(
                st.session_state['email'],
                subject=f"Response to your {st.session_state['category']} query",
                body=st.session_state['ai_response']
            )
        if success:
            st.success("✅ Email sent successfully!")
            del st.session_state['ai_response']
        else:
            st.error("❌ Failed to send email. Check SMTP settings or .env file.")
