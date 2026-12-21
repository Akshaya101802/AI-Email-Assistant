
import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Email Assistant")
st.caption("Smart Email Summarization and AI Reply Generator")
st.divider()

# Sample emails for public demo
emails = [
    {
        "sender": "student@example.com",
        "subject": "Internship Opportunity",
        "body": """Hello Team,

I am interested in your Python and AI internship program.
Please share the duration, fees and registration details.

Thank you."""
    },
    {
        "sender": "hr@example.com",
        "subject": "Interview Invitation",
        "body": """Dear Candidate,

We are pleased to invite you for an interview.
Please confirm your availability for the interview.

Regards,
HR Team"""
    },
    {
        "sender": "client@example.com",
        "subject": "Project Update",
        "body": """Hello,

Could you please share the latest project progress?
We would also like to know the expected completion date.

Thanks."""
    }
]

def generate_ai_response(prompt):
    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:
        st.error("AI setup is incomplete. Please configure the Gemini API key.")
        return None

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        st.error(f"AI Error: {e}")
        return None

st.info("Demo Mode: These are sample emails. No personal Gmail account is connected.")

for index, email in enumerate(emails):
    with st.container(border=True):
        st.subheader(f"📩 Email {index + 1}")
        st.write("**From:**", email["sender"])
        st.write("**Subject:**", email["subject"])

        with st.expander("Read Email"):
            st.write(email["body"])

        if st.button("📌 Summarize Email", key=f"summary_{index}"):
            with st.spinner("Generating summary..."):
                result = generate_ai_response(
                    "Summarize this email in 3 simple bullet points:\n"
                    + email["body"]
                )
                if result:
                    st.session_state[f"summary_result_{index}"] = result

        if f"summary_result_{index}" in st.session_state:
            st.markdown("**📌 AI Email Summary**")
            st.write(st.session_state[f"summary_result_{index}"])

        if st.button("🤖 Generate AI Reply", key=f"reply_{index}"):
            with st.spinner("Generating reply..."):
                result = generate_ai_response(
                    "Write a professional and friendly email reply. "
                    "Return only the reply.\n"
                    f"Sender: {email['sender']}\n"
                    f"Subject: {email['subject']}\n"
                    f"Email: {email['body']}"
                )
                if result:
                    st.session_state[f"reply_result_{index}"] = result

        if f"reply_result_{index}" in st.session_state:
            st.markdown("**🤖 AI Generated Reply**")
            st.text_area(
                "Review your reply:",
                value=st.session_state[f"reply_result_{index}"],
                height=180,
                key=f"edited_reply_{index}"
            )

st.divider()
st.caption("AI Email Assistant | Python | Streamlit | Google Gemini")
