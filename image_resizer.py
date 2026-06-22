from PIL import Image

print("🖼️ Image Resizer")

image_path = input("Enter image file name: ")

try:
    img = Image.open(image_path)

    width = int(input("Enter new width: "))
    height = int(input("Enter new height: "))

    resized_img = img.resize((width, height))

    output_file = "resized_image.jpg"
    resized_img.save(output_file)

    print(f"✅ Image resized successfully!")
    print(f"Saved as: {output_file}")

except FileNotFoundError:
    print("❌ Image file not found.")
except Exception as e:
    print("Error:", e)
