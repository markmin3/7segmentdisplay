# import tkinter as tk

# # segment layout mapping (a, b, c, d, e, f, g)
# DIGIT_TO_SEGMENTS = {
#     "0": ("a", "b", "c", "d", "e", "f"),
#     "1": ("b", "c"),
#     "2": ("a", "b", "g", "e", "d"),
#     "3": ("a", "b", "c", "d", "g"),
#     "4": ("f", "g", "b", "c"),
#     "5": ("a", "f", "g", "c", "d"),
#     "6": ("a", "f", "e", "d", "c", "g"),
#     "7": ("a", "b", "c"),
#     "8": ("a", "b", "c", "d", "e", "f", "g"),
#     "9": ("a", "b", "c", "d", "f", "g"),
#     "-": ("g",),  # minus sign using middle segment
#     " ": tuple(),  # blank
# }

# class SevenSegmentDigit:
#     def __init__(self, canvas, x, y, size=60, thickness=12, off_color="#222", on_color="#ff2d2d"):
#         """
#         Create one 7-seg digit at top-left (x, y).
#         size: overall height of the digit
#         thickness: segment thickness
#         """
#         self.canvas = canvas
#         self.x = x
#         self.y = y
#         self.size = size
#         self.thickness = thickness
#         self.on_color = on_color
#         self.off_color = off_color

#         # compute a few geometry constants
#         s = size
#         t = thickness
#         w = s * 0.6  # width of the digit
#         h = s
#         gap = max(2, int(t/4))

#         # Helpful points for building segments as polygons
#         left = x
#         right = x + w
#         top = y
#         bottom = y + h
#         mid_y = y + h/2

#         # Coordinates for horizontal segments (a, d, g) drawn as polygons (flat ends)
#         # Coordinates for vertical segments (b, c, e, f)
#         # We'll define 7 polygons: a,b,c,d,e,f,g
#         # a: top horizontal
#         a = [
#             (left + t, top),
#             (right - t, top),
#             (right - t - gap, top + t),
#             (left + t + gap, top + t),
#         ]
#         # d: bottom horizontal
#         d = [
#             (left + t, bottom),
#             (right - t, bottom),
#             (right - t - gap, bottom - t),
#             (left + t + gap, bottom - t),
#         ]
#         # g: middle horizontal
#         g = [
#             (left + t + gap/2, mid_y - t/2),
#             (right - t - gap/2, mid_y - t/2),
#             (right - t - gap, mid_y + t/2),
#             (left + t + gap, mid_y + t/2),
#         ]

#         # f: top-left vertical
#         f = [
#             (left, top + t),
#             (left + t, top + t + gap),
#             (left + t + gap/2, mid_y - t/2 - gap/2),
#             (left + t, mid_y - t/2),
#             (left, mid_y - t/2 - gap),
#         ]
#         # e: bottom-left vertical
#         e = [
#             (left, mid_y + t/2 + gap),
#             (left + t, mid_y + t/2),
#             (left + t + gap/2, bottom - t - gap),
#             (left + t, bottom - t),
#             (left, bottom - t - gap/2),
#         ]
#         # b: top-right vertical
#         b = [
#             (right, top + t),
#             (right - t, top + t + gap),
#             (right - t - gap/2, mid_y - t/2 - gap/2),
#             (right - t, mid_y - t/2),
#             (right, mid_y - t/2 - gap),
#         ]
#         # c: bottom-right vertical
#         c = [
#             (right, mid_y + t/2 + gap),
#             (right - t, mid_y + t/2),
#             (right - t - gap/2, bottom - t - gap),
#             (right - t, bottom - t),
#             (right, bottom - t - gap/2),
#         ]

#         # store segment polygon definitions and create polygons on canvas
#         self.segment_coords = {
#             "a": a,
#             "b": b,
#             "c": c,
#             "d": d,
#             "e": e,
#             "f": f,
#             "g": g,
#         }
#         self.segments = {}
#         for name, coords in self.segment_coords.items():
#             flat = []
#             for (xx, yy) in coords:
#                 flat.extend((xx, yy))
#             poly = canvas.create_polygon(flat, fill=self.off_color, outline="#000", width=1)
#             self.segments[name] = poly

#     def set_segments(self, names_on):
#         """Turn on the segments listed in names_on (iterable)."""
#         on_set = set(names_on)
#         for name, poly_id in self.segments.items():
#             color = self.on_color if name in on_set else self.off_color
#             self.canvas.itemconfig(poly_id, fill=color)

#     def show_char(self, ch):
#         ch = str(ch)
#         segs = DIGIT_TO_SEGMENTS.get(ch, tuple())
#         self.set_segments(segs)


# class SevenSegmentDisplayMatrix:
#     def __init__(self, root, digits=4, size=100, spacing=10, thickness=None):
#         self.root = root
#         self.digits = digits
#         self.size = size
#         self.spacing = spacing
#         self.thickness = thickness if thickness is not None else max(8, int(size * 0.12))

#         total_width = int(digits * (size*0.6) + (digits-1) * spacing + 20)
#         total_height = int(size + 20)
#         self.canvas = tk.Canvas(root, width=total_width, height=total_height, bg="#111")
#         self.canvas.pack(padx=10, pady=10)

#         self.digit_objs = []
#         start_x = 10
#         for i in range(digits):
#             d = SevenSegmentDigit(
#                 self.canvas,
#                 x=start_x + i * ((size*0.6) + spacing),
#                 y=10,
#                 size=size,
#                 thickness=self.thickness
#             )
#             self.digit_objs.append(d)

#     def show(self, text):
#         """Show a string across the digits. Non-supported characters become blank."""
#         text = str(text)
#         # align right by default: pad from left with spaces if shorter
#         if len(text) > self.digits:
#             text = text[-self.digits:]  # show last N characters
#         text = text.rjust(self.digits)
#         for i, ch in enumerate(text):
#             self.digit_objs[i].show_char(ch)


# def main():
#     root = tk.Tk()
#     root.title("7-Segment Display Matrix")

#     display_frame = tk.Frame(root)
#     display_frame.pack()

#     display = SevenSegmentDisplayMatrix(display_frame, digits=32, size=50, spacing=30)

#     controls = tk.Frame(root)
#     controls.pack(pady=6)

#     # entry = tk.Entry(controls, width=20, font=("Consolas", 14))
#     # entry.grid(row=0, column=0, padx=4)

#     # def update_display():
#     #     s = entry.get()
#     #     display.show(s)
#     # btn_show = tk.Button(controls, text="Show", command=update_display)
#     # btn_show.grid(row=0, column=1, padx=4)

#     # # quick sample buttons
#     # def show_sample(n):
#     #     display.show(n)
#     #     entry.delete(0, tk.END)
#     #     entry.insert(0, str(n))

#     # samples = tk.Frame(root)
#     # samples.pack(pady=4)
#     # for val in ["123", "888888", "42", "- -", "HELLO"]:
#     #     b = tk.Button(samples, text=val, command=lambda v=val: show_sample(v))
#     #     b.pack(side=tk.LEFT, padx=3)

#     # # show a default
#     display.show("012345")

#     # # bind Enter to update
#     # root.bind("<Return>", lambda e: update_display())

#     root.mainloop()

# if __name__ == "__main__":
#     main()




import tkinter as tk
from PIL import ImageTk, Image, ImageEnhance
import os

def image_to_brightness_matrix(image_path):
    """
    Loads an image and returns a 2D matrix of brightness values (0-255).
    """
    img = Image.open(image_path).convert("L")  # convert to grayscale
    width, height = img.size
    pixels = img.load()

    matrix = []
    for y in range(height):
        row = []
        for x in range(width):
            row.append(pixels[x, y])  # brightness 0..255
        matrix.append(row)

    return matrix


# def increase_contrast(input_path, output_path, factor=3.0):
#     """
#     Increase contrast of an image and save it.
#     factor > 1.0 = more contrast
#     factor = 1.0 = original image
#     factor < 1.0 = less contrast
#     """
#     img = Image.open(input_path)

#     enhancer = ImageEnhance.Contrast(img)
#     img_enhanced = enhancer.enhance(factor)

#     img_enhanced.save(output_path)
#     print(f"Saved contrast-adjusted image to {output_path}")

# print(image_to_brightness_matrix("output.png"))

image = "new_dan_pog.png"
seg_files = "seg_brightness"

with Image.open(image).convert("RGBA") as img:
    totalwidth, totalheight = img.size
size_factor = 60

root = tk.Tk()
root.configure(background='black')

# img = Image.open("3.png").convert("RGBA")
# width, height = img.size
# img = img.resize((int(width / size_factor), int(height / size_factor)))

brightness_matrix = image_to_brightness_matrix(image)

digit_images = []
for segindex in range(15):  # 0..14
    img = Image.open(f"{seg_files}/{segindex}.png").convert("RGBA")
    width, height = img.size
    img = img.resize((int(width / size_factor), int(height / size_factor)))
    digit_images.append(ImageTk.PhotoImage(img))  # keep reference!


# Keep labels (optional, prevents garbage collection issues with widgets too)
labels = []

for i in range(totalwidth):     # row = y
    for j in range(totalheight):  # col = x
        brightness = brightness_matrix[j][i]
        segindex = int((brightness / 255) * 14)

        label = tk.Label(root, image=digit_images[segindex],
                         borderwidth=0, highlightthickness=0,
                         background="black")
        label.grid(row=j, column=i, padx=0, pady=0)
        labels.append(label)  # keep reference

root.mainloop()