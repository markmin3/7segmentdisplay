from PIL import Image, ImageEnhance

seg_files = "seg_brightness"
segment_size_factor = 45               # the bigger, the smaller the 7 segment is

# Load and resize all digit images once
digit_images = []
for segindex in range(15):  # 0..14
    img = Image.open(f"{seg_files}/{segindex}.png").convert("RGBA")
    width, height = img.size

    img = img.resize((int(width / segment_size_factor), int(height / segment_size_factor)))
    digit_images.append(img)  # keep PIL Image objects

new_width, new_height = 64, 18

tile_w, tile_h = digit_images[0].size
output = Image.new("RGBA", (new_width * tile_w, new_height * tile_h), (0, 0, 0, 255))

# Paste tiles
for i in range(new_width):     
    for j in range(new_height):  

        tile = digit_images[14]
        output.paste(tile, (i * tile_w, j * tile_h), tile)  # use tile as mask for transparency


output.save("sizetest.png")
print(f"Saved as sizetest.png")