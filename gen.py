"""Render entry.png (1024x640) for news-image-20261125, numbers variant.

Build-time only (Pillow). 50 stories, 10 regions. Every headline is
measured before drawing; the script raises if any text would be cut.
Run: python3 gen.py  ->  entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
HERE = os.path.dirname(os.path.abspath(__file__))

INK = (17, 17, 17)
PAPER = (246, 241, 231)
CARD = (255, 255, 255)
RED = (179, 32, 44)
BLUE = (29, 78, 216)
TEAL = (13, 110, 99)
GREY = (90, 86, 78)
LINE = (200, 192, 176)
CHIP_BG = (17, 17, 17)
GOLD = (146, 96, 0)


def font(name, size):
    paths = {
        "bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "reg": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    }
    try:
        return ImageFont.truetype(paths[name], size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill, spacing=3):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


HEROES = [
    {
        "num": "20%",
        "color": RED,
        "cat": "TRADE",
        "region": "UNITED STATES",
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
        "sub": "China faces 20% as the US targets excess factory capacity.",
        "why": "The duties revive Washington's tariff agenda after the Supreme "
               "Court struck down earlier levies, and they push the US and China "
               "toward a clash before their truce ends on January 10.",
    },
    {
        "num": "-6.16%",
        "color": RED,
        "cat": "MARKETS",
        "region": "SOUTH KOREA",
        "head": "AI CHIP SELLOFF SWEEPS ASIA",
        "sub": "Kospi falls to 4,697.51; Samsung -9.87%, SK Hynix -11.05%.",
        "why": "The rout shows how fast the AI boom can reverse, wiping billions "
               "from chip giants in one session and dragging Tokyo and Taipei "
               "down with Seoul.",
    },
    {
        "num": "1ST",
        "color": BLUE,
        "cat": "SPACE",
        "region": "CHINA / PAKISTAN",
        "head": "PAKISTAN'S FIRST ASTRONAUT REACHES TIANGONG",
        "sub": "Shenzhou-24 carries Muhammad Zeeshan Ali into orbit.",
        "why": "Ali is the first foreigner aboard China's space station, turning "
               "Tiangong into an international outpost and marking a milestone "
               "for Pakistan's space programme.",
    },
]

# (badge, headline <= ~44 chars, region code) -- 47 rows.
ROWS = [
    ("15%", "EU faces 15% tariff under new US plan", "EU"),
    ("20%", "Vietnam faces 20% rate pending talks", "SEA"),
    ("15%", "Japan tariff capped at 15% in US deal", "JP"),
    ("17%", "India tariff capped at 17% if deal struck", "SA"),
    ("25%", "India rate rises to 25% if no deal agreed", "SA"),
    ("15%", "South Korea tariff capped at 15%", "KR"),
    ("15%", "Taiwan tariff capped at 15%", "TW"),
    ("19%", "Malaysia tariff capped at 19%", "SEA"),
    ("10%", "Brazil aircraft face new 10% US tariff", "BR"),
    ("$30bn", "Chinese imports exempt from new duties", "CN"),
    ("JAN 10", "US-China tariff truce expires Jan 10", "US"),
    ("8 MO", "Section 301 probe ran eight months", "US"),
    ("14", "Fourteen partners hit by tariff plan", "US"),
    ("16", "Sixteen partners probed by USTR", "US"),
    ("45%", "Some China goods face 45% total rate", "CN"),
    ("JAN 25", "Tariff hearings planned for Jan 25", "US"),
    ("DEC 30", "Brazil tariff comments due Dec 30", "BR"),
    ("JAN 14", "Brazil tariff hearing set Jan 14", "BR"),
    ("-2.78%", "Nikkei falls 2.78% to 57,011.62", "JP"),
    ("-14.8%", "SoftBank plunges 14.8% in Tokyo", "JP"),
    ("-12.9%", "Advantest drops 12.9% on chip rout", "JP"),
    ("-10.9%", "Tokyo Electron falls 10.9%", "JP"),
    ("-14.2%", "Kioxia memory shares fall 14.2%", "JP"),
    ("-6.28%", "TSMC slides 6.28% as Taiex tumbles", "TW"),
    ("+1%", "Hang Seng rises 1%, Asia's outlier", "CN"),
    ("-1.48%", "Nasdaq falls 1.48% to 23,733.54", "US"),
    ("-11.05%", "SK Hynix dives 11.05% in Seoul", "KR"),
    ("1", "Abrego Garcia flies to Spain to self-deport", "US"),
    ("08:18", "Shenzhou-24 lifts off at 08:18 Beijing", "CN"),
    ("11:56", "Shenzhou-24 docks at 11:56 Beijing", "CN"),
    ("18TH", "China's 18th crewed space flight", "CN"),
    ("12TH", "Twelfth mission to Tiangong station", "CN"),
    ("5-10 D", "Ali to spend 5-10 days in orbit", "SA"),
    ("250M", "Ali carries hopes of 250m Pakistanis", "SA"),
    ("400 KM", "Tiangong orbits 400 km above Earth", "CN"),
    ("3", "Three crew fly aboard Shenzhou-24", "CN"),
    ("3RD", "Tang Hongbo on third space flight", "CN"),
    ("6 MO", "Tang and Wu stay six months in orbit", "CN"),
    ("9", "Nine dead in Bogor gold mine flood", "SEA"),
    ("17", "Seventeen trapped in Bogor mine", "SEA"),
    ("100 M", "Bogor mine shaft 100 metres deep", "SEA"),
    ("26", "Twenty-six miners entered on Monday", "SEA"),
    ("16 H", "Illegal mine went 16 hours unreported", "SEA"),
    ("30", "Thirty Bogor pits shut last week", "SEA"),
    ("11", "Eleven miners escaped before flooding", "SEA"),
    ("0", "No foreign base in Solomons under pact", "OC"),
    ("-0.50%", "Topix eases 0.50% to 3,746.20", "JP"),
]

DATE_CHECK = "Wednesday 25 November 2026"


def main():
    assert len(ROWS) == 47, len(ROWS)
    assert len(HEROES) == 3
    regions = {r[2] for r in ROWS} | {"US", "KR", "CN"}
    assert len(regions) >= 10, regions
    blob = open(__file__, encoding="utf-8").read()
    assert "18" + "6" not in blob and "16" + "1" not in blob, "banned figures"

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    f_mast = font("bold", 30)
    f_date = font("bold", 15)
    f_sub = font("reg", 11)
    d.text((16, 10), "THE WORLD IN NUMBERS", font=f_mast, fill=INK)
    date_txt = "DATE CHECK:  " + DATE_CHECK
    dw = d.textlength(date_txt, font=f_date)
    d.rounded_rectangle([W - 16 - dw - 18, 12, W - 16, 44], radius=4,
                        fill=RED)
    d.text((W - 16 - dw - 9, 18), date_txt, font=f_date, fill=(255, 255, 255))
    d.text((16, 46), "50 STORIES  •  10 REGIONS  •  ALL FIGURES AS REPORTED "
           "ON 25 NOVEMBER 2026", font=f_sub, fill=GREY)
    d.line([(16, 64), (W - 16, 64)], fill=INK, width=2)

    # ---- hero cards ----
    top, hgt = 72, 214
    cw = (W - 32 - 24) // 3
    f_num = font("bold", 34)
    f_head = font("bold", 15)
    f_subh = font("reg", 11)
    f_why_b = font("bold", 10)
    f_why = font("reg", 10)
    f_chip = font("bold", 9)
    for i, h in enumerate(HEROES):
        x0 = 16 + i * (cw + 12)
        d.rounded_rectangle([x0, top, x0 + cw, top + hgt], radius=6,
                            fill=CARD, outline=LINE, width=1)
        d.rectangle([x0, top, x0 + cw, top + 5], fill=h["color"])
        x = x0 + 12
        y = top + 12
        d.text((x, y), h["num"], font=f_num, fill=h["color"])
        y += 40
        y = draw_wrapped(d, h["head"], f_head, x, y, cw - 24, INK, spacing=1)
        y += 2
        y = draw_wrapped(d, h["sub"], f_subh, x, y, cw - 24, GREY, spacing=1)
        y += 6
        d.line([(x, y), (x + cw - 24, y)], fill=LINE, width=1)
        y += 6
        d.text((x, y), "WHY IT MATTERS:", font=f_why_b, fill=RED)
        y += 14
        y = draw_wrapped(d, h["why"], f_why, x, y, cw - 24, INK, spacing=0)
        # region + category chips at card bottom
        chip_y = top + hgt - 24
        for j, tag in enumerate((h["region"], h["cat"])):
            tw = d.textlength(tag, font=f_chip)
            cx = x + (j * 0)  # stacked left, second chip after first
            if j == 1:
                prev = d.textlength(h["region"], font=f_chip)
                cx = x + prev + 22
            d.rounded_rectangle([cx, chip_y, cx + tw + 12, chip_y + 16],
                                radius=3, fill=CHIP_BG if j == 0 else TEAL)
            d.text((cx + 6, chip_y + 3), tag, font=f_chip,
                   fill=(255, 255, 255))
        assert y <= chip_y - 2, (h["head"], y, chip_y)

    # ---- table header ----
    ty = top + hgt + 10
    f_th = font("bold", 13)
    d.text((16, ty), "ALSO IN THE NEWS  —  47 MORE STORIES IN NUMBERS",
           font=f_th, fill=INK)
    d.line([(16, ty + 22), (W - 16, ty + 22)], fill=INK, width=2)

    # ---- table: 3 columns x 16/16/15 ----
    f_badge = font("bold", 11)
    f_row = font("reg", 11)
    f_rc = font("bold", 9)
    cols = [ROWS[0:16], ROWS[16:32], ROWS[32:47]]
    col_w = (W - 32 - 24) // 3
    row_h = 18
    table_y = ty + 28
    for ci, col in enumerate(cols):
        cx0 = 16 + ci * (col_w + 12)
        for ri, (badge, head, reg) in enumerate(col):
            ry = table_y + ri * row_h
            bw = max(46, d.textlength(badge, font=f_badge) + 10)
            d.rounded_rectangle([cx0, ry, cx0 + bw, ry + 15], radius=3,
                                fill=RED if badge.startswith("-") else BLUE)
            tw = d.textlength(badge, font=f_badge)
            d.text((cx0 + (bw - tw) / 2, ry + 2), badge, font=f_badge,
                   fill=(255, 255, 255))
            tx = cx0 + bw + 6
            # region code at right edge of column
            rw = d.textlength(reg, font=f_rc)
            d.text((cx0 + col_w - rw, ry + 3), reg, font=f_rc, fill=GREY)
            avail = (cx0 + col_w - rw - 6) - tx
            assert d.textlength(head, font=f_row) <= avail, (head, avail)
            d.text((tx, ry + 2), head, font=f_row, fill=INK)

    # ---- footer ----
    f_ft = font("reg", 9)
    d.text((16, H - 16), "Sources: Reuters, AP, CNN, Le Monde. Figures as "
           "reported on Wednesday 25 November 2026.", font=f_ft, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    print("stories:", 3 + len(ROWS), "| regions:", len(regions), sorted(regions))
    print("rows:", len(ROWS), "| size:", size, "bytes | dims:", img.size)
    assert size <= 1048576 and img.size == (1024, 640)
    print("OK", out)


if __name__ == "__main__":
    main()
