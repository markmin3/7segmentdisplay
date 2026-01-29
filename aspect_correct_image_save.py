# aspect_correct_image_save.py
from PIL import Image
import sys
import math

def compute_brightness_array(img_path, cols, rows, digit_width_factor=0.6):
    """
    Returns a 2D list brightness[r][c] with values 0..255,
    cols = number of columns,
    rows = number of rows,
    digit_width_factor = digit_width / digit_height (≈0.6 for 7-seg).
    """
    img = Image.open(img_path).convert("L")  # grayscale
    orig_w, orig_h = img.size

    # vertical stretch factor = H_cell / W_cell = 1 / digit_width_factor
    vert_scale = 1.0 / digit_width_factor
    adjusted_rows = max(1, int(math.ceil(rows * vert_scale)))

    # Resize for sampling
    sample = img.resize((cols, adjusted_rows), resample=Image.LANCZOS)
    pix = sample.load()

    brightness = [[0] * cols for _ in range(rows)]
    block_h = adjusted_rows / rows

    for r in range(rows):
        y0 = r * block_h
        y1 = (r + 1) * block_h
        y_start = int(math.floor(y0))
        y_end = int(math.ceil(y1))
        y_start = max(0, y_start)
        y_end = min(adjusted_rows, y_end)
        for c in range(cols):
            s = 0
            count = 0
            for y in range(y_start, y_end):
                s += pix[c, y]
                count += 1
            brightness[r][c] = int(s / count) if count > 0 else pix[c, int((y0 + y1)/2)]
    return brightness

def save_brightness_image(brightness, cell_size=1, out_path="output.png"):
    rows = len(brightness)
    cols = len(brightness[0]) if rows > 0 else 0

    out = Image.new("L", (cols * cell_size, rows * cell_size), color=0)
    for r in range(rows):
        for c in range(cols):
            val = brightness[r][c]
            # Create a small square for this pixel
            for y in range(r * cell_size, (r+1) * cell_size):
                for x in range(c * cell_size, (c+1) * cell_size):
                    out.putpixel((x, y), val)
    out.save(out_path)
    print(f"Saved {cols}x{rows} brightness image to {out_path}")

def main():
    if len(sys.argv) < 5:
        print("Usage: python aspect_correct_image_save.py <image> <cols> <rows> <output.png> [cell_size] [digit_width_factor]")
        sys.exit(1)

    img_path = sys.argv[1]
    cols = int(sys.argv[2])
    rows = int(sys.argv[3])
    out_path = sys.argv[4]
    cell_size = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    digit_width_factor = float(sys.argv[6]) if len(sys.argv) > 6 else 0.6

    brightness = compute_brightness_array(img_path, cols, rows, digit_width_factor=digit_width_factor)
    save_brightness_image(brightness, cell_size=cell_size, out_path=out_path)

if __name__ == "__main__":
    main()
