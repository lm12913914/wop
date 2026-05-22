from PIL import Image, ImageDraw, ImageFont

FONT_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD    = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

W      = 700
BG     = (250, 250, 250)
CARD_W = 300
CARD_X = 30
ANN_X  = 348

def load(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

f_title  = load(FONT_BOLD,    15)
f_sub    = load(FONT_REGULAR, 11)
f_role   = load(FONT_REGULAR, 11)
f_sop    = load(FONT_REGULAR, 10)
f_small  = load(FONT_REGULAR,  9)
f_header = load(FONT_BOLD,    13)

# title, sub, user_role, sop_note, fill, text_col, sub_col, dashed
CARDS = [
    ("約束型 Skill",
     "邊界定義取代步驟規格",
     "你劃禁區，agent 找路",
     "〔SOP步：動作指令；WOP步：禁區地圖〕",
     (196, 176, 228), (46, 26, 82),  (74,  52, 122),  False),

    ("Principles 庫 + Lens",
     "設計標準系統化，洞見 compile 透鏡",
     "你建立判斷框架",
     "〔SOP庫：操作手冊；Lens：原則 compile 結果〕",
     (136, 196, 196), (22, 60, 60),  (32,  80,  80),  False),

    ("品味沉澱",
     "你的判斷例子 → 可複用邊界規則",
     "你成為礦源",
     "〔SOP規則：事先寫定；WOP規則：從你話裡提煉〕",
     (240, 176, 168), (80, 24, 16),  (100, 40,  32),  False),

    ("統一路由",
     "Proxy-wop 強制入口，品味自動套用",
     "你只給任務",
     "〔SOP agent：自動化流程；proxy：品味過濾器〕",
     (72,  168, 112), (10, 44, 26),  (22,  64,  40),  False),

    ("假說確認",
     "Agent 提命題，你校準；失效有診斷路徑",
     "你對焦假說",
     "〔SOP確認：核對清單；oracle：結構假說校準〕",
     (120, 188, 164), (18, 58, 44),  (28,  76,  56),  False),

    # Predicted — dashed border
    ("意志即入口",
     "你決定做什麼，系統決定怎麼做",
     "oracle floor 永在",
     "〔SOP終點：user 退出；WOP：意志是最後輸入〕",
     (228, 192, 72),  (60, 40,  0),  (76,  56,   8),  True),
]

CH      = 84    # card height (all same — two-line annotation)
GAP     = 22    # space between cards (arrow lives here)
DIV_GAP = 40    # extra space for the dashed divider section

DIVIDER_AFTER = 4   # draw divider after card at this index


def draw_dashed_rect(draw, x, y, w, h, r, color, dash=6, sp=4):
    step = dash + sp
    for px in range(x + r, x + w - r, step):
        seg_end = min(px + dash, x + w - r)
        draw.line([(px, y),     (seg_end, y)],     fill=color, width=2)
        draw.line([(px, y + h), (seg_end, y + h)], fill=color, width=2)
    for py in range(y + r, y + h - r, step):
        seg_end = min(py + dash, y + h - r)
        draw.line([(x,     py), (x,     seg_end)], fill=color, width=2)
        draw.line([(x + w, py), (x + w, seg_end)], fill=color, width=2)


def rrect(draw, x, y, w, h, r, fill):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill)


def darken(rgb, f=0.72):
    return tuple(int(c * f) for c in rgb)


# ── layout ──────────────────────────────────────────────────────────────────
ys = []
y = 46
for i in range(len(CARDS)):
    ys.append(y)
    y += CH + GAP
    if i == DIVIDER_AFTER:
        y += DIV_GAP

total_h = y + 20
img  = Image.new("RGB", (W, total_h), BG)
draw = ImageDraw.Draw(img)

# header
draw.text((CARD_X, 14), "WOP 架構發展史", font=f_header, fill=(140, 140, 140))
draw.text((CARD_X + 115, 16), "（按結構必要性排列）", font=f_small, fill=(190, 190, 190))

# ── cards ───────────────────────────────────────────────────────────────────
for i, (title, sub, role, sop, fill, tc, sc, dashed) in enumerate(CARDS):
    cy = ys[i]
    cx = CARD_X + CARD_W // 2

    # card body
    if dashed:
        lighter = tuple(min(255, c + 32) for c in fill)
        rrect(draw, CARD_X, cy, CARD_W, CH, 11, lighter)
        draw_dashed_rect(draw, CARD_X, cy, CARD_W, CH, 11, darken(fill, 0.78))
    else:
        rrect(draw, CARD_X, cy, CARD_W, CH, 11, fill)

    draw.text((cx, cy + 23), title, font=f_title, fill=tc, anchor="mm")
    draw.text((cx, cy + 48), sub,   font=f_sub,   fill=sc, anchor="mm")

    # right annotation: user role (bolder) + SOP note (muted)
    ax = ANN_X
    ay = cy + CH // 2 - 14
    draw.text((ax, ay),      role, font=f_role, fill=(60, 60, 60))
    draw.text((ax, ay + 18), sop,  font=f_sop,  fill=(165, 148, 120))

    # ── arrow ──
    if i < len(CARDS) - 1:
        a_top = cy + CH + 4
        a_bot = ys[i + 1] - 5
        mx    = CARD_X + CARD_W // 2
        ac    = (185, 185, 185)

        if i == DIVIDER_AFTER:          # dashed arrow into predicted zone
            cur = a_top
            while cur < a_bot - 4:
                draw.line([(mx, cur), (mx, min(cur + 4, a_bot))], fill=ac, width=2)
                cur += 8
        else:
            draw.line([(mx, a_top), (mx, a_bot)], fill=ac, width=2)

        draw.polygon([(mx, a_bot + 5), (mx - 5, a_bot - 2), (mx + 5, a_bot - 2)], fill=ac)

    # ── divider after DIVIDER_AFTER ──
    if i == DIVIDER_AFTER:
        dy  = ys[i] + CH + GAP + 7
        dc  = (205, 205, 205)
        s, g = 5, 4
        for line_y in (dy, dy + 7):
            px = CARD_X
            while px < CARD_X + CARD_W:
                end = min(px + s, CARD_X + CARD_W)
                draw.line([(px, line_y), (end, line_y)], fill=dc, width=1)
                px += s + g
        draw.text((CARD_X + CARD_W + 10, dy),
                  "↓ 預測下一步", font=f_small, fill=(185, 185, 185))

# ── save ────────────────────────────────────────────────────────────────────
out = "/home/user/wop/wop-history.png"
img.save(out, "PNG", dpi=(144, 144))
print(f"Saved: {out}  ({W}x{total_h})")
