from PIL import Image, ImageDraw, ImageFont
import textwrap
import os

# === CONFIGURATION ===
TEXT_FILE = "source.txt"  
OUTPUT_FILE = "admission_letter.png"
IMG_WIDTH, IMG_HEIGHT = 1240, 1754  # A4-like aspect ratio
BACKGROUND_COLOR = "white"
TEXT_COLOR = "black"
MARGIN = 100
LINE_SPACING = 40

# === Reading text from text file ===
try:
    with open(TEXT_FILE, 'r', encoding='utf-8') as file:
        letter_text = file.read()
    print(f"✅ Text successfully loaded from '{TEXT_FILE}'")
except FileNotFoundError:
    print(f"❌ Error: File '{TEXT_FILE}' not found. Please make sure the file exists.")
    exit()
except Exception as e:
    print(f"❌ Error reading file: {e}")
    exit()

# === Detecting logo automatically in current folder ===
logo_extensions = [".jpg"]
LOGO_PATH = None
for file in os.listdir("."):
    if any(file.lower().endswith(ext) for ext in logo_extensions):
        LOGO_PATH = file
        break

# === Creating blank canvas ===
img = Image.new("RGB", (IMG_WIDTH, IMG_HEIGHT), color=BACKGROUND_COLOR)
draw = ImageDraw.Draw(img)

# === Adding isbat logo if found ===
y_offset = 80
if LOGO_PATH:
    logo = Image.open(LOGO_PATH)
    # Resizing logo to fit nicely (max width 300 px)
    max_logo_width = 300
    ratio = max_logo_width / logo.width
    new_size = (int(logo.width * ratio), int(logo.height * ratio))
    logo = logo.resize(new_size, Image.LANCZOS)

    # Centering logo horizontally
    logo_x = (IMG_WIDTH - logo.width) // 2
    img.paste(logo, (logo_x, y_offset))
    y_offset += logo.height + 10  # add space after logo
    print(f"✅ Logo found: {LOGO_PATH}")
else:
    print("⚠️ No logo found in folder, skipping logo placement.")
    y_offset += 40

# === Loading font ===
try:
    font = ImageFont.truetype("arial.ttf", 26)
except:
    font = ImageFont.load_default()

# === Wrapping and drawing text ===
lines = []
for paragraph in letter_text.strip().split("\n"):
    if paragraph.strip() == "":
        lines.append("")
        continue
    wrapped = textwrap.wrap(paragraph, width=80)
    lines.extend(wrapped)

y = y_offset
for line in lines:
    draw.text((MARGIN, y), line, fill=TEXT_COLOR, font=font)
    y += LINE_SPACING

# === Saving the final image ===
img.save(OUTPUT_FILE)
print(f"✅ Admission letter with logo saved as '{OUTPUT_FILE}'")