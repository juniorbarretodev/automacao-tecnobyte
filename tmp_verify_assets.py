import os
import google.generativeai as genai
from PIL import Image

api_key = None
with open(".env") as f:
    for line in f:
        if line.startswith("GEMINI_API_KEY="):
            api_key = line.strip().split("=", 1)[1]

genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')

img_novo = Image.open('assets/btn_novo.png')
img_salvar = Image.open('assets/btn_salvar.png')

prompt = """
I am providing two small image crops.
1. The first image is supposed to be a "+" (Novo) button. Does it match?
2. The second image is supposed to be a "✓" (Salvar) button. Does it match?

Please answer clearly if you can confirm these are the correct buttons based on their appearance.
"""

response = model.generate_content([prompt, img_novo, img_salvar])
print("Verification Result:")
print(response.text)
