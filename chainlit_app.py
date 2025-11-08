import chainlit as cl
from gemini_client import call_gemini
from sentiment import should_reply_satirical
import random
from dotenv import load_dotenv 
load_dotenv()

SATIRE_PROMPTS = [
    "Reply sarcastically and wittily:",
    "Be humorously snarky:",
]
NORMAL_PROMPTS = [
    "Reply kindly and normally:",
]


@cl.on_chat_start
async def start_chat():
    await cl.Message(
        content="🎉 Welcome! I’m your sarcastic-but-happy AI buddy 🤪 Let’s have some fun!"
    ).send()


@cl.on_message
async def main(message: cl.Message):
    user_input = message.content
    if should_reply_satirical(user_input):
        prompt = random.choice(SATIRE_PROMPTS) + " " + user_input
    else:
        prompt = random.choice(NORMAL_PROMPTS) + " " + user_input

    response = call_gemini(prompt)
    await cl.Message(content=response).send()
