from PIL import Image
import io

# Create a red JPEG image in memory
img = Image.new("RGB", (100, 100), color='red')

# Save to in-memory bytes
buffer = io.BytesIO()
img.save(buffer, format='JPEG')  # This will fail if JPEG support isn't enabled
buffer.seek(0)

# Load back from bytes
loaded_img = Image.open(buffer)
loaded_img.show()
