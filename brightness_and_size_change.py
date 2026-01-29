from PIL import Image, ImageEnhance

img_path = "chickboy.png"
size_factor = 16
contrast_factor = 2.0
vertical_stretch_factor = 0.82

img = Image.open(img_path).convert("RGBA")
width, height = img.size
img = img.resize((int(width / size_factor), int((height / size_factor) * vertical_stretch_factor)))
img = img.convert("L")

# Optional
enhancer = ImageEnhance.Contrast(img)
img_enhanced = enhancer.enhance(contrast_factor)

img_enhanced.save(f"new_{img_path}")
