"""Google Play の機能グラフィック（1024x500、24bit PNG・アルファなし）を作る。

文言は下の定数で持つ。鍵の図柄は `docs/store/images/play_store_icon_512.png`（紺地・金の鍵）から、
地色との差で切り出して流用する（図柄の原本を増やさない）。背景は紺（アプリアイコンの地色 #1E3A5F 前後）の
ゆるい斜めグラデーション。機種名や「対応」の断言は入れない（掲載文 docs/store/STORE_LISTING.md と揃える）。

使い方（リポジトリのルートで実行する。Pillow が必要）:

    python scripts/make-feature-graphic.py
    python scripts/make-feature-graphic.py --font <フォントファイル> --out <出力先>

フォントは同梱せず、既定は Windows 標準の Noto Sans JP（可変フォント。無ければエラーで止まる）。
"""

import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ICON = "docs/store/images/play_store_icon_512.png"
OUT = "docs/store/images/play_feature_graphic_1024x500.png"
DEFAULT_FONT = "C:/Windows/Fonts/NotoSansJP-VF.ttf"
SIZE = (1024, 500)
BG_FROM = (36, 70, 116)
BG_TO = (30, 58, 95)
ICON_BG = (30, 58, 95)
GOLD = (201, 154, 70)
WHITE = (255, 255, 255)
SOFT_WHITE = (205, 215, 230)
LEFT = 90
TEXT_MAX_X = 720  # 鍵の図柄（右側）に掛からない右端

TITLE = "Sesami Wear"
SUB_LINES = ["手首のウォッチやホーム画面から、", "アプリを開かずにSesameを施錠・解錠"]
NOTE = "Bluetoothとインターネットを自動で切り替え"


def font(path, size, weight):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([weight])
    except (OSError, AttributeError) as e:
        print(f"警告: 太さを指定できませんでした（{type(e).__name__}）", file=sys.stderr)
    return f


def background():
    bg = Image.new("RGB", SIZE)
    px = bg.load()
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            t = min(1.0, x * 0.6 / SIZE[0] + y * 0.4 / SIZE[1])
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(BG_FROM, BG_TO))
    return bg


def lock_layer(width):
    icon = Image.open(ICON).convert("RGB")
    mask = Image.new("L", icon.size)
    ip, mp = icon.load(), mask.load()
    for y in range(icon.size[1]):
        for x in range(icon.size[0]):
            r, _, b = ip[x, y]
            mp[x, y] = max(0, min(255, round((r - b - (ICON_BG[0] - ICON_BG[2])) * 255 / 120)))
    box = mask.getbbox()
    mask = mask.crop(box)
    h = round(mask.size[1] * width / mask.size[0])
    return mask.resize((width, h), Image.LANCZOS)


def draw_text_fit(d, xy, text, f, fill):
    w = d.textlength(text, font=f)
    if xy[0] + w > TEXT_MAX_X:
        sys.exit(f"文字が右端を超えます: {text}（{xy[0] + w:.0f} > {TEXT_MAX_X}）")
    d.text(xy, text, font=f, fill=fill)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", default=DEFAULT_FONT)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    if not os.path.isfile(a.font):
        sys.exit(f"フォントが見つかりません: {a.font}（--font で指定してください）")
    img = background()
    d = ImageDraw.Draw(img)
    draw_text_fit(d, (LEFT, 72), TITLE, font(a.font, 96, 700), WHITE)
    d.rectangle([LEFT, 215, LEFT + 120, 219], fill=GOLD)
    sub = font(a.font, 33, 600)
    for i, line in enumerate(SUB_LINES):
        draw_text_fit(d, (LEFT, 240 + i * 48), line, sub, GOLD)
    draw_text_fit(d, (LEFT, 370), NOTE, font(a.font, 29, 400), SOFT_WHITE)
    mask = lock_layer(190)
    img.paste(Image.new("RGB", mask.size, GOLD), (780, (SIZE[1] - mask.size[1]) // 2 + 10), mask)
    img.save(a.out, format="PNG")
    print(f"保存しました: {a.out} {img.size} {img.mode}")


if __name__ == "__main__":
    main()
