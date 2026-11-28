#!/usr/bin/env python3
"""
draw.py - Generates entry.png (1024x1024 PNG) summarizing 27 November 2026 world news.
Uses Pillow (PIL) and DejaVu Sans fonts. Completely deterministic (no randomness, no network).
"""

import os
from PIL import Image, ImageDraw, ImageFont

def get_font(size, bold=False):
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        return ImageFont.truetype(font_path, size)
    except IOError:
        return ImageFont.load_default()

def wrap_text(text, font, max_width):
    words = text.split()
    if not words:
        return []
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        if font.getlength(test_line) <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
            else:
                lines.append(word)
                current_line = []
    if current_line:
        lines.append(" ".join(current_line))
    return lines

def draw_globe(draw, cx, cy, r):
    # Simple globe pictogram
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline="#FFFFFF", width=2)
    draw.arc([cx-r, cy-r, cx+r, cy+r], start=0, end=360, fill="#FFFFFF")
    draw.line([cx-r, cy, cx+r, cy], fill="#FFFFFF", width=1)
    draw.arc([cx-r//2, cy-r, cx+r//2, cy+r], start=270, end=90, fill="#FFFFFF")
    draw.arc([cx-r//2, cy-r, cx+r//2, cy+r], start=90, end=270, fill="#FFFFFF")

def draw_broken_circle(draw, cx, cy, r, color):
    draw.arc([cx-r, cy-r, cx+r, cy+r], start=20, end=320, fill=color, width=3)
    draw.line([cx+r-4, cy-10, cx+r+10, cy+4], fill=color, width=3)

def draw_drone(draw, cx, cy, color):
    draw.rectangle([cx-8, cy-4, cx+8, cy+4], fill=color)
    draw.line([cx-16, cy-12, cx+16, cy+12], fill=color, width=2)
    draw.line([cx-16, cy+12, cx+16, cy-12], fill=color, width=2)
    draw.ellipse([cx-20, cy-16, cx-12, cy-8], outline=color, width=2)
    draw.ellipse([cx+12, cy-16, cx+20, cy-8], outline=color, width=2)
    draw.ellipse([cx-20, cy+8, cx-12, cy+16], outline=color, width=2)
    draw.ellipse([cx+12, cy+8, cx+20, cy+16], outline=color, width=2)

def draw_tariff(draw, cx, cy, color):
    font = get_font(18, bold=True)
    draw.text((cx-12, cy-10), "%", fill=color, font=font)
    draw.rectangle([cx-16, cy-16, cx+16, cy+16], outline=color, width=2)

def draw_missile(draw, cx, cy, color):
    draw.polygon([(cx-14, cy+10), (cx+14, cy-6), (cx+6, cy-14)], fill=color)
    draw.line([cx-12, cy+12, cx-4, cy+4], fill=color, width=3)
    draw.polygon([(cx-14, cy+14), (cx-10, cy+18), (cx-18, cy+18)], fill=color)

def draw_radiation(draw, cx, cy, color):
    r = 14
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=color, width=2)
    draw.ellipse([cx-3, cy-3, cx+3, cy+3], fill=color)
    draw.pieslice([cx-r, cy-r, cx+r, cy+r], start=30, end=90, fill=color)
    draw.pieslice([cx-r, cy-r, cx+r, cy+r], start=150, end=210, fill=color)
    draw.pieslice([cx-r, cy-r, cx+r, cy+r], start=270, end=330, fill=color)

def draw_virus(draw, cx, cy, color):
    r = 10
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)
    for angle_deg in [0, 60, 120, 180, 240, 300]:
        import math
        rad = math.radians(angle_deg)
        x2 = cx + int(16 * math.cos(rad))
        y2 = cy + int(16 * math.sin(rad))
        draw.line([cx, cy, x2, y2], fill=color, width=2)
        draw.ellipse([x2-3, y2-3, x2+3, y2+3], fill=color)

def draw_storm(draw, cx, cy, color):
    draw.arc([cx-12, cy-10, cx+6, cy+6], start=180, end=360, fill=color, width=2)
    draw.arc([cx-2, cy-14, cx+14, cy+2], start=180, end=360, fill=color, width=2)
    draw.rectangle([cx-14, cy+2, cx+12, cy+10], fill=color)
    draw.line([cx-4, cy+10, cx-8, cy+18], fill=color, width=2)
    draw.line([cx-8, cy+18, cx-2, cy+18], fill=color, width=2)
    draw.line([cx-2, cy+18, cx-6, cy+24], fill=color, width=2)

def draw_bank(draw, cx, cy, color):
    draw.polygon([(cx-16, cy-6), (cx, cy-16), (cx+16, cy-6)], fill=color)
    draw.rectangle([cx-16, cy-4, cx+16, cy-2], fill=color)
    for dx in [-10, -3, 4]:
        draw.rectangle([cx+dx, cy-2, cx+dx+2, cy+12], fill=color)
    draw.rectangle([cx-18, cy+12, cx+18, cy+15], fill=color)

def draw_mountain(draw, cx, cy, color):
    draw.polygon([(cx-16, cy+14), (cx, cy-14), (cx+16, cy+14)], fill=color)
    draw.polygon([(cx-2, cy-4), (cx+4, cy+14), (cx-8, cy+14)], fill="#FFFFFF")
    draw.polygon([(cx-2, cy-4), (cx+3, cy-1), (cx, cy)], fill=color)
    draw.polygon([(cx-6, cy+2), (cx+8, cy+14), (cx-18, cy+14)], outline=color)

def main():
    width, height = 1024, 1024
    image = Image.new("RGB", (width, height), "#FFFFFF")
    draw = ImageDraw.Draw(image)

    # Fonts
    font_banner_title = get_font(15, bold=True)
    font_banner_date = get_font(26, bold=True)
    font_card_title = get_font(14, bold=True)
    font_card_body = get_font(12, bold=False)
    font_lead_title = get_font(16, bold=True)
    font_lead_body = get_font(13, bold=False)
    font_also_title = get_font(13, bold=True)
    font_also_item = get_font(11, bold=False)

    # Colors
    c_navy = "#1A2B4C"
    c_red = "#C0392B"
    c_card_bg = "#F8F9FA"
    c_border = "#DCDDE1"
    c_text = "#2C3E50"
    c_muted = "#57606F"

    # 1. Top Banner (y=0 to 110)
    draw.rectangle([0, 0, width, 110], fill=c_navy)
    draw.text((24, 14), "THE WORLD TODAY", fill="#A4B0BE", font=font_banner_title)
    draw.text((24, 36), "FRIDAY, 27 NOVEMBER 2026", fill="#FFFFFF", font=font_banner_date)
    font_banner_sub = get_font(12, bold=False)
    draw.text((24, 72), "Global News Digest · Geopolitics, Conflicts, Markets & Society", fill="#dfe4ea", font=font_banner_sub)
    draw_globe(draw, 950, 55, 36)

    # Helper for drawing cards
    def draw_card(box, title, body_lines, pictogram_func=None, red_border=False):
        x0, y0, x1, y1 = box
        draw.rectangle(box, fill=c_card_bg, outline=c_border, width=1)
        if red_border:
            draw.rectangle([x0, y0, x0 + 6, y1], fill=c_red)
            text_x = x0 + 20
        else:
            text_x = x0 + 14

        draw.text((text_x, y0 + 12), title, fill=c_text, font=font_lead_title if red_border else font_card_title)

        current_y = y0 + 36 if red_border else y0 + 32
        line_font = font_lead_body if red_border else font_card_body
        line_height = 18 if red_border else 17

        for line in body_lines:
            draw.text((text_x, current_y), line, fill=c_muted, font=line_font)
            current_y += line_height

        if pictogram_func:
            pic_cx = x1 - 45  # Moved further left to avoid clipping
            pic_cy = (y0 + y1) // 2
            pictogram_func(draw, pic_cx, pic_cy, c_red if red_border else c_navy)

    mx = 16
    content_y = 122

    # 2. Lead Card (Full width: 992, height 134)
    lead_box = [mx, content_y, width - mx, content_y + 134]
    lead_title = "EU SUMMIT ENDS IN DEADLOCK: NO BUDGET OR UKRAINE LOAN DEAL"
    lead_body_raw = "Leaders finish Brussels summit deadlocked on €1.58T 2028-34 budget & €45B Ukraine loan. 24 states back loan; Hungary, Slovakia, Czechia & Bulgaria resist. Talks resume 17-18 Dec. Meloni: 'light-years away from a solution.'"
    max_text_w = width - mx - 120 - 50
    lead_lines = wrap_text(lead_body_raw, font_lead_body, max_text_w)
    draw_card(lead_box, lead_title, lead_lines[:2], lambda d, cx, cy, c: draw_broken_circle(d, cx, cy, 20, c), red_border=True)

    content_y += 134 + 12

    # 3. Medium Cards Row (2 cards side by side, height 134)
    med_w = (width - 32 - 12) // 2
    med_h = 134

    box1 = [mx, content_y, mx + med_w, content_y + med_h]
    t1 = "TWO ITALIANS KILLED IN KUWAIT DRONE STRIKE"
    b1_raw = "Rheinmetall Italia technicians killed at Kuwait air-defence site. Italy & Kuwait blame Iran; Tehran denies. Second Gulf attack this month."
    b1_lines = wrap_text(b1_raw, font_card_body, med_w - 85)
    draw_card(box1, t1, b1_lines[:3], lambda d, cx, cy, c: draw_drone(d, cx, cy, c))

    box2 = [mx + med_w + 12, content_y, width - mx, content_y + med_h]
    t2 = "GLOBAL PUSHBACK AGAINST TRUMP TARIFFS"
    b2_raw = "China, Japan & trading partners protest tariff hikes. US & China extend trade truce by two months, through 10 January 2027."
    b2_lines = wrap_text(b2_raw, font_card_body, med_w - 85)
    draw_card(box2, t2, b2_lines[:3], lambda d, cx, cy, c: draw_tariff(d, cx, cy, c))

    content_y += med_h + 12

    # 4. Small Cards Grid (2 columns, 3 rows, height 112 each, gap 12)
    small_w = med_w
    small_h = 112

    small_items = [
        ("RUSSIA STRIKES KYIV & KHARKIV", "Ballistic missiles & 100+ drones strike overnight, killing at least 3 people.", lambda d, cx, cy, c: draw_missile(d, cx, cy, c)),
        ("KIM: SPREAD TACTICAL NUCLEAR ARMS", "North Korea's Kim Jong Un urges wider deployment, calling nuclear status inviolable.", lambda d, cx, cy, c: draw_radiation(d, cx, cy, c)),
        ("EBOLA CASES EXCEED 12,000 IN CONGO", "DR Congo Ebola outbreak passes 12,000 confirmed cases and nearly 6,000 deaths.", lambda d, cx, cy, c: draw_virus(d, cx, cy, c)),
        ("THANKSGIVING STORM HITS US EAST", "Storm knocks out power and disrupts flights; cautious shoppers face Black Friday.", lambda d, cx, cy, c: draw_storm(d, cx, cy, c)),
        ("DE COS TO LEAD EUROPEAN CENTRAL BANK", "Spain's Pablo Hernández de Cos named ECB president, succeeding Lagarde in Feb 2027.", lambda d, cx, cy, c: draw_bank(d, cx, cy, c)),
        ("HELICOPTERS COLLIDE NEAR EVEREST", "Mid-air collision while landing near Mount Everest kills Indian tourist, injures NZ visitor.", lambda d, cx, cy, c: draw_mountain(d, cx, cy, c)),
    ]

    for idx, (stitle, sbody_raw, sfunc) in enumerate(small_items):
        col = idx % 2
        row = idx // 2
        cx0 = mx if col == 0 else mx + small_w + 12
        cy0 = content_y + row * (small_h + 12)
        sbox = [cx0, cy0, cx0 + small_w, cy0 + small_h]
        sbody_lines = wrap_text(sbody_raw, font_card_body, small_w - 80)
        draw_card(sbox, stitle, sbody_lines[:2], sfunc)

    content_y += 3 * small_h + 2 * 12 + 12

    # 5. Bottom Strip "ALSO TODAY" (height 204, ending at y=1014)
    strip_box = [mx, content_y, width - mx, 1014]
    draw.rectangle(strip_box, fill="#F1F2F6", outline="#CED6E0", width=1)

    draw.text((mx + 18, content_y + 14), "ALSO TODAY — GLOBAL BRIEFS", fill=c_navy, font=font_also_title)

    also_items = [
        "• Gaza strikes kill nine Palestinians.",
        "• Nigeria communal violence death toll reaches 74.",
        "• Guinea-Bissau delays elections until 2028.",
        "• China industrial profits jump 20.1% in October.",
        "• Norse Atlantic Airways grounds all flights amid critical finances.",
        "• Jay-Z to headline the 2027 Super Bowl halftime show."
    ]

    col_w = (width - 64) // 2
    for i, item in enumerate(also_items):
        c_idx = i // 3
        r_idx = i % 3
        tx = mx + 20 + c_idx * (col_w + 12)
        ty = content_y + 42 + r_idx * 28
        draw.text((tx, ty), item, fill=c_text, font=font_also_item)

    out_path = "entry.png"
    image.save(out_path, "PNG", optimize=True)
    print(f"Successfully generated {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    main()
