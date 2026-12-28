from PIL import Image, ImageOps, ImageEnhance, ImageFilter

# Darkest to lightest
ASCII_CHARS = "@%#*+=-:. "

def image_to_ascii(image_path, new_width=40):

    # 1. Open image
    img = Image.open(image_path)

    # 2. Resize while maintaining aspect ratio
    width, height = img.size
    aspect_ratio = height / width

    new_height = int(aspect_ratio * new_width * 0.45)
    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # 3. Convert to grayscale
    img = ImageOps.grayscale(img)

    # 4. Improve contrast
    img = ImageOps.autocontrast(img)
    img = ImageEnhance.Contrast(img).enhance(1.5)

    # 5. Sharpen image
    img = img.filter(
        ImageFilter.UnsharpMask(radius=1, percent=150, threshold=3)
    )

    # 6. Convert pixels into ASCII characters
    pixels = img.getdata()

    chars = "".join(
        ASCII_CHARS[pixel * (len(ASCII_CHARS) - 1) // 255]
        for pixel in pixels
    )

    # 7. Split into lines
    ascii_art = "\n".join(
        chars[i:i + new_width]
        for i in range(0, len(chars), new_width)
    )

    return ascii_art