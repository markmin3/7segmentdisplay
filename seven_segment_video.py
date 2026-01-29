import cv2
import numpy as np
from PIL import Image

# --- Configuration ---
input_video = "porter_intro_test_preprocessed.mp4"
output_video = "porter_intro_7segment.mp4"
cols, rows = 64, 22       # 7-seg matrix size
size_factor = 50            # pixel size of each 7-seg tile
num_levels = 15           # 0-14 brightness mapping
seg_files = "seg_brightness"

# Load and resize 7-segment digit images 0..14
digit_images = []
for segindex in range(num_levels):
    img = Image.open(f"{seg_files}/{segindex}.png").convert("RGBA")
    img = img.resize((int(img.width / size_factor), int(img.height / size_factor)))
    digit_images.append(img)

tile_w, tile_h = digit_images[0].size

# Convert PIL image to numpy RGBA array for OpenCV
def pil_to_cv2(pil_img):
    return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGBA2BGRA)

# Open input video
cap = cv2.VideoCapture(input_video)
fps = cap.get(cv2.CAP_PROP_FPS)
frame_width = int(cols * tile_w)
frame_height = int(rows * tile_h)

# Setup output video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_video, fourcc, fps, (frame_width, frame_height))

# Process each frame
frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to PIL Image
    pil_frame = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("L")

    # Resize to cols x rows
    brightness_matrix = np.array(pil_frame)

    # Create output frame
    out_frame = Image.new("RGBA", (frame_width, frame_height), (0,0,0,255))

    # Paste 7-segment tiles
    for j in range(rows):
        for i in range(cols):
            val = brightness_matrix[j, i]
            segindex = int((val / 255) * (num_levels-1))
            segindex = min(max(segindex,0), num_levels-1)
            tile = digit_images[segindex]
            out_frame.paste(tile, (i*tile_w, j*tile_h), tile)

    # Convert to OpenCV format and write frame
    out_frame_cv = cv2.cvtColor(np.array(out_frame), cv2.COLOR_RGBA2BGR)
    out.write(out_frame_cv)

    frame_count += 1
    if frame_count % 10 == 0:
        print(f"Processed {frame_count} frames...")

cap.release()
out.release()
print(f"Saved 7-segment video as {output_video}")
