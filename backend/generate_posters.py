from PIL import Image, ImageDraw, ImageFont
import os
import random

POSTERS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posters')

MOVIES = [
    ("A001", "肖申克的救赎", (44, 62, 80)),
    ("A002", "教父", (80, 44, 44)),
    ("A003", "霸王别姬", (139, 69, 19)),
    ("B001", "阿甘正传", (34, 139, 34)),
    ("B002", "泰坦尼克号", (70, 130, 180)),
    ("B003", "美丽人生", (218, 165, 32)),
    ("C001", "这个杀手不太冷", (105, 105, 105)),
    ("C002", "千与千寻", (255, 140, 0)),
    ("C003", "盗梦空间", (25, 25, 112)),
    ("D001", "星际穿越", (0, 0, 50)),
    ("D002", "无间道", (50, 50, 50)),
    ("D003", "海上钢琴师", (0, 80, 120)),
    ("E001", "辛德勒的名单", (100, 100, 100)),
    ("E002", "楚门的世界", (30, 144, 255)),
    ("E003", "让子弹飞", (160, 0, 0)),
    ("F001", "蝙蝠侠", (20, 20, 20)),
    ("F002", "忠犬八公", (188, 143, 143)),
    ("F003", "狮子王", (255, 165, 0)),
]

WIDTH, HEIGHT = 400, 600


def create_poster(code, title, bg_color):
    img = Image.new('RGB', (WIDTH, HEIGHT), bg_color)
    draw = ImageDraw.Draw(img)

    for i in range(10):
        offset = i * 20
        alpha = 20 - i * 2
        draw.rectangle([offset, offset, WIDTH - offset, HEIGHT - offset],
                       outline=(min(255, bg_color[0] + alpha * 5),
                                min(255, bg_color[1] + alpha * 5),
                                min(255, bg_color[2] + alpha * 5)))

    font_size = 36
    try:
        font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc", font_size)
        except:
            font = ImageFont.load_default()

    title_bbox = draw.textbbox((0, 0), title, font=font)
    title_w = title_bbox[2] - title_bbox[0]
    draw.text(((WIDTH - title_w) / 2, HEIGHT / 2 - 50), title, fill='white', font=font)

    code_font_size = 24
    try:
        code_font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", code_font_size)
    except:
        code_font = font

    code_bbox = draw.textbbox((0, 0), code, font=code_font)
    code_w = code_bbox[2] - code_bbox[0]
    draw.text(((WIDTH - code_w) / 2, HEIGHT / 2 + 30), code, fill=(200, 200, 200), font=code_font)

    small_font_size = 14
    try:
        small_font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", small_font_size)
    except:
        small_font = font

    tag = "经典电影"
    tag_bbox = draw.textbbox((0, 0), tag, font=small_font)
    tag_w = tag_bbox[2] - tag_bbox[0]
    draw.text(((WIDTH - tag_w) / 2, HEIGHT - 50), tag, fill=(180, 180, 180), font=small_font)

    filepath = os.path.join(POSTERS_DIR, f"{code}.jpg")
    img.save(filepath, 'JPEG', quality=90)
    print(f"Created: {code}.jpg")


def create_default_poster():
    img = Image.new('RGB', (WIDTH, HEIGHT), (45, 45, 45))
    draw = ImageDraw.Draw(img)

    for i in range(10):
        offset = i * 20
        alpha = 20 - i * 2
        draw.rectangle([offset, offset, WIDTH - offset, HEIGHT - offset],
                       outline=(min(255, 45 + alpha * 5),
                                min(255, 45 + alpha * 5),
                                min(255, 45 + alpha * 5)))

    font_size = 36
    try:
        font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
    except:
        font = ImageFont.load_default()

    text = "未知影片"
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_w = text_bbox[2] - text_bbox[0]
    draw.text(((WIDTH - text_w) / 2, HEIGHT / 2 - 30), text, fill='white', font=font)

    filepath = os.path.join(POSTERS_DIR, "default.jpg")
    img.save(filepath, 'JPEG', quality=90)
    print("Created: default.jpg")


if __name__ == '__main__':
    os.makedirs(POSTERS_DIR, exist_ok=True)
    for code, title, color in MOVIES:
        create_poster(code, title, color)
    create_default_poster()
    print("All posters created!")
