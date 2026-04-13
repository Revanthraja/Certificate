import os
import pytesseract
from PIL import Image
import re
import json

CERT_FOLDER = "Pathalogy Certificates"
OUTPUT_FILE = "data.json"

def extract_name(image_path):
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)

        # Try to extract name after "certify that"
        match = re.search(r"certify that\s*(.+)", text, re.IGNORECASE)
        if match:
            name = match.group(1).split("\n")[0]
            return name.strip()

        # fallback: find best candidate line
        lines = text.split("\n")
        for line in lines:
            line = line.strip()
            if len(line) > 5 and ("dr" in line.lower() or line.isupper()):
                return line

        return None
    except Exception as e:
        print(f"Error: {image_path} -> {e}")
        return None

def main():
    name_map = {}

    files = [f for f in os.listdir(CERT_FOLDER) if f.endswith(".jpg")]

    for file in files:
        path = os.path.join(CERT_FOLDER, file)
        name = extract_name(path)

        if name:
            clean_name = name.lower().strip()
            name_map[clean_name] = file
            print(f"✅ {clean_name} -> {file}")
        else:
            print(f"❌ Name not found in {file}")

    with open(OUTPUT_FILE, "w") as f:
        json.dump(name_map, f, indent=2)

    print("\n🎉 data.json generated successfully!")

if __name__ == "__main__":
    main()