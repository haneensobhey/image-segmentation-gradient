
"""PixelLab - Image Processing Studio.
Modern CustomTkinter graphical interface.
"""

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk
from PIL import Image
import numpy as np

from src.processing.preprocessing import load_image
from src.algorithms.sobel import detect_sobel
from src.algorithms.prewitt import detect_prewitt
from src.algorithms.log import detect_log
from src.processing.noise import add_gaussian_noise, add_salt_pepper_noise
from src.processing.denoising import gaussian_denoise, median_denoise
from src.processing.histogram import equalize_histogram


class ImageSegmentationApp:

    NAVY = "#101D35"
    NAVY_LIGHT = "#1C2C47"
    NAVY_HOVER = "#293B59"

    CREAM = "#F5EFE5"
    CARD = "#FFFCF7"
    BEIGE = "#E8DED0"
    SOFT_BEIGE = "#F0E8DD"

    PINK = "#F0DCE0"
    PINK_DARK = "#D9AEB9"

    TEXT = "#393B42"
    MUTED = "#85817D"
    WHITE = "#FFFFFF"
    BORDER = "#E5DACE"

    FONT = "Segoe UI"

    def __init__(self, root):

        self.root = root

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.root.title("PixelLab | Image Processing Studio")
        self.root.geometry("1440x900")
        self.root.minsize(1150, 760)
        self.root.configure(fg_color=self.CREAM)

        self.image = None
        self.original_image = None
        self.result = None
        self.pending_result = None

        self.current_tool = "Edge Detection"

        self.original_photo = None
        self.processed_photo = None

        # Keep references to all displayed images
        self.image_references = []

        self.option_var = tk.StringVar(value="Sobel")
        self.status_var = tk.StringVar(value="Ready")

        self._build_interface()
        self._select_tool("Edge Detection")

    # -------------------------------------------------
    # BUTTONS
    # -------------------------------------------------

    def _make_button(
        self,
        parent,
        text,
        command,
        bg,
        fg,
        hover_bg=None,
        width=130,
        font_size=12
    ):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            width=width,
            height=42,
            corner_radius=12,
            fg_color=bg,
            text_color=fg,
            hover_color=hover_bg or bg,
            border_width=0,
            font=(self.FONT, font_size, "bold"),
            cursor="hand2"
        )

    # -------------------------------------------------
    # MAIN INTERFACE
    # -------------------------------------------------

    def _build_interface(self):

        # Top bar
        self.topbar = ctk.CTkFrame(
            self.root,
            fg_color=self.NAVY,
            corner_radius=0,
            height=88
        )
        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)

        # Brand
        brand = ctk.CTkFrame(
            self.topbar,
            fg_color="transparent"
        )
        brand.pack(side="left", padx=30, pady=12)

        ctk.CTkLabel(
            brand,
            text="◈",
            font=(self.FONT, 34, "bold"),
            text_color=self.PINK_DARK
        ).pack(side="left", padx=(0, 12))

        brand_text = ctk.CTkFrame(
            brand,
            fg_color="transparent"
        )
        brand_text.pack(side="left")

        ctk.CTkLabel(
            brand_text,
            text="PixelLab",
            font=(self.FONT, 24, "bold"),
            text_color=self.WHITE
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand_text,
            text="IMAGE PROCESSING STUDIO",
            font=(self.FONT, 9),
            text_color="#D2D5DE"
        ).pack(anchor="w")

        # Top actions
        actions = ctk.CTkFrame(
            self.topbar,
            fg_color="transparent"
        )
        actions.pack(side="right", padx=28, pady=20)

        ctk.CTkLabel(
            actions,
            textvariable=self.status_var,
            font=(self.FONT, 11, "bold"),
            text_color="#D6E9DD",
            fg_color=self.NAVY_LIGHT,
            corner_radius=12
        ).pack(side="left", padx=10, ipadx=10, ipady=8)

        self._make_button(
            actions,
            "＋  Upload Image",
            self.upload,
            self.CREAM,
            self.NAVY,
            self.BEIGE,
            width=145
        ).pack(side="left", padx=5)

        self._make_button(
            actions,
            "Save Result",
            self.save,
            self.PINK,
            self.NAVY,
            self.PINK_DARK,
            width=125
        ).pack(side="left", padx=5)

        # Main body
        body = ctk.CTkFrame(
            self.root,
            fg_color=self.CREAM,
            corner_radius=0
        )
        body.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            body,
            fg_color=self.NAVY,
            corner_radius=0,
            width=235
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self._build_sidebar()

        # Workspace
        self.workspace = ctk.CTkFrame(
            body,
            fg_color=self.CREAM,
            corner_radius=0
        )
        self.workspace.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=18
        )

        self._build_workspace()

    # -------------------------------------------------
    # SIDEBAR
    # -------------------------------------------------

    def _build_sidebar(self):

        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=(self.FONT, 10, "bold"),
            text_color="#AAB3C2"
        ).pack(anchor="w", padx=25, pady=(35, 20))

        self.tool_buttons = {}

        tools = [
            ("Edge Detection", "⌗"),
            ("Filters", "☷"),
            ("Noise", "〰"),
            ("Enhancement", "◐")
        ]

        for name, icon in tools:

            button = ctk.CTkButton(
                self.sidebar,
                text=f"{icon}    {name}",
                command=lambda tool=name: self._select_tool(tool),
                height=50,
                corner_radius=13,
                fg_color="transparent",
                hover_color=self.NAVY_HOVER,
                text_color=self.WHITE,
                font=(self.FONT, 12),
                anchor="w",
                border_spacing=15
            )

            button.pack(fill="x", padx=13, pady=5)
            self.tool_buttons[name] = button

        ctk.CTkFrame(
            self.sidebar,
            fg_color="#46516A",
            height=1,
            corner_radius=0
        ).pack(fill="x", padx=24, pady=25)

        ctk.CTkLabel(
            self.sidebar,
            text="IMAGE STUDIO",
            font=(self.FONT, 10, "bold"),
            text_color="#AAB3C2"
        ).pack(anchor="w", padx=25)

        ctk.CTkLabel(
            self.sidebar,
            text="Process\nExplore\nCreate",
            justify="left",
            font=(self.FONT, 21, "bold"),
            text_color=self.PINK_DARK
        ).pack(anchor="w", padx=28, pady=22)

        ctk.CTkLabel(
            self.sidebar,
            text="Digital Image Processing",
            font=(self.FONT, 9),
            text_color="#AAB3C2"
        ).pack(side="bottom", pady=25)

    def _select_tool(self, tool):

        self.current_tool = tool
        self.pending_result = None

        for name, button in self.tool_buttons.items():

            if name == tool:
                button.configure(
                    fg_color=self.PINK,
                    text_color=self.NAVY,
                    hover_color=self.PINK_DARK,
                    font=(self.FONT, 12, "bold")
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=self.WHITE,
                    hover_color=self.NAVY_HOVER,
                    font=(self.FONT, 12)
                )

        self._update_settings()
        self.status_var.set(f"{tool} selected")

    # -------------------------------------------------
    # WORKSPACE
    # -------------------------------------------------

    def _build_workspace(self):

        # Heading
        title_row = ctk.CTkFrame(
            self.workspace,
            fg_color="transparent"
        )
        title_row.pack(fill="x", pady=(0, 12))

        heading = ctk.CTkFrame(
            title_row,
            fg_color="transparent"
        )
        heading.pack(side="left")

        ctk.CTkLabel(
            heading,
            text="Image Workspace",
            font=(self.FONT, 22, "bold"),
            text_color=self.NAVY
        ).pack(anchor="w")

        ctk.CTkLabel(
            heading,
            text="Upload, process and explore your images",
            font=(self.FONT, 11),
            text_color=self.MUTED
        ).pack(anchor="w", pady=(3, 0))

        self._make_button(
            title_row,
            "↺  Reset Image",
            self.reset_image,
            self.BEIGE,
            self.NAVY,
            self.PINK,
            width=140
        ).pack(side="right", pady=5)

        # Settings panel - ABOVE image previews
        self.settings_panel = ctk.CTkFrame(
            self.workspace,
            fg_color=self.CARD,
            corner_radius=18,
            border_width=1,
            border_color=self.BORDER
        )
        self.settings_panel.pack(
            fill="x",
            pady=(0, 14)
        )

        settings_header = ctk.CTkFrame(
            self.settings_panel,
            fg_color="transparent"
        )
        settings_header.pack(
            fill="x",
            padx=22,
            pady=(12, 3)
        )

        self.settings_title = ctk.CTkLabel(
            settings_header,
            text="Tool Settings",
            font=(self.FONT, 16, "bold"),
            text_color=self.NAVY
        )
        self.settings_title.pack(side="left")

        self.settings_body = ctk.CTkFrame(
            self.settings_panel,
            fg_color="transparent"
        )
        self.settings_body.pack(
            fill="x",
            padx=22,
            pady=(5, 12)
        )

        # Image previews
        images_row = ctk.CTkFrame(
            self.workspace,
            fg_color="transparent"
        )
        images_row.pack(fill="both", expand=True)

        images_row.grid_columnconfigure(0, weight=1)
        images_row.grid_columnconfigure(1, weight=1)
        images_row.grid_rowconfigure(0, weight=1)

        self.original_panel = self._create_image_panel(
            images_row,
            "Original Image",
            "Upload an image to get started"
        )
        self.original_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        self.processed_panel = self._create_image_panel(
            images_row,
            "Processed Image",
            "Your processed image will appear here"
        )
        self.processed_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(8, 0)
        )

        # Footer
        footer = ctk.CTkFrame(
            self.workspace,
            fg_color="transparent"
        )
        footer.pack(fill="x", pady=(8, 0))

        ctk.CTkLabel(
            footer,
            text="PixelLab  •  Process. Explore. Create.",
            font=(self.FONT, 10),
            text_color=self.MUTED
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="Image Processing Studio",
            font=(self.FONT, 10),
            text_color=self.MUTED
        ).pack(side="right")

    # -------------------------------------------------
    # IMAGE PANELS
    # -------------------------------------------------

    def _create_image_panel(self, parent, title, placeholder):

        panel = ctk.CTkFrame(
            parent,
            fg_color=self.CARD,
            corner_radius=20,
            border_width=1,
            border_color=self.BORDER
        )

        header = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=18, pady=15)

        ctk.CTkLabel(
            header,
            text=title,
            font=(self.FONT, 14, "bold"),
            text_color=self.NAVY
        ).pack(side="left")

        image_area = ctk.CTkFrame(
            panel,
            fg_color=self.SOFT_BEIGE,
            corner_radius=15
        )
        image_area.pack(
            fill="both",
            expand=True,
            padx=14,
            pady=(0, 14)
        )

        image_label = ctk.CTkLabel(
            image_area,
            text=placeholder,
            font=(self.FONT, 12),
            text_color=self.MUTED,
            justify="center"
        )
        image_label.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        if title == "Original Image":
            self.original_label = image_label
        else:
            self.processed_label = image_label

        return panel

    # -------------------------------------------------
    # TOOL SETTINGS
    # -------------------------------------------------

    def _update_settings(self):

        for widget in self.settings_body.winfo_children():
            widget.destroy()

        descriptions = {
            "Edge Detection": "Choose an edge detection algorithm.",
            "Noise": "Choose the noise type you want to add.",
            "Filters": "Choose a filter to reduce image noise.",
            "Enhancement": "Improve image contrast using histogram equalization."
        }

        self.settings_title.configure(
            text=f"{self.current_tool} Settings"
        )

        ctk.CTkLabel(
            self.settings_body,
            text=descriptions[self.current_tool],
            font=(self.FONT, 11),
            text_color=self.TEXT
        ).pack(anchor="w", pady=(0, 12))

        if self.current_tool == "Edge Detection":
            values = ["Sobel", "Prewitt", "LoG"]

        elif self.current_tool == "Noise":
            values = ["Gaussian Noise", "Salt & Pepper"]

        elif self.current_tool == "Filters":
            values = ["Gaussian Filter", "Median Filter"]

        else:
            values = ["Histogram Equalization"]

        controls = ctk.CTkFrame(
            self.settings_body,
            fg_color="transparent"
        )
        controls.pack(fill="x")

        if self.current_tool != "Enhancement":

            option_group = ctk.CTkFrame(
                controls,
                fg_color="transparent"
            )
            option_group.pack(side="left")

            ctk.CTkLabel(
                option_group,
                text="Choose Method",
                font=(self.FONT, 11, "bold"),
                text_color=self.TEXT
            ).pack(anchor="w", pady=(0, 6))

            self.option_var.set(values[0])

            self.option_menu = ctk.CTkOptionMenu(
                option_group,
                variable=self.option_var,
                values=values,
                width=220,
                height=42,
                corner_radius=10,
                fg_color=self.NAVY,
                button_color=self.NAVY_LIGHT,
                button_hover_color=self.NAVY_HOVER,
                dropdown_fg_color=self.CARD,
                dropdown_text_color=self.NAVY,
                dropdown_hover_color=self.PINK,
                text_color=self.WHITE,
                font=(self.FONT, 12),
                dropdown_font=(self.FONT, 12)
            )
            self.option_menu.pack()

        else:
            self.option_var.set(values[0])

            ctk.CTkLabel(
                controls,
                text="Histogram Equalization",
                font=(self.FONT, 12, "bold"),
                text_color=self.NAVY
            ).pack(side="left", pady=10)

        # Action buttons
        actions = ctk.CTkFrame(
            controls,
            fg_color="transparent"
        )
        actions.pack(side="right", pady=(10, 0))

        self._make_button(
            actions,
            "Preview",
            self.preview_effect,
            self.BEIGE,
            self.NAVY,
            self.PINK,
            width=115
        ).pack(side="left", padx=5)

        self._make_button(
            actions,
            "Apply Effect",
            self.apply_effect,
            self.NAVY,
            self.WHITE,
            self.NAVY_HOVER,
            width=135
        ).pack(side="left", padx=5)

    # -------------------------------------------------
    # IMAGE DISPLAY
    # -------------------------------------------------

    def _prepare_array(self, image):

        array = np.asarray(image)

        if array.dtype != np.uint8:

            array = np.nan_to_num(array)

            if array.size and array.max() <= 1:
                array = array * 255

            array = np.clip(array, 0, 255).astype(np.uint8)

        return array

    def _show_image(self, image, target):

        if image is None:
            return

        array = self._prepare_array(image)
        pil_image = Image.fromarray(array)

        if pil_image.mode not in ("RGB", "RGBA"):
            pil_image = pil_image.convert("RGB")

        max_width = 520
        max_height = 360

        resampling = getattr(Image, "Resampling", Image)

        pil_image.thumbnail(
            (max_width, max_height),
            resampling.LANCZOS
        )

        photo = ctk.CTkImage(
            light_image=pil_image,
            dark_image=pil_image,
            size=pil_image.size
        )

        self.image_references.append(photo)

        target.configure(
            image=photo,
            text=""
        )

        if target == self.original_label:
            self.original_photo = photo
        else:
            self.processed_photo = photo

    # -------------------------------------------------
    # UPLOAD IMAGE
    # -------------------------------------------------

    def upload(self):

        path = filedialog.askopenfilename(
            title="Choose an Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            loaded = load_image(path)

            self.image = np.array(loaded).copy()
            self.original_image = self.image.copy()

            self.result = None
            self.pending_result = None

            self._show_image(
                self.original_image,
                self.original_label
            )

            self.processed_label.configure(
                image=None,
                text="Your processed image will appear here"
            )
           
            self.status_var.set(
                f"Loaded: {Path(path).name}"
            )

        except Exception as exc:
            messagebox.showerror(
                "Image Loading Error",
                str(exc)
            )

    # -------------------------------------------------
    # IMAGE PROCESSING
    # -------------------------------------------------

    def _calculate_effect(self):

        if self.image is None:
            messagebox.showinfo(
                "Upload Required",
                "Please upload an image first."
            )
            return None

        name = self.option_var.get()

        if self.current_tool == "Edge Detection":

            if name == "Sobel":
                output = detect_sobel(self.image)["edges"]

            elif name == "Prewitt":
                output = detect_prewitt(self.image)["edges"]

            else:
                output = detect_log(self.image)["edges"]

        elif self.current_tool == "Noise":

            if name == "Gaussian Noise":
                output = add_gaussian_noise(
                    self.image,
                    seed=42
                )
            else:
                output = add_salt_pepper_noise(
                    self.image,
                    seed=42
                )

        elif self.current_tool == "Filters":

            if name == "Gaussian Filter":
                output = gaussian_denoise(self.image)
            else:
                output = median_denoise(self.image)

        elif self.current_tool == "Enhancement":

            output = equalize_histogram(self.image)

        else:
            return None

        return np.asarray(output).copy()

    def preview_effect(self):

        try:
            output = self._calculate_effect()

            if output is None:
                return

            self.pending_result = output

            self._show_image(
                self.pending_result,
                self.processed_label
            )

            self.status_var.set("Preview ready")

        except Exception as exc:
            messagebox.showerror(
                "Processing Error",
                str(exc)
            )

    def apply_effect(self):

        if self.pending_result is None:
            messagebox.showinfo(
                "Preview Required",
                "Please preview the effect before applying it."
            )
            return

        self.image = self.pending_result.copy()
        self.result = self.pending_result.copy()
        self.pending_result = None

        self._show_image(
            self.image,
            self.processed_label
        )

        self.status_var.set("Effect applied successfully")

    # -------------------------------------------------
    # RESET AND SAVE
    # -------------------------------------------------

    def reset_image(self):

        if self.original_image is None:
            messagebox.showinfo(
                "No Image",
                "Please upload an image first."
            )
            return

        self.image = self.original_image.copy()
        self.result = None
        self.pending_result = None

        self._show_image(
            self.original_image,
            self.original_label
        )

        self.processed_label.configure(
            image=None,
            text="Your processed image will appear here"
        )

        self.processed_photo = None

        self.status_var.set("Image reset successfully")

    def save(self):

        if self.result is None:
            messagebox.showinfo(
                "No Result",
                "Please preview and apply an effect first."
            )
            return

        path = filedialog.asksaveasfilename(
            title="Save Processed Image",
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("TIFF Image", "*.tif")
            ]
        )

        if not path:
            return

        try:
            Image.fromarray(
                self._prepare_array(self.result)
            ).save(path)

            self.status_var.set("Result saved successfully")

            messagebox.showinfo(
                "Saved",
                f"Your image was saved successfully:\n{path}"
            )

        except Exception as exc:
            messagebox.showerror(
                "Save Error",
                str(exc)
            )

    # -------------------------------------------------
    # COMPATIBILITY METHODS
    # -------------------------------------------------

    def detect(self):
        self._select_tool("Edge Detection")
        self.preview_effect()

    def apply_noise(self, kind):

        self._select_tool("Noise")

        self.option_var.set(
            "Gaussian Noise"
            if kind == "gaussian"
            else "Salt & Pepper"
        )

        self.preview_effect()

    def apply_filter(self, kind):

        self._select_tool("Filters")

        self.option_var.set(
            "Gaussian Filter"
            if kind == "gaussian"
            else "Median Filter"
        )

        self.preview_effect()

    def equalize(self):
        self._select_tool("Enhancement")
        self.preview_effect()


# -------------------------------------------------
# LAUNCH APPLICATION
# -------------------------------------------------

def launch_gui():

    root = ctk.CTk()
    ImageSegmentationApp(root)
    root.mainloop()
