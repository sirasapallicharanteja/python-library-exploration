from pyfiglet import Figlet

figlet = Figlet(font="slant")

text = input("Enter your name: ")

result = figlet.renderText(text)

print("\nYour decorative text:\n")
print(result)
