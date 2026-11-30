"""
图片验证码生成工具
生成带旋转字符、干扰曲线、干扰点的高复杂度验证码图片
"""
import math
import random
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont


# 验证码字符集：大小写字母 + 数字，去掉容易混淆的 O/o/0、l/I/1 等
CHAR_LIST = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz23456789"

# 字体候选路径
_FONT_PATHS = [
    "C:/Windows/Fonts/arial.ttf",
    "C:/Windows/Fonts/Arial.ttf",
    "C:/Windows/Fonts/simhei.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def random_code(length=5):
    """生成 length 位随机字符串"""
    return "".join(random.choices(CHAR_LIST, k=length))


def random_color(min_val=0, max_val=255):
    """生成随机颜色"""
    return (
        random.randint(min_val, max_val),
        random.randint(min_val, max_val),
        random.randint(min_val, max_val),
    )


def _load_font(size):
    """加载字体，失败则用默认字体"""
    for fp in _FONT_PATHS:
        try:
            return ImageFont.truetype(fp, size=size)
        except (IOError, OSError):
            continue
    return ImageFont.load_default()


def generate_captcha(width=160, height=60, length=5):
    """
    生成验证码图片
    返回: (PIL.Image.Image, 验证码字符串)
    """
    # 背景：浅色随机
    img = Image.new("RGB", (width, height), random_color(235, 255))
    draw = ImageDraw.Draw(img)

    # ========== 1. 背景正弦干扰曲线 ==========
    for _ in range(3):
        amplitude = random.randint(4, 12)
        period = random.randint(25, 70)
        phase = random.uniform(0, 2 * math.pi)
        y0 = random.randint(8, height - 8)
        points = [
            (x, int(y0 + amplitude * math.sin(x / period * 2 * math.pi + phase)))
            for x in range(0, width, 2)
        ]
        draw.line(points, fill=random_color(140, 200), width=1)

    # ========== 2. 字符（逐个随机旋转、随机字号、随机颜色） ==========
    code = random_code(length)
    step = width // (length + 1)

    for i, ch in enumerate(code):
        font_size = random.randint(30, 38)
        font = _load_font(font_size)

        # 单独画在一个透明图层上，方便旋转
        layer = Image.new("RGBA", (step + 16, height + 24), (0, 0, 0, 0))
        layer_draw = ImageDraw.Draw(layer)
        bbox = layer_draw.textbbox((0, 0), ch, font=font)
        cw = bbox[2] - bbox[0]
        chh = bbox[3] - bbox[1]
        tx = (layer.width - cw) / 2 - bbox[0]
        ty = (layer.height - chh) / 2 - bbox[1]
        layer_draw.text((tx, ty), ch, font=font, fill=(*random_color(10, 90), 255))

        # 随机旋转 -30 ~ 30 度
        angle = random.uniform(-30, 30)
        layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)

        paste_x = int(3 + i * step + random.randint(-2, 2))
        paste_y = random.randint(-6, 8)
        img.paste(layer, (paste_x, paste_y), layer)

    # ========== 3. 前景干扰直线（穿过文字） ==========
    for _ in range(2):
        draw.line(
            [
                (random.randint(0, width // 3), random.randint(0, height)),
                (random.randint(width * 2 // 3, width), random.randint(0, height)),
            ],
            fill=random_color(80, 160),
            width=2,
        )

    # ========== 4. 干扰点 ==========
    for _ in range(70):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        draw.point((x, y), fill=random_color(120, 210))

    return img, code


def image_to_bytes(img, fmt="PNG"):
    """把 PIL Image 转成二进制 bytes，方便 HttpResponse 直接返回"""
    buf = BytesIO()
    img.save(buf, format=fmt)
    return buf.getvalue()
