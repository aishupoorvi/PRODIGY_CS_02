import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# Global variables
img = None
encrypted_img = None

# ------------------ Select Image ------------------
def browse_image():
    global img
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if path:
        img = Image.open(path)
        show_preview(img, original_label)

# ------------------ Show Image Preview ------------------
def show_preview(image, label):
    image = image.resize((250, 200))
    tk_img = ImageTk.PhotoImage(image)
    label.config(image=tk_img)
    label.image = tk_img

# ------------------ Encrypt / Decrypt ------------------
def process_image(mode):
    global img, encrypted_img

    if img is None:
        messagebox.showerror("Error", "Please select an image first!")
        return

    try:
        key = int(key_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Key must be a number!")
        return

    if mode == "decrypt":
        key = -key  # reverse operation

    encrypted_img = img.copy()
    pixels = encrypted_img.load()

    for i in range(encrypted_img.width):
        for j in range(encrypted_img.height):
            r, g, b = pixels[i, j]
            pixels[i, j] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    show_preview(encrypted_img, output_label)
    status_label.config(text="Encryption/Decryption Successful!")

# ------------------ Save Image ------------------
def save_image():
    global encrypted_img
    if encrypted_img:
        path = filedialog.asksaveasfilename(defaultextension=".png")
        encrypted_img.save(path)
        messagebox.showinfo("Saved", "Image saved successfully!")

# ------------------ GUI Design ------------------
root = tk.Tk()
root.title("Image Encryption Tool")
root.geometry("650x500")
root.config(bg="#1E1E2F")

tk.Label(root, text="Pixel Image Encryption Tool",
         font=("Arial", 16, "bold"),
         bg="#1E1E2F", fg="white").pack(pady=10)

# Buttons
tk.Button(root, text="Browse Image", command=browse_image,
          bg="#3498DB", fg="white", width=15).pack(pady=5)

tk.Label(root, text="Enter Key (Number):",
         bg="#1E1E2F", fg="white").pack()

key_entry = tk.Entry(root)
key_entry.pack(pady=5)

tk.Button(root, text="Encrypt Image",
          command=lambda: process_image("encrypt"),
          bg="green", fg="white", width=15).pack(pady=5)

tk.Button(root, text="Decrypt Image",
          command=lambda: process_image("decrypt"),
          bg="red", fg="white", width=15).pack(pady=5)

tk.Button(root, text="Save Image",
          command=save_image,
          bg="purple", fg="white", width=15).pack(pady=10)

# Image Preview Area
frame = tk.Frame(root, bg="#1E1E2F")
frame.pack(pady=10)

original_label = tk.Label(frame, bg="black")
original_label.grid(row=0, column=0, padx=10)

output_label = tk.Label(frame, bg="black")
output_label.grid(row=0, column=1, padx=10)

status_label = tk.Label(root, text="", bg="#1E1E2F", fg="lightgreen")
status_label.pack(pady=10)

root.mainloop()
