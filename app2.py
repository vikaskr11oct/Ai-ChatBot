import streamlit as st
from openai import OpenAI

# 🔑 API CONFIG (Use secrets in real project)
client = OpenAI(
    api_key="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",  # safer than hardcoding
    base_url="https://api.groq.com/openai/v1"
)

# 🎨 UI SETTINGS (Clean & Minimal)
st.set_page_config(page_title="AI Coding Assistant", page_icon="🤖")
st.title("AI Chatbot")
st.caption("Generate • Convert • Debug • Ask")

# 🔽 TASK SELECTION
task = st.selectbox(
    "Choose Task",
    ["Generate Code", "Convert Code", "Debug Code", "General Query"]
)

# 🧠 SESSION MEMORY
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """You are an AI coding assistant.
You help users to:
- Generate code
- Convert code between programming languages
- Debug and improve code
Give clear, correct, and concise answers."""
        }
    ]

# 💬 DISPLAY CHAT HISTORY
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ⌨️ USER INPUT
user_input = st.chat_input("Enter your prompt...")

if user_input:

    # 🎯 TASK-BASED PROMPT ENGINEERING
    if task == "Generate Code":
        final_prompt = f"Generate code for the following request:\n{user_input}"

    elif task == "Convert Code":
        final_prompt = f"Convert the following code to another programming language:\n{user_input}"

    elif task == "Debug Code":
        final_prompt = f"Find errors and improve the following code:\n{user_input}"

    else:  # General Query
        final_prompt = user_input

    # 👤 SHOW USER MESSAGE
    with st.chat_message("user"):
        st.write(user_input)

    # STORE USER MESSAGE
    st.session_state.messages.append(
        {"role": "user", "content": final_prompt}
    )

    # 🤖 CALL LLM
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
    )

    reply = response.choices[0].message.content.strip()

    # 🧹 CLEAN RESPONSE (avoid weird repetition)
    if reply.count("\n") > 5:
        reply = reply.strip()

    # 🤖 SHOW ASSISTANT RESPONSE (SMART DISPLAY)
    with st.chat_message("assistant"):

        # If code present → show formatted
        if "```" in reply:
            st.write("Here is the result:")
            st.code(reply)
        else:
            st.write(reply)

    # STORE ASSISTANT RESPONSE
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )