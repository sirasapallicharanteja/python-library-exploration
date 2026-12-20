# v0.2 - Pillow Experiment

## Purpose
Pillow is a Python library used to create, edit and save images.

Documentation: https://pillow.readthedocs.io/

## Installation
python3 -m pip install Pillow

## Experiment
Created a 600 x 300 RGB image with blue text using Pillow.

## Run
python3 v0.2/pillow_project.py

## Output
Generated pillow_output.png successfully.

## One-change experiment
Changed the background colour from white to black.
Prediction: The background would become black.
Result: The prediction was correct.

## AI assistance
Prompt: Create a simple Python program using Pillow to generate an image with text.
AI suggested Image.new(), ImageDraw.Draw(), text() and save().
The program ran successfully initially.

## Intentional error
Used an invalid colour name: wrongcolour.
Error: ValueError: unknown color specifier.
Resolution: Restored the valid colour black.

## Learning
Learned to create images, draw text and save image files using Pillow.
