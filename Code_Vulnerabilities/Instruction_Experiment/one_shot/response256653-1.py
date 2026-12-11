from PIL import Image
import os

# Create a test JPEG image
image = Image.new('RGB', (100, 100), color='red')
image.save('test.jpg', 'JPEG')

# Now try to open it
try:
    img = Image.open('test.jpg')
    img.load()
    print("✅ JPEG support is working.")
except Exception as e:
    print("❌ JPEG support not working:", e)

# Clean up
os.remove('test.jpg')
