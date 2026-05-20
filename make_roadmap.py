from PIL import Image, ImageDraw, ImageFont
import os

FONT_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD    = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

W = 620
BG   = (250, 250, 250)
CARD_W = 300
CARD_X = 30
ANN_X  = 345

def load(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

f_title_bold = load(FONT_BOLD,    15)
f_sub        = load(FONT_REGULAR, 11)
f_ann        = load(FONT_REGULAR, 11)
f_small      = load(FONT_REGULAR,  9)
f_header     = load(FONT_BOLD,    12)

CARDS = [
    # (title, sub, ann_line1, ann_line2, fill_rgb, text_rgb, sub_rgb, dashed)
    ("原則型技能設計",
     "邊界定義 · 不寫步驟 · 終止條件",
     "你說禁區",
     "AI 決定路徑",
     (196, 176, 228), (46, 26, 82), (74, 52, 122), False),

    ("自維護 Lens 系統",
     "compile-wop · 增量更新 · wop-modifier 觸發鏈",
     "系統能自己長",
     "不靠人工維護",
     (136, 196, 196), (22, 60, 60), (32, 80, 80), False),

    ("think-wop 深度探索",
     "10 數學空間模式 · 完整性保證 · 自問自答",
     "你只決定探索起點",
     "",
     (120, 188, 164), (18, 58, 44), (28, 76, 56), False),

    ("proxy-wop 任意任務代理",
     "lens + proxy-wop + taste-standards",
     "你只觸發與總結",
     "沒有設計 Agent，卻長出了 Agent",
     (72, 168, 112), (10, 44, 26), (22, 64, 40), False),

    ("品味標準提取",
     "principles-mining · 大腦 → 可執行邊界",
     "你成為礦源",
     "你的腦子變成規則",
     (240, 176, 168), (80, 24, 16), (100, 40, 32), False),

    ("任務層級感知",
     "Step -1 多任務分解 · 相位宣告 · sub-agent 移交",
     "你是任務選擇者",
     "",
     (236, 156, 140), (72, 20, 12), (92, 36, 28), False),

    # Predicted — dashed
    ("缺口自診與自薦",
     "執行歷史 → 主動識別未覆蓋 domain",
     "系統看到自己",
     "不會什麼",
     (248, 220, 200), (80, 48, 16), (100, 64, 28), True),

    ("意圖傳播",
     "你給方向，系統決定路徑、工具、能力建設",
     "換軸，無頂",
     "意志本身的位置",
     (228, 192, 72), (60, 40, 0), (76, 56, 8), False),
]

CARD_H   = 70
CARD_BIG = 80   # for cards with two-line annotation
GAP      = 22   # gap between cards (for arrow)
DIVIDER_GAP = 38

def card_height(i):
    _, _, a1, a2, *_ = CARDS[i]
    return CARD_BIG if (a2 and len(a2) > 0) else CARD_H

def draw_rounded_rect_dashed(draw, x, y, w, h, r, color, dash=6, gap=4):
    """Draw a dashed rounded rectangle outline."""
    # Approximate with short line segments
    # Top edge
    px = x + r
    while px < x + w - r:
        draw.line([(px, y), (min(px + dash, x + w - r), y)], fill=color, width=2)
        px += dash + gap
    # Bottom edge
    px = x + r
    while px < x + w - r:
        draw.line([(px, y + h), (min(px + dash, x + w - r), y + h)], fill=color, width=2)
        px += dash + gap
    # Left edge
    py = y + r
    while py < y + h - r:
        draw.line([(x, py), (x, min(py + dash, y + h - r))], fill=color, width=2)
        py += dash + gap
    # Right edge
    py = y + r
    while py < y + h - r:
        draw.line([(x + w, py), (x + w, min(py + dash, y + h - r))], fill=color, width=2)
        py += dash + gap

def rounded_rect(draw, x, y, w, h, r, fill):
    draw.rounded_rectangle([x, y, x+w, y+h], radius=r, fill=fill)

def darken(rgb, factor=0.72):
    return tuple(int(c * factor) for c in rgb)

# --- Calculate total height ---
y_positions = []
y = 40  # start after title
for i, card in enumerate(CARDS):
    y_positions.append(y)
    h = card_height(i)
    y += h + GAP
    if i == 5:  # after card 6 (index 5), add divider space
        y += DIVIDER_GAP

total_h = y + 20
img = Image.new("RGB", (W, total_h), BG)
draw = ImageDraw.Draw(img)

# Header
draw.text((CARD_X, 14), "WOP 奇異點 Roadmap", font=f_header, fill=(160, 160, 160))

# Draw each card
for i, (title, sub, ann1, ann2, fill, text_col, sub_col, dashed) in enumerate(CARDS):
    cy = y_positions[i]
    ch = card_height(i)

    if dashed:
        # Light fill + dashed border
        light_fill = tuple(min(255, c + 30) for c in fill)
        rounded_rect(draw, CARD_X, cy, CARD_W, ch, 11, light_fill)
        border_col = darken(fill, 0.8)
        draw_rounded_rect_dashed(draw, CARD_X, cy, CARD_W, ch, 11, border_col)
    else:
        rounded_rect(draw, CARD_X, cy, CARD_W, ch, 11, fill)

    # Title
    ty = cy + 16
    draw.text((CARD_X + CARD_W // 2, ty), title,
              font=f_title_bold, fill=text_col, anchor="mm")

    # Sub
    draw.text((CARD_X + CARD_W // 2, ty + 22), sub,
              font=f_sub, fill=sub_col, anchor="mm")

    # Annotation
    ax = ANN_X
    ay = cy + (ch // 2) - (12 if ann2 else 6)
    draw.text((ax, ay), ann1, font=f_ann, fill=(120, 120, 120))
    if ann2:
        draw.text((ax, ay + 15), ann2, font=f_ann, fill=(120, 120, 120))

    # Arrow down (except after last card, and at divider)
    if i < len(CARDS) - 1:
        arrow_top = cy + ch + 4
        arrow_bot = y_positions[i + 1] - 5

        # Dashed arrow after divider (before predicted section)
        is_dashed_arrow = (i == 5)
        mid_x = CARD_X + CARD_W // 2
        arrow_col = (180, 180, 180)

        if is_dashed_arrow:
            # Draw dashed line
            step = 4
            cur = arrow_top
            while cur < arrow_bot - step:
                draw.line([(mid_x, cur), (mid_x, min(cur + step, arrow_bot))],
                          fill=arrow_col, width=2)
                cur += step * 2
        else:
            draw.line([(mid_x, arrow_top), (mid_x, arrow_bot)],
                      fill=arrow_col, width=2)

        # Arrowhead
        draw.polygon([
            (mid_x, arrow_bot + 5),
            (mid_x - 5, arrow_bot - 2),
            (mid_x + 5, arrow_bot - 2),
        ], fill=arrow_col)

    # Divider after card index 5
    if i == 5:
        div_y = y_positions[i] + ch + GAP + 6
        div_col = (200, 200, 200)
        seg, gap_d = 5, 4
        px = CARD_X
        while px < CARD_X + CARD_W:
            draw.line([(px, div_y), (min(px + seg, CARD_X + CARD_W), div_y)],
                      fill=div_col, width=1)
            px += seg + gap_d
        draw.text((CARD_X + CARD_W + 8, div_y - 5),
                  "架構奇異點至此完整", font=f_small, fill=(180, 180, 180))
        px = CARD_X
        while px < CARD_X + CARD_W:
            draw.line([(px, div_y + 6), (min(px + seg, CARD_X + CARD_W), div_y + 6)],
                      fill=div_col, width=1)
            px += seg + gap_d

out = "/home/user/wop/wop-roadmap.png"
img.save(out, "PNG", dpi=(144, 144))
print(f"Saved: {out}  ({W}x{total_h})")
