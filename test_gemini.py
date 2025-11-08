import google.generativeai as genai

# Set your API key (use the real one, not masked)
genai.configure(api_key="AIzaSyDFBaKzkUEPvBpT5_0sm9Bnep2Rxp9Pk1o")

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")

# Generate response
response = model.generate_content("Tell me a sarcastic one-liner about debugging.")
print(response.text)


