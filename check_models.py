import google.generativeai as genai

# Use your same API key here
genai.configure(api_key="AIzaSyB38XTeXFA3LiJwLItbhi2a-oumgKwWpcU")

print("Checking available models...")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"Model Name: {m.name}")