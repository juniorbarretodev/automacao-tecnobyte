import os
from PIL import Image
import google.generativeai as genai

api_key = None
with open(".env") as f:
    for line in f:
        if line.startswith("GEMINI_API_KEY="):
            api_key = line.strip().split("=", 1)[1]

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

img = Image.open('assets/tela_completa.png')
# Original estimated coordinates were x ~ 500-600, y ~ 199.
# We crop a 300x100 box around this area.
crop_left = 400
crop_top = 150
crop_right = 700
crop_bottom = 250

cropped = img.crop((crop_left, crop_top, crop_right, crop_bottom))
cropped.save("assets/tmp_toolbar_crop.png")

prompt = """
This is a small crop of a software toolbar.
Find the exact bounding boxes of two specific icons:
1. The PLUS SIGN (+) icon.
2. The CHECKMARK (✓) icon.

Return their bounding boxes in `[ymin, xmin, ymax, xmax]` scaled to 1000.
Do NOT mistake navigation arrows for these icons.
"""

response = model.generate_content([prompt, cropped])
with open("tmp_out.txt", "w", encoding="utf-8") as f:
    f.write(response.text)
print("Done")

