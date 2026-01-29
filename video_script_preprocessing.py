import cv2
import numpy as np
from PIL import Image, ImageEnhance

# --- Configuration ---
input_video = "porter_intro_test.mp4"
output_video = "porter_intro_test_preprocessed.mp4"
size_factor = 15
contrast_factor = 1.5
vertical_stretch_factor = 0.8

# Open input video
cap = cv2.VideoCapture(input_video)
fps = cap.get(cv2.CAP_PROP_FPS)

new_width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) / size_factor)
new_height = int((cap.get(cv2.CAP_PROP_FRAME_HEIGHT) / size_factor) * vertical_stretch_factor)

# Setup output video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_video, fourcc, fps, (new_width, new_height))

# Process each frame
frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to PIL Image
    pil_frame = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("L")
    width, height = pil_frame.size
    resized = pil_frame.resize((new_width, new_height))
    
    enhancer = ImageEnhance.Contrast(resized)
    img_enhanced = enhancer.enhance(contrast_factor)

    # Convert to OpenCV format and write frame
    out_frame_cv = cv2.cvtColor(np.array(img_enhanced), cv2.COLOR_RGBA2BGR)
    out.write(out_frame_cv)

    frame_count += 1
    if frame_count % 10 == 0:
        print(f"Processed {frame_count} frames...")

cap.release()
out.release()
print(f"Saved video as {output_video}")
