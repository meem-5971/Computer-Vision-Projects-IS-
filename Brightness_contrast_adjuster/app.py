import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageEnhance

class ImageEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Brightness & Contrast Adjuster")

        self.image = None
        self.original_image = None
        self.display_image = None

        # Buttons
        tk.Button(root, text="Open Image", command=self.open_image).pack(pady=5)
        tk.Button(root, text="Save Image", command=self.save_image).pack(pady=5)

        # Sliders
        self.brightness_slider = tk.Scale(
            root, from_=0.1, to=2.0, resolution=0.1,
            orient=tk.HORIZONTAL, label="Brightness",
            command=self.update_image
        )
        self.brightness_slider.set(1.0)
        self.brightness_slider.pack(fill="x", padx=10)

        self.contrast_slider = tk.Scale(
            root, from_=0.1, to=2.0, resolution=0.1,
            orient=tk.HORIZONTAL, label="Contrast",
            command=self.update_image
        )
        self.contrast_slider.set(1.0)
        self.contrast_slider.pack(fill="x", padx=10)

        # Image Display
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=10)

    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
        )
        if file_path:
            self.original_image = Image.open(file_path)
            self.image = self.original_image.copy()
            self.show_image(self.image)

    def update_image(self, event=None):
        if self.original_image:
            brightness = self.brightness_slider.get()
            contrast = self.contrast_slider.get()

            img = ImageEnhance.Brightness(self.original_image).enhance(brightness)
            img = ImageEnhance.Contrast(img).enhance(contrast)

            self.image = img
            self.show_image(img)

    def show_image(self, img):
        img_resized = img.resize((400, 400))
        self.display_image = ImageTk.PhotoImage(img_resized)
        self.image_label.config(image=self.display_image)

    def save_image(self):
        if self.image:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
            )
            if file_path:
                self.image.save(file_path)

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEditorApp(root)
    root.mainloop()
