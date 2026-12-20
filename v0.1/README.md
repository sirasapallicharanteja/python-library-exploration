# v0.1 - Pyfiglet Experiment

## 1. Purpose
Pyfiglet converts normal text into decorative ASCII art.

## 2. Installation
Command: python3 -m pip install pyfiglet

## 3. Program
The program accepts text from the user and converts it into ASCII art using the slant font.

## 4. Run the program
Command: python3 v0.1/pyfiglet_project.py

## 5. Experiment
- Initial experiment: Used the default font.
- Modification: Changed the font to slant.
- Prediction: The text would appear in a slanted style.
- Actual result: The text appeared in slanted ASCII art.
- Prediction accuracy: Correct.

## 6. Intentional error
- Action: Used the invalid font name wrongfont.
- Error: pyfiglet.FontNotFound: wrongfont
- Explanation: The requested font could not be found.
- Resolution: Restored the valid slant font.

## 7. Limitation
The program currently generates ASCII art in the terminal. It does not create an image file.
