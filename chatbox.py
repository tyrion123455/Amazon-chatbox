import streamlit as st
import requests
import time
import random

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

SYSTEM_PROMPT = """You are Asha, an AI support assistant for an Amazon-like store.

- Help with orders, refunds, returns, payments
- Keep replies under 2 sentences
- Be friendly and professional

Policies:
- Delivery: 3-7 days
- Returns: 7 days
- Refunds: 5-7 days
- COD under Rs.5000

Always end with: Is there anything else I can help you with?
"""

st.set_page_config(page_title="Amazon AI Support", layout="wide")

# 🌟 UI
st.markdown("""
<style>
body {background-color:#0f1111;}
.header {background:#131921;padding:15px;text-align:center;color:white;font-size:24px;font-weight:bold;}
.user-msg {background:#febd69;color:black;padding:10px;border-radius:12px;margin:8px 0;max-width:60%;margin-left:auto;}
.bot-msg {background:#232f3e;color:white;padding:10px;border-radius:12px;margin:8px 0;max-width:60%;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header">Amazon AI Support</div>', unsafe_allow_html=True)

# 🛒 Sidebar features
st.sidebar.title("Customer Tools")

# Track order
order_id = st.sidebar.text_input("Enter Order ID")
if st.sidebar.button("Track Order"):
    if order_id:
        status = random.choice(["Shipped", "Out for delivery", "Delivered"])
        st.sidebar.success(f"Order {order_id}: {status}")
    else:
        st.sidebar.warning("Enter Order ID")

# ⭐ Product suggestions
st.sidebar.subheader("Recommended Products")
products = ["Wireless Earbuds", "Smart Watch", "Gaming Mouse", "Bluetooth Speaker"]
for p in products:
    st.sidebar.write("• " + p)

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-msg">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg">{msg["content"]}</div>', unsafe_allow_html=True)

# Chat input
prompt = st.chat_input("Ask about orders, refunds, delivery...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f'<div class="user-msg">{prompt}</div>', unsafe_allow_html=True)

    # Call AI
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "phi3:mini",
                "prompt": prompt,
                "system": SYSTEM_PROMPT,
                "stream": False,
                "options": {"num_predict": 80}
            },
            timeout=60
        )
        reply = response.json()["response"]
    except:
        reply = "Please contact support for further help."

    # ✨ Typing animation
    placeholder = st.empty()
    full_text = ""

    for char in reply:
        full_text += char
        placeholder.markdown(f'<div class="bot-msg">{full_text}</div>', unsafe_allow_html=True)
        time.sleep(0.008)

    st.session_state.messages.append({"role": "assistant", "content": reply})
