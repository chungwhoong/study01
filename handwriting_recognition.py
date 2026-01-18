import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import pytesseract
from pytesseract import Output
import os
import platform

class HandwritingRecognitionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Handwriting Recognition")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Drawing settings
        self.brush_size = 6
        self.drawing = False
        self.last_x = None
        self.last_y = None

        # Configure Tesseract path
        if platform.system() == 'Windows':
            tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
            if os.path.exists(tesseract_path):
                pytesseract.pytesseract.tesseract_cmd = tesseract_path

        # Create canvas
        self.canvas = tk.Canvas(root, width=500, height=300, bg='white', cursor='crosshair')
        self.canvas.pack(pady=10)

        # Create PIL image for OCR
        self.image = Image.new('RGB', (500, 300), 'white')
        self.draw = ImageDraw.Draw(self.image)

        # Bind mouse events
        self.canvas.bind('<Button-1>', self.start_draw)
        self.canvas.bind('<B1-Motion>', self.draw_line)
        self.canvas.bind('<ButtonRelease-1>', self.stop_draw)

        # Create button frame
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        # Buttons
        clear_btn = tk.Button(button_frame, text="Clear Canvas", command=self.clear_canvas, width=12)
        clear_btn.pack(side=tk.LEFT, padx=5)

        recognize_btn = tk.Button(button_frame, text="Recognize", command=self.recognize_handwriting, width=12)
        recognize_btn.pack(side=tk.LEFT, padx=5)

        # Result label
        self.result_label = tk.Label(root, text="Draw letters or numbers above", font=('Arial', 14))
        self.result_label.pack(pady=10)

        # Instructions
        instructions = tk.Label(root, text="Draw a single character at a time for best results", fg='gray')
        instructions.pack()

    def start_draw(self, event):
        self.drawing = True
        self.last_x = event.x
        self.last_y = event.y

    def draw_line(self, event):
        if self.drawing:
            x, y = event.x, event.y
            if self.last_x and self.last_y:
                # Draw on canvas
                self.canvas.create_line(self.last_x, self.last_y, x, y, width=self.brush_size, fill='black', capstyle=tk.ROUND, smooth=tk.TRUE)
                # Draw on PIL image
                self.draw.line([self.last_x, self.last_y, x, y], fill='black', width=self.brush_size)
            self.last_x = x
            self.last_y = y

    def stop_draw(self, event):
        self.drawing = False
        self.last_x = None
        self.last_y = None

    def clear_canvas(self):
        self.canvas.delete('all')
        self.image = Image.new('RGB', (500, 300), 'white')
        self.draw = ImageDraw.Draw(self.image)
        self.result_label.config(text="Draw letters or numbers above")

    def recognize_handwriting(self):
        try:
            # Crop the image to the actual content
            bbox = self.image.getbbox()
            if bbox:
                cropped = self.image.crop(bbox)
            else:
                messagebox.showwarning("Warning", "Please draw something first!")
                return

            # Try multiple thresholds and PSM modes; pick highest confidence
            best_text = ""
            best_conf = -1
            thresholds = [140, 170, 200]
            psms = [8, 10]

            for threshold in thresholds:
                processed = self.preprocess_image(cropped, threshold=threshold)
                for psm in psms:
                    text, conf = self.run_ocr(processed, psm=psm)
                    if conf > best_conf and text:
                        best_conf = conf
                        best_text = text

            if best_text:
                self.result_label.config(text=f"Recognized: {best_text}")
            else:
                self.result_label.config(text="Unable to recognize. Try again with clearer, larger strokes.")

        except Exception as e:
            messagebox.showerror("Error", f"Recognition failed: {str(e)}\n\nMake sure Tesseract OCR is installed.")

    def run_ocr(self, image, psm):
        custom_config = f"--oem 3 --psm {psm} -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        best_conf = -1
        best_text = ""
        data = pytesseract.image_to_data(image, config=custom_config, output_type=Output.DICT)
        for i, conf in enumerate(data.get('conf', [])):
            try:
                c = float(conf)
            except ValueError:
                continue
            text = data['text'][i].strip()
            if c > best_conf and text:
                best_conf = c
                best_text = text

        if not best_text:
            raw = pytesseract.image_to_string(image, config=custom_config)
            best_text = raw.strip().replace('\n', '').replace(' ', '')

        return best_text, best_conf

    def preprocess_image(self, image, threshold=160):
        # Convert to grayscale and normalize
        image = image.convert('L')
        image = ImageOps.autocontrast(image)

        # Add padding to avoid clipping
        image = ImageOps.expand(image, border=24, fill=255)

        # Thicken strokes and reduce noise
        image = image.filter(ImageFilter.MaxFilter(3))
        image = image.filter(ImageFilter.MedianFilter(3))

        # Resize to a consistent size for OCR
        width, height = image.size
        target = max(220, max(width, height) + 40)
        image = image.resize((target, target), Image.Resampling.LANCZOS)

        # Binarize (black text on white background)
        image = image.point(lambda x: 0 if x < threshold else 255, '1')

        # Convert back to RGB for Tesseract
        image = image.convert('RGB')

        return image

def main():
    root = tk.Tk()
    app = HandwritingRecognitionApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
