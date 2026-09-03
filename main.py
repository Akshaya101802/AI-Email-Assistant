import streamlit as st
from langchain_ollama import ChatOllama
from email_tool import get_gmail_service, get_new_emails, send_email

# AI Model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

st.title("📧 AI Email Assistant")

# Gmail connection
service = get_gmail_service()

st.success("Gmail Connected ✅")

# Get new emails
emails = get_new_emails(service)

if emails:
    for email in emails:

        sender = email.get("sender", "")
        subject = email.get("subject", "")
        body = email.get("body", "")

        st.subheader("📩 New Email")
        st.write("From:", sender)
        st.write("Subject:", subject)
        st.write("Message:", body)

        # AI Reply
        prompt = f"""
        You are an AI email assistant.

        Read this email and write a professional and polite reply.

        From: {sender}
        Subject: {subject}
        Email:
        {body}

        Reply only with the email response.
        """

        response = llm.invoke(prompt)
        reply = response.content

        st.subheader("🤖 AI Reply")
        st.write(reply)

        # Send Gmail
        if st.button("Send Reply", key=subject):
            send_email(
                service,
                sender,
                "Re: " + subject,
                reply
            )

            st.success("Reply sent successfully ✅")

else:
    st.info("No new emails found.")