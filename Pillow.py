from PIL import Image

image = Image.open("monro.jpg")
red, green, blue = image.split()

cropped_left = red.crop(box = (50, 0, 696, 522))
cropped_right = red.crop(box = (25, 0, 671, 522))

red = Image.blend(cropped_left, cropped_right, 0.2)

cropped_left = blue.crop(box = (25, 0, 671, 522))
cropped_right = blue.crop(box = (50, 0, 696, 522))

blue = Image.blend(cropped_left, cropped_right, 0.8)

green = green.crop(box = (25, 0, 671, 522))

final_picture = Image.merge("RGB", (red, blue, green))
final_picture.save('final_picture.jpg')

final_picture.thumbnail((80, 80))
final_picture.save('avatar.jpg')