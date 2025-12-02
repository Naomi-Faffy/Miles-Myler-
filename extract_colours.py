from PIL import Image
from collections import Counter

def get_dominant_color(image_path, num_colors=5):
    try:
        image = Image.open(image_path)
        image = image.convert('RGB')
        # Resize for speed
        image = image.resize((150, 150))
        pixels = list(image.getdata())
        counts = Counter(pixels)
        common = counts.most_common(num_colors)
        return common
    except Exception as e:
        print(f"Error processing image: {e}")
        return []

try:
    colors = get_dominant_color('miles-myler-logo.png')
    print("Dominant colors (RGB):")
    for color, count in colors:
        print(f"rgb{color}")
        print(f"Hex: #{color[0]:02x}{color[1]:02x}{color[2]:02x}")
except Exception as e:
    print(f"Error: {e}")
