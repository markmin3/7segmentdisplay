from PIL import Image, ImageEnhance

def image_to_brightness_matrix(img):
    width, height = img.size
    pixels = img.load()

    matrix = []
    for y in range(height):
        row = []
        for x in range(width):
            row.append(pixels[x, y])  # brightness 0..255
        matrix.append(row)
    return matrix

# --- Configuration ---
input_image = "texttest.png"
# output_image = f"7seg_{input_image}"
output_image = "output.png"
seg_files = "seg_brightness"
segment_size_factor = 25               # the bigger, the smaller the 7 segment is
image_downscaling = 1                 # the bigger, the smaller the input image is
contrast_factor = 1.4
vertical_stretch_factor = 0.80

img = Image.open(input_image).convert("L")
width, height = img.size

new_width = int(width / image_downscaling)
new_height = int((height / image_downscaling) * vertical_stretch_factor)

print(f"{new_width}, {new_height}")

img = img.resize((new_width, new_height))

# Optional with contrast factor
enhancer = ImageEnhance.Contrast(img)
processed_img = enhancer.enhance(contrast_factor)

# Load and resize all digit images once
digit_images = []
for segindex in range(15):  # 0..14
    img = Image.open(f"{seg_files}/{segindex}.png").convert("RGBA")
    width, height = img.size

    img = img.resize((int(width / segment_size_factor), int(height / segment_size_factor)))
    digit_images.append(img)  # keep PIL Image objects

# Get brightness matrix
brightness_matrix = image_to_brightness_matrix(processed_img)

# Create a blank output image
tile_w, tile_h = digit_images[0].size
output = Image.new("RGBA", (new_width * tile_w, new_height * tile_h), (0, 0, 0, 255))

# Paste tiles
for i in range(new_width):     
    for j in range(new_height):  
        brightness = brightness_matrix[j][i]
        segindex = int((brightness / 255) * 14)
        segindex = min(max(segindex, 0), 14)  # clamp 0–14

        tile = digit_images[segindex]
        output.paste(tile, (i * tile_w, j * tile_h), tile)  # use tile as mask for transparency

# Save result

# tint_color = (255, 255, 255)  # red
# overlay = Image.new("RGBA", output.size, tint_color)

# # Blend original and overlay
# tinted = Image.blend(output, overlay, alpha=0.8)  

r, g, b, a = 0, 0, 0, 255
colored_img = Image.new("RGBA", output.size, (r, g, b, 0))
colored_img.paste(output, mask=output.split()[3])  # use alpha as mask

colored_img.save(output_image)
print(f"Saved as {output_image}")
