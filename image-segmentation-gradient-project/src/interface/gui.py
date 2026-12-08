"""Tkinter graphical interface. Owned by Rana."""
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import numpy as np
from src.processing.preprocessing import load_image
from src.algorithms.sobel import detect_sobel
from src.algorithms.prewitt import detect_prewitt
from src.algorithms.log import detect_log
from src.processing.noise import add_gaussian_noise, add_salt_pepper_noise
from src.processing.denoising import gaussian_denoise, median_denoise
from src.processing.histogram import equalize_histogram

class ImageSegmentationApp:
    """Small desktop interface that calls the project's public functions."""
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gradient-Based Edge Detection")
        self.image: np.ndarray | None = None
        self.result: np.ndarray | None = None
        self.preview = ttk.Label(root, text="Upload an image to begin")
        self.preview.pack(padx=12, pady=12)
        controls = ttk.Frame(root)
        controls.pack(padx=12, pady=8)
        ttk.Button(controls, text="Upload Image", command=self.upload).grid(row=0, column=0, padx=4)
        self.algorithm = tk.StringVar(value="Sobel")
        ttk.Combobox(controls, textvariable=self.algorithm,
                     values=["Sobel", "Prewitt", "LoG"], state="readonly").grid(row=0, column=1, padx=4)
        ttk.Button(controls, text="Detect Edges", command=self.detect).grid(row=0, column=2, padx=4)
        ttk.Button(controls, text="Save Result", command=self.save).grid(row=0, column=3, padx=4)
        tools = ttk.Frame(root)
        tools.pack(padx=12, pady=4)
        ttk.Button(tools, text="Gaussian Noise", command=lambda: self.apply_noise("gaussian")).grid(row=0,column=0,padx=3)
        ttk.Button(tools, text="Salt & Pepper", command=lambda: self.apply_noise("sp")).grid(row=0,column=1,padx=3)
        ttk.Button(tools, text="Gaussian Filter", command=lambda: self.apply_filter("gaussian")).grid(row=0,column=2,padx=3)
        ttk.Button(tools, text="Median Filter", command=lambda: self.apply_filter("median")).grid(row=0,column=3,padx=3)
        ttk.Button(tools, text="Equalize Histogram", command=self.equalize).grid(row=0,column=4,padx=3)

    def _show(self, image: np.ndarray) -> None:
        display = Image.fromarray(image).resize((420, 320))
        self._photo = ImageTk.PhotoImage(display)
        self.preview.configure(image=self._photo, text="")

    def upload(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp *.tif")])
        if path:
            try:
                self.image = load_image(path)
                self.result = None
                self._show(self.image)
            except Exception as exc:
                messagebox.showerror("Image loading error", str(exc))

    def apply_noise(self, kind: str) -> None:
        if self.image is None:
            messagebox.showinfo("Upload required", "Please upload an image first.")
            return
        self.image = (add_gaussian_noise(self.image, seed=42) if kind == "gaussian"
                      else add_salt_pepper_noise(self.image, seed=42))
        self._show(self.image)

    def apply_filter(self, kind: str) -> None:
        if self.image is None:
            messagebox.showinfo("Upload required", "Please upload an image first.")
            return
        self.image = gaussian_denoise(self.image) if kind == "gaussian" else median_denoise(self.image)
        self._show(self.image)

    def equalize(self) -> None:
        if self.image is not None:
            self.image = equalize_histogram(self.image)
            self._show(self.image)

    def detect(self) -> None:
        if self.image is None:
            messagebox.showinfo("Upload required", "Please upload an image first.")
            return
        name = self.algorithm.get()
        self.result = (detect_sobel(self.image)["edges"] if name == "Sobel"
                       else detect_prewitt(self.image)["edges"] if name == "Prewitt"
                       else detect_log(self.image)["edges"])
        self._show(self.result)

    def save(self) -> None:
        if self.result is None:
            messagebox.showinfo("No result", "Run edge detection before saving.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG image", "*.png")])
        if path:
            Image.fromarray(self.result).save(path)
            messagebox.showinfo("Saved", f"Result saved to {path}")

def launch_gui() -> None:
    """Create and run the desktop application."""
    root = tk.Tk()
    ImageSegmentationApp(root)
    root.mainloop()
