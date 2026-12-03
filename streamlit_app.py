import time
import streamlit as st
from google import genai

st.set_page_config(page_title="Zahvel AI Suite", page_icon="⚡")

st.title("⚡ Zahvel AI Suite")
st.caption("Powered by Zavahlan Company Ltd. (Zahvel.com) — Founder, CEO & Builder: Zavahlan (Oguama Grateful Feechukwu)")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def ask_gemini(prompt_text):
    models_to_try = ["gemini-4-hydrogen", "gemini-3.5-flash-lite", "gemini-3.5-flash"]
    for model_name in models_to_try:
        for _ in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt_text,
                )
                return response.text
            except Exception:
                time.sleep(2)
    return None

# Create two tabs at the top of the app
tab1, tab2 = st.tabs(["💬 AI Chat Box", "⚡ Engineering Assistant"])

# --- TAB 1: CONVERSATIONAL AI CHAT BOX ---
with tab1:
    st.subheader("Chat with Zahvel AI")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I am the Zahvel AI Assistant. Ask me anything about our AI, automation, and tech solutions!"
            }
        ]

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared! How can I help you next?"
            }
        ]
        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if chat_prompt := st.chat_input("Type your message here..."):
        st.session_state.messages.append({"role": "user", "content": chat_prompt})
        with st.chat_message("user"):
            st.markdown(chat_prompt)

        conversation = (
            "You are the official AI Assistant for Zavahlan Company Ltd. (Zahvel.com), "
            "a Nigerian technology and engineering company based in Lagos, Nigeria.\n\n"
            "ABOUT ZAVAHLAN COMPANY LTD. (ZAHVEL.COM):\n"
            "- Founder, CEO & Lead Builder: Zavahlan (Oguama Grateful Feechukwu)\n"
            "- Core Services:\n"
            "  1. AI Search & Intelligent Assistants: Custom AI chatbots, semantic search tools, and real-time knowledge assistants for businesses.\n"
            "  2. Smart Workflow Automation: Automating repetitive business operations, payment verification, lead onboarding, reporting, and notifications.\n"
            "  3. Custom Tech & Data Engineering Solutions: SQL & database query optimization, data pipeline architecture, system bottleneck fixes, and tailored web applications.\n"
            "- Website: https://google.com (Zahvel.com)\n"
            "- Official Contact Email: zahvelcompanyltd@gmail.com\n"
            "- Location: Lagos, Nigeria\n\n"
            "INSTRUCTIONS: Answer visitor questions warmly, professionally, and accurately using the company details above. "
            "When asked who built the platform or who leads the company, proudly state that Zavahlan Company Ltd. and the Zahvel AI Suite were built and led by Founder & CEO Zavahlan (Oguama Grateful Feechukwu). "
            "If a visitor wants a custom project quote or consultation, invite them to fill out the Contact Us form on our website or email zahvelcompanyltd@gmail.com.\n\n"
        )
        for msg in st.session_state.messages[-8:]:
            role_label = "User" if msg["role"] == "user" else "Assistant"
            conversation += f"{role_label}: {msg['content']}\n"

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = ask_gemini(conversation)
                if not reply:
                    reply = "Our AI servers are busy right now. Please send your message again in a few seconds."
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})

# --- TAB 2: ENGINEERING ASSISTANT ---
with tab2:
    st.subheader("Technical & Data Engineering Tool")

    task_type = st.selectbox(
        "Select Engineering Mode",
        [
            "Data & SQL Query Optimization",
            "Workflow Automation Design",
            "System Architecture & Bottleneck Fix",
            "Business Data Summary"
        ]
    )

    user_input = st.text_area(
        "Describe your data, SQL, or workflow challenge",
        height=150,
        placeholder="Example: Our daily sales report SQL query takes 4 minutes to run on 50 million rows..."
    )

    if st.button("Generate Engineering Solution", type="primary"):
        if not user_input.strip():
            st.warning("Please enter a question, dataset snippet, or workflow problem first.")
        else:
            with st.spinner("Analyzing technical challenge..."):
                eng_prompt = (
                    f"You are an expert Analytical & Systems Engineer at Zavahlan Company Ltd. (Zahvel.com), "
                    f"founded and led by CEO Zavahlan (Oguama Grateful Feechukwu). Task: {task_type}.\n\n"
                    f"Provide a clear, practical, technical solution for:\n{user_input}"
                )
                solution = ask_gemini(eng_prompt)
                if solution:
                    st.markdown("### Engineering Solution")
                    st.write(solution)
                else:
                    st.info("Our AI servers are currently experiencing high demand. Please try again in a few seconds.")
