# utils.py
def build_prompts(user_text: str, satirical: bool = True, snark_level: str = "sharp"):
    """
    Return system_prompt, user_prompt for Gemini.
    snark_level: "sharp" or "light" or "normal"
    """
    system = (
        "You are an assistant. Follow style instructions in the user prompt. "
        "You must not produce hate speech, harassing content, instructions for illegal activity, "
        "or reveal private/confidential information. If asked for disallowed content, refuse politely "
        "and offer a comedic alternative."
    )

    if not satirical:
        user = f"User: {user_text}\n\nRespond politely and helpfully in a clear, normal tone."
    else:
        if snark_level == "sharp":
            tone = "Write a snarky, witty, slightly biting satirical reply. Keep it humorous and clever but civil."
        else:
            tone = "Write a light, playful, slightly sarcastic reply that is friendly."
        user = f"User: {user_text}\n\n{tone}\nMake the reply concise (2-5 sentences)."
    return system, user
