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

img = Image.open('assets/tela_completa.png')
width, height = img.size

prompt = """
Examine this screenshot of a software window (Tecnobyte SAC).
In the top toolbar, there are several buttons.
I need the bounding boxes for two specific buttons:
1. The "+" button (Novo). This button has a PLUS symbol (+) on it. DO NOT confuse it with the '|<' (First record) or '<<' (rewind) buttons!
2. The "✓" button (Salvar). This button has a CHECKMARK symbol (✓) on it. DO NOT confuse it with the '>|' (Last record) or '>>' (fast forward) buttons!

The buttons with the plus sign and checkmark are usually further to the right in the toolbar, after the navigation arrows.

Please return the bounding boxes in the standard format `[ymin, xmin, ymax, xmax]` where coordinates are scaled to 1000.
Also, help calculate the pixel coordinates assuming the image size is {}x{}.
Format your response clearly.
""".format(width, height)

response = model.generate_content([prompt, img])
print(f"Image Size: {width}x{height}")
print(response.text)
