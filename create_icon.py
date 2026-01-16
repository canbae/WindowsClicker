from PIL import Image

# Load the PNG icon
img = Image.open(r'C:\Users\osman\.gemini\antigravity\brain\0c9d8e0f-161f-4dad-bb87-10a551320de0\app_icon_1768532604677.png')

# Resize to common icon sizes
icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
img_resized = []

for size in icon_sizes:
    img_copy = img.copy()
    img_copy = img_copy.resize(size, Image.Resampling.LANCZOS)
    img_resized.append(img_copy)

# Save as ICO
img_resized[0].save(r'c:\Users\osman\Desktop\click\icon.ico', format='ICO', sizes=icon_sizes)
print("Icon created successfully!")
