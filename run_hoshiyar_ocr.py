import easyocr
import os

# 1. Path setup
MODEL_DIR = r'C:\Users\shete\OneDrive\Desktop\A1\Prescription_Project\models\easyocr_weights'
IMAGE_PATH = r'C:\Users\shete\OneDrive\Desktop\A1\image00.jpg'

print("--- DEBUG INFO ---")
print(f"Checking Model Directory: {MODEL_DIR}")
print(f"Folder exists? {os.path.exists(MODEL_DIR)}")
print(f"File exists? {os.path.exists(os.path.join(MODEL_DIR, 'craft_mlt_25k.pth'))}")
print("------------------\n")

try:
    # 2. Initialize the Reader
    reader = easyocr.Reader(['en'], 
                            model_storage_directory=MODEL_DIR, 
                            gpu=False, 
                            download_enabled=False)

    # 3. Run OCR
    if os.path.exists(IMAGE_PATH):
        print("Model loaded. Starting OCR...")
        
        # We use detail=0 for text only
        # paragraph=True helps EasyOCR group nearby text into single strings
        result = reader.readtext(IMAGE_PATH, detail=0, paragraph=True)
        
        print("\n--- CONTINUOUS OCR OUTPUT ---")
        if result:
            # Join the list elements with a space to create a continuous string
            continuous_text = " ".join(result)
            print(continuous_text)
        else:
            print("No text found in image.")
        print("-----------------------------")
    else:
        print(f"ERROR: Image not found at {IMAGE_PATH}")

except Exception as e:
    print(f"An error occurred: {e}")