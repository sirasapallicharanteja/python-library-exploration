from pyfiglet import Figlet
from PIL import Image, ImageDraw

text = input("Enter your text: ")

figlet = Figlet(font="slant")
art = figlet.renderText(text)

lines = art.splitlines()

width = max(len(line) for line in lines) * 15 + 40
height = len(lines) * 25 + 40

image = Image.new("RGB", (width, height), "black")
draw = ImageDraw.Draw(image)

draw.multiline_text((20, 20), art, fill="white", spacing=4)

image.save("v0.3/combined_output.png")

print("Combined ASCII art image created successfully!")
