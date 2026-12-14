

def image_info(img):

    if ('image_id' not in img) or ('image_title' not in img):
        raise TypeError("Missing required keys in the image dictionary.")
    return f"'Image' {img['image_title']} has ID {img['image_id']}"


image = {'image_title': 'Sunset', 'image_id': 12345}
print(image_info(image))
image_2 = {'image_title': 'Mountain'}
try:
    print(image_info(image_2))
except TypeError as e:
    print(f"Error: {e}")
