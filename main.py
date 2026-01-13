from PIL import Image
import os

folder_path = r'C:\Users\amin stors\Desktop\test6'

target_size = (256, 256)

if not os.path.exists(folder_path):
    print('Мындай папка жок')


image_choice = ('.png', '.jpg', '.jpeg', '.svg', '.bmp')
files = [i for i in os.listdir(folder_path) if i.lower().endswith(image_choice)]
files.sort()

for index, file in enumerate(files, start=1):
    ext = os.path.splitext(file)[1]
    new_name = f'img{index}{ext}'
    old_path = os.path.join(folder_path, file)
    new_path = os.path.join(folder_path, new_name)

    try:
        with Image.open(old_path) as img:
            img = img.resize(target_size, Image.Resampling.LANCZOS)
            img.save(new_path)

        if old_path != new_path:
            os.remove(old_path)

        print('Озгорулду')

    except Exception as e:
        print('Ошибка')

print('Код иштеп бутту')


