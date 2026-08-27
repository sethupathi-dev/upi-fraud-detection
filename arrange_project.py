import os
import shutil

# Project folders
folders = [
    "templates",
    "static",
    "static/images",
    "screenshots"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Move HTML files
if os.path.exists("index.html"):
    shutil.move("index.html", "templates/index.html")

# Move CSS files
if os.path.exists("style.css"):
    shutil.move("style.css", "static/style.css")

# Move image files
image_extensions = (".png", ".jpg", ".jpeg")

for file in os.listdir():
    if file.endswith(image_extensions):

        # screenshots
        if "home" in file.lower() or "fraud" in file.lower() or "safe" in file.lower():
            shutil.move(file, f"screenshots/{file}")

        # other images
        else:
            shutil.move(file, f"static/images/{file}")

print("Project arranged successfully!")