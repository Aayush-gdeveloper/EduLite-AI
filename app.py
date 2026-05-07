import streamlit as st
import subprocess
import re

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="EduLite AI",
    page_icon="📚",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    padding-top: 2rem;
}

.stButton button {
    width: 100%;
    border-radius: 12px;
    height: 3em;
    font-size: 16px;
    font-weight: bold;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #1e1e1e;
    color: white;
    line-height: 1.8;
    font-size: 16px;
    border: 1px solid #333;
    margin-bottom: 20px;
}

.history-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #111827;
    margin-bottom: 15px;
    border: 1px solid #374151;
    color: white;
}

.hero-box {
    padding: 20px;
    border-radius: 15px;
    background: linear-gradient(135deg, #111827, #1f2937);
    color: white;
    margin-bottom: 25px;
    border: 1px solid #374151;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("📘 EduLite AI")
st.sidebar.write("Offline AI Study Assistant powered by Gemma")

mode = st.sidebar.selectbox(
    "Choose Mode",
    [
        "Ask Question",
        "Summarize Topic",
        "Generate Notes",
        "Generate Quiz",
        "AI Tutor Mode"
    ]
)

st.sidebar.info(
    "Built for the Gemma 4 Good Hackathon 🚀"
)

st.sidebar.markdown("---")

st.sidebar.write("### Features")
st.sidebar.write("✅ Offline AI")
st.sidebar.write("✅ Study Notes")
st.sidebar.write("✅ Quiz Generator")
st.sidebar.write("✅ AI Tutor")
st.sidebar.write("✅ Topic Summaries")
st.sidebar.write("✅ Chat History")
st.sidebar.write("✅ Download Notes")

# ---------------- MAIN UI ----------------

st.title("📚 EduLite AI")

st.markdown("""
<div class="hero-box">

### 🎓 Your Offline AI Study Companion

Built to help students learn smarter using AI-powered tutoring,
summaries, quizzes, and notes — even without internet access.

</div>
""", unsafe_allow_html=True)

st.subheader("Powered by Gemma AI")

st.write(
    "Learn faster with AI-generated explanations, quizzes, notes, and tutoring."
)

# ---------------- INPUT ----------------

user_input = st.text_area(
    "Enter your topic or question:",
    height=180,
    placeholder="Example: Explain Machine Learning"
)

# ---------------- SESSION HISTORY ----------------

if "history" not in st.session_state:
    st.session_state.history = []

prompt = ""

# ---------------- PROMPT HANDLING ----------------

if mode == "Ask Question":

    prompt = f"""
    Explain this in simple student-friendly language:

    {user_input}
    """

elif mode == "Summarize Topic":

    prompt = f"""
    Summarize this topic into short bullet points:

    {user_input}
    """

elif mode == "Generate Notes":

    prompt = f"""
    Generate clean and structured study notes for:

    {user_input}
    """

elif mode == "Generate Quiz":

    prompt = f"""
    Create 5 quiz questions with answers about:

    {user_input}
    """

elif mode == "AI Tutor Mode":

    prompt = f"""
    You are a professional educational AI tutor.

    Explain clearly in clean formatting.

    Do not generate strange symbols or broken formatting.

    Include:
    1. Simple explanation
    2. Real-world example
    3. Quick recap

    Topic:
    {user_input}
    """

# ---------------- GENERATE BUTTON ----------------

if st.button("🚀 Generate AI Response"):

    if user_input.strip() == "":
        st.warning("⚠ Please enter a topic or question.")

    else:

        with st.spinner("🧠 Gemma is generating response..."):

            try:

                result = subprocess.run(
                    ["ollama", "run", "gemma:2b", prompt],
                    capture_output=True,
                    text=True,
                    timeout=120
                )

                response = result.stdout

                # ---------------- CLEAN RESPONSE ----------------

                response = re.sub(r'\[\d+D \[K', '', response)
                response = re.sub(r'\[\d+D', '', response)
                response = re.sub(r'\[K', '', response)

                # ---------------- EMPTY CHECK ----------------

                if response.strip() == "":
                    st.error("❌ No response received from Gemma.")

                else:

                    # SAVE HISTORY

                    st.session_state.history.append(
                        {
                            "question": user_input,
                            "answer": response
                        }
                    )

                    st.success("✅ Response Generated")

                    st.markdown("## 📖 Result")

                    st.markdown(
                        f"""
                        <div class="result-box">
                        {response}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    # DOWNLOAD BUTTON

                    st.download_button(
                        label="📥 Download Response",
                        data=response,
                        file_name="edulite_ai_notes.txt",
                        mime="text/plain"
                    )

            except subprocess.TimeoutExpired:
                st.error("⏰ Request timed out. Try a shorter prompt.")

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------------- CHAT HISTORY ----------------

if st.session_state.history:

    st.markdown("## 🕘 Chat History")

    for item in reversed(st.session_state.history):

        st.markdown(
            f"""
            <div class="history-box">

                <h4>❓ Question</h4>
                <p>{item["question"]}</p>

                <h4>🤖 Answer</h4>
                <p>{item["answer"]}</p>

            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- CLEAR HISTORY ----------------

if st.button("🗑 Clear History"):
    st.session_state.history = []
    st.rerun()

# ---------------- FOOTER ----------------

st.markdown("---")

st.caption(
    "Built using Gemma + Ollama + Streamlit | Gemma 4 Good Hackathon"
)