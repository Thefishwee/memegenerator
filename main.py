from PIL import Image, ImageDraw, ImageFont

print('Генератор мемов запущен!')
top_text = input('Введите верхний текст: ')
bottom_text = input('Введите нижний текст: ')
print(top_text, bottom_text)
print('Список картинок:')
print('1. Кот в ресторане')
print('2. Кот в очках')
image_number = int(input('Выберите номер картинки: '))

if image_number == 1:
    image_file = 'Кот в ресторане.png'
elif image_number == 2:
    image_file = 'Кот в очках.png'
else:
    print('Неверный номер картинки!')
    exit()

try:
    image = Image.open(image_file)
except FileNotFoundError:
    print(f'Файл {image_file} не найден!')
    exit()

draw = ImageDraw.Draw(image)
width, height = image.size

# Попробуем использовать системный шрифт, если arial.ttf недоступен
try:
    font = ImageFont.truetype('arial.ttf', size=70)
except OSError:
    try:
        # Альтернативные шрифты для Linux
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', size=70)
    except OSError:
        # Используем стандартный шрифт
        font = ImageFont.load_default()

# Получаем размеры верхнего текста
bbox = draw.textbbox((0, 0), top_text, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]

# Рисуем верхний текст по центру вверху
x = (width - text_width) / 2
y = 10
draw.text((x, y), top_text, font=font, fill='white', stroke_width=2, stroke_fill='black')

# Получаем размеры нижнего текста
bbox_bottom = draw.textbbox((0, 0), bottom_text, font=font)
bottom_text_width = bbox_bottom[2] - bbox_bottom[0]
bottom_text_height = bbox_bottom[3] - bbox_bottom[1]

# Рисуем нижний текст по центру внизу
x_bottom = (width - bottom_text_width) / 2
y_bottom = height - bottom_text_height - 10
draw.text((x_bottom, y_bottom), bottom_text, font=font, fill='white', stroke_width=2, stroke_fill='black')

# Сохраняем результат
image.save('new_meme.jpg')
print('Мем сохранен как new_meme.jpg!')