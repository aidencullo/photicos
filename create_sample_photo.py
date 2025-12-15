from PIL import Image, ImageDraw

# Create a simple test image
img = Image.new('RGB', (800, 600), color='lightblue')
draw = ImageDraw.Draw(img)

# Draw some shapes for visual interest
draw.rectangle([100, 100, 700, 500], fill='white', outline='black', width=5)
draw.ellipse([250, 200, 550, 400], fill='yellow', outline='orange', width=3)
draw.text((300, 280), "PHOTICOS", fill='black')

img.save('photo.jpg')
print("Sample photo created: photo.jpg")
