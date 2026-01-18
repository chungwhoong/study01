# Agent Guidelines for handwriting_recognition Project

## Project Overview

This is a Python desktop application for handwriting recognition using Tesseract OCR. The app provides a Tkinter GUI where users can draw letters/numbers and get OCR recognition.

## Running the Application

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run the application:**
```bash
python handwriting_recognition.py
```

**Or use the Windows batch script:**
```bash
run_handwriting_recognition.bat
```

**External dependency:**
- Tesseract OCR must be installed separately
- Windows default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`
- Download: https://github.com/tesseract-ocr/tesseract

## Code Style Guidelines

### Import Order
- Standard library imports first
- Third-party imports second
- Grouped logically by functionality
```python
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import pytesseract
from pytesseract import Output
import os
import platform
```

### Naming Conventions
- **Classes:** PascalCase (`HandwritingRecognitionApp`)
- **Methods/functions:** snake_case (`recognize_handwriting`)
- **Variables:** snake_case (`brush_size`, `drawing`)
- **Constants:** UPPER_SNAKE_CASE (if any)

### Class Structure
- Use class-based organization for GUI applications
- Initialize UI components in `__init__`
- Separate event handlers from business logic
- Keep methods focused and single-purpose

### Error Handling
- Use try-except blocks for external library calls
- Provide user-friendly error messages via `messagebox`
- Log technical details while showing simplified messages to users
```python
try:
    # OCR operation
    pass
except Exception as e:
    messagebox.showerror("Error", f"Recognition failed: {str(e)}\n\nMake sure Tesseract OCR is installed.")
```

### Comments
- Use minimal but clear inline comments
- Comment sections that explain complex logic (OCR preprocessing thresholds, etc.)
- Don't document obvious code

### GUI Development
- Use Tkinter for desktop applications
- Configure window properties early (title, geometry, resizable)
- Use frames to organize UI elements
- Bind events using `widget.bind('<event>', handler)`
- Canvas coordinates are (x, y) from top-left

### Image Processing (PIL/Pillow)
- PIL Images: `Image.new('RGB', (width, height), 'white')`
- Drawing: `ImageDraw.Draw(image)`
- Common operations: `crop()`, `resize()`, `convert()`, `filter()`, `point()`
- Filters: `ImageFilter.MaxFilter()`, `ImageFilter.MedianFilter()`, `ImageFilter.SMOOTH()`

## Development Notes

- No test suite currently exists
- No linting configuration
- No type hints in use
- Windows-focused (Tesseract path check)
- Single-file application (~170 lines)

## Key Dependencies
- `Pillow>=10.0.0` - Image processing
- `pytesseract>=0.3.10` - Tesseract OCR Python wrapper

## Platform-Specific Behavior
- The app checks for Windows Tesseract installation path
- Batch script is Windows-specific
- Cross-platform compatibility is not a current priority
