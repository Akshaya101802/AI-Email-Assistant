
import streamlit as st
from langchain_ollama import ChatOllama
from email_tool import get_gmail_service, get_new_emails, send_email

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide"
)

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

st.title("📧 AI Email Assistant")
st.caption("Smart Gmail Management with Local AI")
st.divider()

# Gmail connection
try:
    service = get_gmail_service()
    st.success("Gmail Connected Successfully ✅")
except Exception as e:
    st.error(f"Gmail Connection Failed: {e}")
    st.stop()

# Fetch emails
try:
    emails = get_new_emails(service)
except Exception as e:
    st.error(f"Unable to fetch emails: {e}")
    st.stop()

if emails:

    st.subheader("📩 Your New Emails")
    st.write(f"Total Emails: {len(emails)}")

    for index, email in enumerate(emails):

        sender = email.get("sender", "")
        subject = email.get("subject", "")
        body = email.get("body", "")

        # Separate keys for buttons and AI results
        summary_key = f"summary_result_{index}"
        reply_key = f"reply_result_{index}"

        with st.container(border=True):

            st.subheader(f"📩 Email {index + 1}")

            st.write("**From:**", sender)
            st.write("**Subject:**", subject)

            with st.expander("Read Full Email"):
                st.write(body if body else "No email content available.")

            st.divider()

            # Email Summary
            if st.button(
                "📌 Summarize Email",
                key=f"summary_button_{index}"
            ):

                if not body.strip():
                    st.warning("Email content is empty.")
                else:
                    with st.spinner("AI is summarizing your email..."):

                        try:
                            prompt = f"""
You are a professional email assistant.

Summarize this email in simple bullet points.

Include:
1. Main purpose
2. Important information
3. Required action

Email:
{body}

Return a clear text summary.
"""

                            response = llm.invoke(prompt)
                            result = str(response.content).strip()

                            if result and result.lower() != "false":
                                st.session_state[summary_key] = result
                            else:
                                st.error("AI returned an empty or invalid summary.")

                        except Exception as e:
                            st.error(f"Summary Error: {e}")

            if summary_key in st.session_state:
                st.subheader("📌 AI Email Summary")
                st.write(st.session_state[summary_key])

            st.divider()

            # Generate AI Reply
            if st.button(
                "🤖 Generate AI Reply",
                key=f"reply_button_{index}"
            ):

                if not body.strip():
                    st.warning("Email content is empty.")
                else:
                    with st.spinner("AI is generating your reply..."):

                        try:
                            prompt = f"""
You are a professional email assistant.

Write a polite and professional reply to this email.

Sender: {sender}
Subject: {subject}

Email:
{body}

Return only the email reply.
"""

                            response = llm.invoke(prompt)
                            result = str(response.content).strip()

                            if result and result.lower() != "false":
                                st.session_state[reply_key] = result
                            else:
                                st.error("AI returned an empty or invalid reply.")

                        except Exception as e:
                            st.error(f"Reply Generation Error: {e}")

            # Display generated reply
            if reply_key in st.session_state:

                st.subheader("🤖 AI Generated Reply")

                edited_reply = st.text_area(
                    "Review and edit your reply:",
                    value=st.session_state[reply_key],
                    height=200,
                    key=f"edited_reply_{index}"
                )

                if st.button(
                    "📤 Send Reply",
                    key=f"send_button_{index}"
                ):

                    if not sender or "@" not in sender:
                        st.error("Invalid sender email address.")

                    elif not edited_reply.strip():
                        st.warning("Reply cannot be empty.")

                    else:
                        try:
                            with st.spinner("Sending email..."):

                                send_email(
                                    service,
                                    sender,
                                    "Re: " + subject,
                                    edited_reply
                                )

                            st.success("Email sent successfully! ✅")

                        except Exception as e:
                            st.error(f"Email Sending Failed: {e}")

else:
    st.info("No new unread emails found.")

st.divider()
st.caption("AI Email Assistant | Python | Streamlit | Ollama")
