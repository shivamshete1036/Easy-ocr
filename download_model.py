import easyocr
import os

# Define your custom folder path
model_path = './models/easyocr_weights'
os.makedirs(model_path, exist_ok=True)

print("Downloading model weights to your local folder...")
# Initializing with download_enabled=True saves files to model_storage_directory
reader = easyocr.Reader(['en'], 
                        model_storage_directory=model_path, 
                        download_enabled=True)

print(f"Success! Check your '{model_path}' folder. You should see .pth files there.")