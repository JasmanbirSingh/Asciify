from PIL import Image
import subprocess
import os
from dotenv import load_dotenv

load_dotenv()
user = os.environ.get("USERNAME")

MAIN_CHARACTER = "##"
SPACE_CHARACTER = "  "

subprocess.run(["aseprite", f"/home/{user}/Tools/Asciify/image.png"])

img = Image.open(f"/home/{user}/Tools/Asciify/image.png")

pixels = img.load()

minI = img.size[0]
maxI = 0
maxJ = img.size[1]
maxj = 0

if (input("Enter 1 or 2: ") == "1"):
    MAIN_CHARACTER = "#"

for i in range(img.size[0]):
    for j in range(img.size[1]):
        if pixels[j, i][3] == 255:
            minI = min(minI, i)
            maxI = max(maxI, i + 1)
            maxJ = min(maxJ, j)
            maxj = max(maxj, j + 1)

art = ""

for i in range(minI, maxI):
    for j in range(maxJ, maxj):
        color = pixels[j, i]
        if color[3] == 255:
            art += MAIN_CHARACTER
        else:
            art += SPACE_CHARACTER
    art += "\n"
    
art = art.strip("\n")

print(art)

if (input("enter 1 to copy: ") == "1"):
    subprocess.run(["wl-copy", "-n", art])
