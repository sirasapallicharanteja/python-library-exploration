from PIL import Image, ImageDraw

image = Image.new("RGB", (600, 300), "wrongcolour")

draw = ImageDraw.Draw(image)

draw.text((200, 130), "Hello Pillow!", fill="blue")

image.save("v0.2/pillow_output.png")

print("Image created successfully!")
