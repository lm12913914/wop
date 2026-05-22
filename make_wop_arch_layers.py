from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"

W  = 720
BG = (248, 248, 248)
LX = 50       # layer left x
LW = 385      # layer width
LH = 68       # layer height
AX = LX + LW + 18  # right annotation x
GAP = 3       # gap between layers

def load(size):
    try:    return ImageFont.truetype(FONT, size)
    except: return ImageFont.load_default()

fb = load(14); fs = load(10); fa = load(11); fh = load(13); fn = load(9)

# Bottom layer (L1) → index 0;  top layer (L6 predicted) → index 5
LAYERS = [
    ("約束型 Skill",       "邊界定義取代步驟規格",           "你劃禁區",      (196,176,228),(46,26,82), (74,52,122), False),
    ("Principles + Lens","設計標準系統化，compile 透鏡",   "你建立判斷框架",(136,196,196),(22,60,60), (32,80,80),  False),
    ("品味沉澱",           "你的判斷例子 → 可複用邊界規則", "你成為礦源",   (240,176,168),(80,24,16), (100,40,32), False),
    ("統一路由",           "Proxy-wop 強制入口，品味套用",  "你只給任務",   (72, 168,112),(10,44,26), (22,64,40),  False),
    ("假說確認",           "Agent 提命題，你校準",          "你對焦假說",   (120,188,164),(18,58,44), (28,76,56),  False),
    ("意志即入口",         "你決定做什麼，系統決定怎麼做",  "你只輸入意志", (228,192,72), (60,40,0),  (76,56,8),   True),
]
N = len(LAYERS)

HEADER_H = 48
ORACLE_H = 42   # height of oracle region above layers

# ── y positions ─────────────────────────────────────────────
# Image top → bottom: oracle region, L6 (predicted), divider, L5..L1
ys = {}
y = HEADER_H + ORACLE_H

ys[5] = y                   # predicted layer
y += LH + GAP + 22          # extra: divider gap

for i in range(4, -1, -1):  # L5(idx4) down to L1(idx0)
    ys[i] = y
    y += LH + GAP

total_h = y + 18
img  = Image.new("RGB", (W, total_h), BG)
draw = ImageDraw.Draw(img)

# ── helpers ──────────────────────────────────────────────────
def rrect(x, y, w, h, r, fill):
    draw.rounded_rectangle([x, y, x+w, y+h], radius=r, fill=fill)

def darken(rgb, f=0.72):
    return tuple(int(c*f) for c in rgb)

def dashed_h(x1, x2, yy, col, d=5, sp=4, lw=1):
    px = x1
    while px < x2:
        draw.line([(px, yy), (min(px+d, x2), yy)], fill=col, width=lw)
        px += d + sp

def dashed_rect(x, y, w, h, r, col, d=6, sp=4):
    for px in range(x+r, x+w-r, d+sp):
        e = min(px+d, x+w-r)
        draw.line([(px,y),(e,y)], fill=col, width=2)
        draw.line([(px,y+h),(e,y+h)], fill=col, width=2)
    for py in range(y+r, y+h-r, d+sp):
        e = min(py+d, y+h-r)
        draw.line([(x,py),(x,e)], fill=col, width=2)
        draw.line([(x+w,py),(x+w,e)], fill=col, width=2)

# ── header ───────────────────────────────────────────────────
draw.text((LX, 12), "WOP 架構層次圖", font=fh, fill=(130,130,130))
draw.text((LX+116, 14), "每層永遠同時活著，不取代前層", font=fn, fill=(178,178,178))

# ── oracle floor ─────────────────────────────────────────────
oy = HEADER_H + 14
oc = (170,170,170)
dashed_h(LX, LX+LW, oy,   oc, d=6, sp=4, lw=2)
dashed_h(LX, LX+LW, oy+6, oc, d=6, sp=4, lw=1)
draw.text((LX+LW+8, oy), "oracle floor（永在）", font=fn, fill=(175,175,175))

# user intent arrow (above oracle)
draw.text((LX + LW//2 - 34, HEADER_H - 2), "你的意圖  ↓", font=fs, fill=(85,85,85))

# ── divider (predicted ↔ real) ────────────────────────────────
div_y = ys[4] - 13
dc = (200,200,200)
dashed_h(LX, LX+LW, div_y,   dc, d=5, sp=4)
dashed_h(LX, LX+LW, div_y+6, dc, d=5, sp=4)
draw.text((LX+LW+8, div_y+1), "↓ 預測下一步", font=fn, fill=(185,185,185))

# ── draw layers ──────────────────────────────────────────────
for i, (name, sub, role, fill, tc, sc, dashed) in enumerate(LAYERS):
    cy = ys[i]
    cx = LX + LW // 2

    if dashed:
        rrect(LX, cy, LW, LH, 8, tuple(min(255,c+30) for c in fill))
        dashed_rect(LX, cy, LW, LH, 8, darken(fill, 0.78))
    else:
        rrect(LX, cy, LW, LH, 8, fill)

    # layer number (bottom-left, faint)
    nc = tuple(min(255,c+100) for c in darken(fill,0.5))
    draw.text((LX+7, cy+LH-14), f"L{i+1}", font=fn, fill=nc)

    # name + sub
    draw.text((cx, cy+20), name, font=fb, fill=tc, anchor="mm")
    draw.text((cx, cy+43), sub,  font=fs, fill=sc, anchor="mm")

    # right: user role
    draw.text((AX, cy + LH//2 - 6), role, font=fa, fill=(48,48,48))

    # current interaction marker (solid layer only, topmost = L5 idx4)
    if i == 4:
        draw.text((AX + 70, cy + LH//2 - 6), "← 現在在這裡", font=fn, fill=(140,140,140))

# ── left bracket "全部同時運作" ──────────────────────────────
bx     = 30
b_top  = ys[4]          # top of L5 (假說確認)
b_bot  = ys[0] + LH     # bottom of L1 (約束型 Skill)
bc     = (148,148,148)

draw.line([(bx, b_top),(bx, b_bot)], fill=bc, width=2)
draw.line([(bx, b_top),(bx+5, b_top)], fill=bc, width=2)
draw.line([(bx, b_bot),(bx+5, b_bot)], fill=bc, width=2)

# vertical label (6 chars stacked)
chars  = ["全","部","同","時","運","作"]
span   = b_bot - b_top
step   = span // len(chars)
for k, ch in enumerate(chars):
    draw.text((6, b_top + k*step + (step-10)//2), ch, font=fn, fill=(152,152,152))

# ── save ─────────────────────────────────────────────────────
out = "/home/user/wop/wop-arch-layers.png"
img.save(out, "PNG", dpi=(144,144))
print(f"Saved: {out}  ({W}x{total_h})")
