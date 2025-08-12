from itertools import cycle
from PIL import Image, ImageTk
import tkinter as tk

root = tk.Tk()
root.title("Image Slider")

# List of image file paths
image_paths = [
    r"F:\python\real_time_proj\images\dental banner.png",
    r"F:\python\real_time_proj\images\image1.jpg",
    r"F:\python\real_time_proj\images\image2.jpg",
]

image_size = (1080, 1080)

# Load and resize images
images = [Image.open(path).resize(image_size) for path in image_paths]
photo_images = [ImageTk.PhotoImage(image) for image in images]

# Iterator for cycling images
slideshow = cycle(photo_images)

label = tk.Label(root)
label.pack()

def update_image():
    photo = next(slideshow)  # Get next image
    label.config(image=photo)
    label.image = photo  # Keep reference
    root.after(2000, update_image)  # Call again after 2 seconds

play_button = tk.Button(root, text="Start Slideshow", command=update_image)
play_button.pack()

root.mainloop()
