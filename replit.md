# Meme Generator

## Overview

This is a simple command-line meme generator written in Python that allows users to create memes by adding custom text to predefined cat images. The application prompts users to input top and bottom text, select from available cat images (restaurant cat or glasses cat), and generates a meme with the text overlaid on the chosen image using PIL (Python Imaging Library).

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Application Structure
- **Single-file application**: The entire application is contained in `main.py`, following a simple procedural programming approach
- **Command-line interface**: Uses Python's built-in `input()` function for user interaction
- **Image processing**: Leverages PIL (Pillow) library for image manipulation and text rendering

### Text Rendering System
- **Font fallback mechanism**: Implements a hierarchical font loading system that attempts to use Arial first, falls back to DejaVu Sans Bold on Linux systems, and finally uses the default system font if neither is available
- **Text positioning**: Calculates text dimensions using bounding boxes to center text horizontally and position it at the top of images
- **Text styling**: Applies white text with black stroke outline for visibility against various background colors

### Image Management
- **Static image selection**: Uses a numbered menu system to let users choose between predefined cat images
- **File validation**: Includes error handling for missing image files with user-friendly error messages
- **Image format support**: Supports PNG format images through PIL

### Error Handling
- **Graceful degradation**: Application continues to function even when preferred fonts are unavailable
- **File existence checks**: Validates image file availability before attempting to process
- **Input validation**: Checks for valid image selection numbers and exits gracefully on invalid input

## External Dependencies

### Python Libraries
- **PIL (Pillow)**: Primary dependency for image processing, text rendering, and font management
- **Built-in modules**: Uses standard Python libraries for file I/O and user input

### System Resources
- **Font files**: Relies on system fonts (arial.ttf, DejaVu Sans Bold) with fallback to default fonts
- **Image assets**: Requires local PNG image files ("Кот в ресторане.png", "Кот в очках.png")

### Runtime Environment
- **Python 3.x**: Application designed for Python 3 environment
- **Cross-platform compatibility**: Includes font fallback logic for different operating systems (Windows/Linux)