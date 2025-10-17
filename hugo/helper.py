from PIL import Image
import os

def add_padding(input_path, output_path, padding_top=0, padding_bottom=0, padding_left=0, padding_right=0):
    # open image
    img = Image.open(input_path).convert("RGBA")
    
    # get image size
    width, height = img.size
    
    # calculate new size of image
    new_width = width + padding_left + padding_right
    new_height = height + padding_top + padding_bottom

    # create a new transparent image with the new size
    new_img = Image.new("RGBA", (new_width, new_height), (0, 0, 0, 0))

    # paste original image onto new image at position (padding_left, padding_top)
    new_img.paste(img, (padding_left, padding_top))

    # save image
    new_img.save(output_path)
    print(f"The image saved ：{output_path}")


def resize_image_proportionally(input_path, output_path, max_width=None, max_height=None):
    # Open the image and convert it to RGBA mode
    img = Image.open(input_path).convert("RGBA")
    original_width, original_height = img.size

    # Calculate the width and height scaling ratios based on the max dimensions
    width_ratio = max_width / original_width if max_width else None
    height_ratio = max_height / original_height if max_height else None

    # Choose the smaller ratio to maintain aspect ratio without exceeding limits
    if width_ratio and height_ratio:
        scale_ratio = min(width_ratio, height_ratio)
    elif width_ratio:
        scale_ratio = width_ratio
    elif height_ratio:
        scale_ratio = height_ratio
    else:
        raise ValueError("You must provide at least max_width or max_height.")

    # Calculate the new dimensions
    new_width = int(original_width * scale_ratio)
    new_height = int(original_height * scale_ratio)

    # Resize the image using high-quality downsampling
    resized_img = img.resize((new_width, new_height), Image.LANCZOS)

    # Save the resized image to the specified output path
    resized_img.save(output_path)
    print(f"Image resized and saved to: {output_path}")


#====================================================

# reize image proportionally with max width and height
resize_image_proportionally(
    input_path="D:\\Python_Project\\diagrams\\hugo\\icon\\markdown-208x128.png", 
    output_path="D:\\Python_Project\\diagrams\\hugo\\icon\\markdown-208x128-resized.png", 
    max_width=400, 
    max_height=400)


# add padding with individual settings for top, bottom, left, right
add_padding(
    input_path="D:\\Python_Project\\diagrams\\hugo\\icon\\markdown-208x128-resized.png", 
    output_path="D:\\Python_Project\\diagrams\\hugo\\icon\\markdown-padding.png",
    padding_top=0,
    padding_bottom=0,
    padding_left=0,
    padding_right=20
)







