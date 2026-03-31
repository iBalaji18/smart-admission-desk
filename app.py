import streamlit as st
from rag_pipeline import initialize_rag_pipeline
from sheets_handler import save_student_info
import re

# ---- Page config ----
st.set_page_config(
    page_title="Smart Admission Desk",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Smart Admission Desk")
st.caption("Your AI-powered admission assistant for Greenfield College")

# ---- Sidebar ----
with st.sidebar:
    
    st.markdown("### 🏫 Greenfield College")
    st.markdown("*Arts, Science, Technology & Management*")
    st.divider()

    st.markdown("**📍 Location**")
    st.markdown("Sholinganallur, Chennai – 600119")

    st.markdown("**📞 Contact**")
    st.markdown("+91-44-2345-6789")
    st.markdown("+91-98765-43210")

    st.markdown("**📧 Email**")
    st.markdown("admissions@greenfieldcollege.edu.in")

    st.markdown("**🌐 Website**")
    st.markdown("[greenfieldcollege.edu.in](http://www.greenfieldcollege.edu.in)")

    st.divider()

    st.markdown("**🎓 Programs Offered**")
    st.markdown("""
    - B.Tech (10 specializations)
    - M.Tech (5 specializations)
    - B.Sc / BCA
    - M.Sc / MCA
    - B.Com / M.Com / MBA
    """)

    st.divider()

    st.markdown("**🕐 Office Hours**")
    st.markdown("Monday – Saturday")
    st.markdown("9:00 AM – 5:00 PM")

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Hi! 👋 I'm your Smart Admission Desk assistant for Greenfield College. Ask me anything about courses, eligibility, fees, or admissions!"}
        ]
        st.session_state.collecting_info = False
        st.session_state.info_step = 0
        st.session_state.student_info = {
            "name": None, "email": None,
            "phone": None, "course": None
        }
        st.rerun()


# ---- Session State ----
if "chain" not in st.session_state:
    with st.spinner("Setting up the assistant... please wait!"):
        st.session_state.chain = initialize_rag_pipeline()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! 👋 I'm your Smart Admission Desk assistant for Greenfield College. Ask me anything about courses, eligibility, fees, or admissions!"}
    ]

if "collecting_info" not in st.session_state:
    st.session_state.collecting_info = False

if "student_info" not in st.session_state:
    st.session_state.student_info = {
        "name": None,
        "email": None,
        "phone": None,
        "course": None
    }

if "info_step" not in st.session_state:
    st.session_state.info_step = 0


# ---- Helper function ----
def is_interested(text):
    keywords = ["apply", "enroll", "enrolment", "admission", "interested",
                "register", "join", "want to study", "how to get admission"]
    return any(keyword in text.lower() for keyword in keywords)
# ---- Validation helpers ----
def is_valid_email(text):
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, text)

def is_valid_phone(text):
    pattern = r"^[6-9]\d{9}$"
    return re.match(pattern, text.strip())


# ---- Display chat history ----
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---- Handle user input ----
if prompt := st.chat_input("Ask me about admissions, courses, eligibility..."):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # ---- Info collection flow ----
    if st.session_state.collecting_info:
        step = st.session_state.info_step

        if step == 0:
            st.session_state.student_info["name"] = prompt
            answer = "Thank you! What is your email address?"
            st.session_state.info_step = 1

        elif step == 1:
            if not is_valid_email(prompt):
                answer = "Hmm, that doesn't look like a valid email address. Could you please enter it again? (e.g. name@example.com)"
            else:
                st.session_state.student_info["email"] = prompt
                answer = "Got it! What is your phone number? (10-digit Indian mobile number)"
                st.session_state.info_step = 2

        elif step == 2:
            if not is_valid_phone(prompt):
                answer = "That doesn't look like a valid 10-digit Indian mobile number. Please try again. (e.g. 9876543210)"
            else:
                st.session_state.student_info["phone"] = prompt
                answer = "Almost done! Which course are you interested in?"
                st.session_state.info_step = 3

        elif step == 3:
            st.session_state.student_info["course"] = prompt

            save_student_info(
                st.session_state.student_info["name"],
                st.session_state.student_info["email"],
                st.session_state.student_info["phone"],
                st.session_state.student_info["course"]
            )

            answer = (
                f"Thank you! We've received your details. "
                f"Our admissions team will contact you at "
                f"{st.session_state.student_info['email']} shortly. "
                f"Is there anything else you'd like to know?"
            )

            st.session_state.collecting_info = False
            st.session_state.info_step = 0
            st.session_state.student_info = {
                "name": None, "email": None,
                "phone": None, "course": None
            }

        with st.chat_message("assistant"):
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})

    # ---- Normal RAG flow ----
    else:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.chain.invoke({"question": prompt})
                answer = response["answer"]
                st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})

        if is_interested(prompt):
            trigger = "That's great! I'd love to help you with the admission process. May I get your name first?"
            with st.chat_message("assistant"):
                st.markdown(trigger)
            st.session_state.messages.append({"role": "assistant", "content": trigger})
            st.session_state.collecting_info = True