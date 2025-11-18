import pandas as pd
import pytesseract
from PIL import Image
import os

# Optional: Uncomment and update the path to Tesseract if needed
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Set base directory where the Excel file and image folder exist
base_dir = r"C:/Users/Kshiti/Downloads/IMAGES"

# Load the Excel file
excel_path = os.path.join(base_dir, "Jodakshare.xlsx")
df = pd.read_excel(excel_path)

# Print available columns (for debugging)
print("📋 Available columns in Excel:", df.columns)
print(df.head())  # Preview first few rows

# ✅ Set correct column name for image paths
image_col = 'ImagePath'

# Store OCR results here
ocr_results = []

# OCR loop
for relative_path in df[image_col]:
    if pd.isna(relative_path):
        ocr_results.append("[Missing Image Path]")
        continue

    # Ensure path is string and use forward slashes
    relative_path = str(relative_path).replace("\\", "/")
    full_path = os.path.join(base_dir, relative_path)

    print(f"🔍 Processing: {relative_path}")

    try:
        # Perform OCR using Marathi language
        text = pytesseract.image_to_string(Image.open(full_path), lang='mar')
        ocr_results.append(text.strip())
    except Exception as e:
        print(f"⚠️ Error with image {relative_path}: {e}")
        ocr_results.append(f"[Error: {e}]")

# Add OCR results to a new column
df['OCR_Marathi'] = ocr_results

# Save to a new Excel file
output_path = os.path.join(base_dir, "Jodakshare_with_OCR.xlsx")
df.to_excel(output_path, index=False)

print(f"\n✅ OCR completed. File saved as: {output_path}")
