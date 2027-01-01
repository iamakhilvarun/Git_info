from PIL import Image, ImageOps, ImageEnhance, ImageFilter

ASCII_CHARS = "@%#*+=-:. "

def image_to_ascii(image_path, new_width=40):

    img = Image.open(image_path)

    width, height = img.size
    aspect_ratio = height / width

    new_height = int(aspect_ratio * new_width * 0.45)
    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Convert to grayscale
    img = ImageOps.grayscale(img)

    # Improve contrast
    img = ImageOps.autocontrast(img)
    img = ImageEnhance.Contrast(img).enhance(1.5)

    # Sharpen image
    img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=150, threshold=3))

    # Colorize after processing
    color_img = ImageOps.colorize(
        img,
        black="#000000",
        white="#00FF41"
    )

    # Convert grayscale pixels into ASCII characters
    pixels = img.getdata()

    chars = "".join(
        ASCII_CHARS[pixel * (len(ASCII_CHARS) - 1) // 255]
        for pixel in pixels
    )

    ascii_art = "\n".join(
        chars[i:i + new_width]
        for i in range(0, len(chars), new_width)
    )

    return ascii_art