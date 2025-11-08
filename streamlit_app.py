import streamlit as st
from gemini_client import call_gemini
from sentiment import should_reply_satirical
from db import init_db, save_message, fetch_messages
from utils import build_prompts

st.set_page_config(page_title="Satire Chat", layout="wide")

conn = init_db()
st.title("Satire Chat — Gemini SDK + Streamlit")

# User input
user_input = st.text_area("You", height=120, placeholder="Write a message")
if st.button("Send") and user_input.strip():
    # Save user message
    save_message(conn, "user", user_input)

# Fetch all messages
msgs = fetch_messages(conn, limit=500)

# Process the last user message if assistant hasn’t replied
if msgs:
    last_msg = msgs[-1]
    if last_msg[1] == "user" and (len(msgs) < 2 or msgs[-2][1] != "assistant"):
        do_satire = should_reply_satirical(last_msg[2])
        system_p, user_p = build_prompts(last_msg[2], satirical=do_satire)
        combined_prompt = f"SYSTEM:\n{system_p}\n\nUSER:\n{user_p}"
        try:
            reply = call_gemini(combined_prompt)
        except Exception as e:
            reply = "Gemini error: " + str(e)
        meta = "satire" if do_satire else "normal"
        save_message(conn, "assistant", reply, meta=meta)

# Display conversation
for mid, role, content, meta, created in msgs:
    tag = f"*({meta})*" if meta else ""
    if role == "user":
        st.markdown(f"**You** — _{created}_\n\n{content}\n\n")
    else:
        st.markdown(f"**Assistant** {tag} — _{created}_\n\n{content}\n\n")
