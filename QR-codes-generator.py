import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from qrcode.exceptions import DataOverflowError
from PIL import ImageTk
import os
import uuid
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer

# def select_image():
#     file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")])
#     if file_path:
#         image_path_var.set(file_path)

def generate_qr_code():
    qr_type = qr_type_var.get()
    data = ""

    if qr_type == "Text":
        data = text_entry.get()
    elif qr_type == "URL":
        data = url_entry.get()
    # elif qr_type == "Image":
    #     image_path = image_path_var.get()
    #     if image_path:
    #         if not os.path.exists("qr_images"):
    #             os.makedirs("qr_images")
            
        filename = f"qr_images/{uuid.uuid4()}.jpg"
            
        # with Image.open(image_path) as img:
        #         img.thumbnail((100, 100))
        #         img.save(filename, "JPEG", quality=30)
            
        #     data = os.path.abspath(filename)

    if not data:
        messagebox.showerror("Error", "Please enter data for the QR code")
        return

    for version in range(1, 41):
        qr = qrcode.QRCode(version=version, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        qr.add_data(data)
        try:
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white", image_factory=StyledPilImage, module_drawer=RoundedModuleDrawer())
            
            img = img.resize((300, 300))
            photo = ImageTk.PhotoImage(img)
            qr_label.config(image=photo)
            qr_label.image = photo
            return
        except DataOverflowError:
            continue

    messagebox.showerror("Error", "Data too large for QR code")

def update_input_fields(*args):
    qr_type = qr_type_var.get()
    text_entry.grid_remove()
    url_entry.grid_remove()
    image_path_entry.grid_remove()
    # browse_button.grid_remove()

    if qr_type == "Text":
        text_entry.grid()
    elif qr_type == "URL":
        url_entry.grid()
    elif qr_type == "Image":
        image_path_entry.grid()
        # browse_button.grid()

# Create main window
root = tk.Tk()
root.title("QR Code Generator")

# Create and place widgets
qr_type_var = tk.StringVar(value="Text")
qr_type_var.trace("w", update_input_fields)

ttk.Label(root, text="QR Code Type:").grid(row=0, column=0, padx=5, pady=5)
ttk.Combobox(root, textvariable=qr_type_var, values=["Text", "URL"]).grid(row=0, column=1, padx=5, pady=5)

text_entry = ttk.Entry(root, width=50)
text_entry.grid(row=1, column=0, columnspan=2, padx=5, pady=5)

url_entry = ttk.Entry(root, width=50)
url_entry.grid(row=1, column=0, columnspan=2, padx=5, pady=5)
url_entry.grid_remove()

image_path_var = tk.StringVar()
image_path_entry = ttk.Entry(root, textvariable=image_path_var, width=50)
image_path_entry.grid(row=1, column=0, columnspan=2, padx=5, pady=5)
image_path_entry.grid_remove()

# browse_button = ttk.Button(root, text="Browse", command=select_image)
# browse_button.grid(row=1, column=2, padx=5, pady=5)
# browse_button.grid_remove()

generate_button = ttk.Button(root, text="Generate QR Code", command=generate_qr_code)
generate_button.grid(row=2, column=0, columnspan=3, pady=10)

qr_label = ttk.Label(root)
qr_label.grid(row=3, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()