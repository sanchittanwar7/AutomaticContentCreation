from PIL import Image, ImageDraw
import os

def create_mango_image(output_path="mango_test.jpg", size=(1080, 1920)):
    """Create a simple mango-shaped image for testing"""
    
    # Create a new image with a green background
    img = Image.new('RGB', size, (34, 139, 34))  # Forest green background
    draw = ImageDraw.Draw(img)
    
    # Draw a mango shape (oval with orange/yellow gradient)
    center_x, center_y = size[0] // 2, size[1] // 2
    mango_width, mango_height = size[0] // 3, size[1] // 2
    
    # Draw mango body (oval)
    bbox = [
        center_x - mango_width // 2,
        center_y - mango_height // 2,
        center_x + mango_width // 2,
        center_y + mango_height // 2
    ]
    
    # Create gradient effect by drawing multiple ovals
    for i in range(20):
        color = (255, 165 + i * 3, 0)  # Orange to yellow gradient
        offset = i * 2
        bbox_gradient = [
            bbox[0] + offset,
            bbox[1] + offset,
            bbox[2] - offset,
            bbox[3] - offset
        ]
        draw.ellipse(bbox_gradient, fill=color)
    
    # Add a small green leaf
    leaf_points = [
        (center_x + mango_width // 2 - 20, center_y - mango_height // 2 + 30),
        (center_x + mango_width // 2 + 20, center_y - mango_height // 2 + 10),
        (center_x + mango_width // 2 + 10, center_y - mango_height // 2 + 50)
    ]
    draw.polygon(leaf_points, fill=(34, 139, 34))
    
    # Save the image
    img.save(output_path, quality=95)
    print(f"✅ Mango image created: {output_path}")
    return output_path

if __name__ == "__main__":
    # Create test directory if it doesn't exist
    test_dir = "test_images"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
    
    # Generate mango image
    mango_path = os.path.join(test_dir, "mango_test.jpg")
    create_mango_image(mango_path)
    
    print(f"🎭 You can now use this image to test your video maker!")
    print(f"📁 Image saved at: {mango_path}") 