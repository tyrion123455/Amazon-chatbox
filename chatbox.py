import streamlit as st
import requests
import time
import random

API_URL = "https://api.openai.com/v1/chat/completions"
API_KEY = st.secrets["OPENAI_API_KEY"]

SYSTEM_PROMPT = """You are Asha, an AI support assistant for an Amazon-like e-commerce store.

Rules:
- Help with orders, refunds, returns, payments, delivery, and COD questions
- Keep replies under 2 short sentences
- Be friendly and professional
- Always end with: Is there anything else I can help you with?
"""

st.set_page_config(page_title="Amazon AI Support", layout="wide")

st.markdown("""
<style>
body {background-color:#0f1111;}
.header {background:#131921;padding:15px;text-align:center;color:white;font-size:24px;font-weight:bold;}
.user-msg {background:#f0b35a;color:black;padding:10px;border-radius:12px;margin:8px 0;max-width:60%;margin-left:auto;}
.bot-msg {background:#232f3e;color:white;padding:10px;border-radius:12px;margin:8px 0;max-width:60%;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header">Amazon AI Support</div>', unsafe_allow_html=True)

st.sidebar.title("Customer Tools")

order_id = st.sidebar.text_input("Enter Order ID")
if st.sidebar.button("Track Order"):
    if order_id:
        status = random.choice(["Shipped", "Out for delivery", "Delivered"])
        st.sidebar.success(f"Order {order_id}: {status}")
    else:
        st.sidebar.warning("Enter Order ID")

st.sidebar.subheader("Recommended Products")
for p in ["Wireless Earbuds", "Smart Watch", "Gaming Mouse"]:
    st.sidebar.write("• " + p)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm Asha. Ask me anything about orders or refunds."}
    ]

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-msg">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg">{msg["content"]}</div>', unsafe_allow_html=True)

prompt = st.chat_input("Ask about orders, refunds, delivery...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f'<div class="user-msg">{prompt}</div>', unsafe_allow_html=True)

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
            },
            timeout=60,
        )

        data = response.json()

        if "choices" in data:
            reply = data["choices"][0]["message"]["content"]
        else:
            reply = str(data)

    except Exception as e:
        reply = f"Error: {str(e)}"

    placeholder = st.empty()
    full_text = ""

    for char in reply:
        full_text += char
        placeholder.markdown(
            f'<div class="bot-msg">{full_text}</div>',
            unsafe_allow_html=True
        )
        time.sleep(0.005)

    st.session_state.messages.append({"role": "assistant", "content": reply})
