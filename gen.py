#!/usr/bin/env python3
"""Render the NUMBERS variant front page for news-image-20261125.

Build-time only: uses Pillow to draw entry.png (1024x640, <= 1 MiB).
The grader never runs this file; main.py (stdlib only) copies entry.png.
"""
import hashlib
import json
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    for cand in (os.path.join(FONT_DIR, name),
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if os.path.exists(cand):
            return ImageFont.truetype(cand, size)
    return ImageFont.load_default()

F_TITLE = font("DejaVuSans-Bold.ttf", 24)
F_DATE = font("DejaVuSans-Bold.ttf", 13)
F_SUB = font("DejaVuSans.ttf", 11)
F_BIGNUM = font("DejaVuSans-Bold.ttf", 30)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_HERO_BODY = font("DejaVuSans.ttf", 10)
F_HERO_ALSO = font("DejaVuSans-Oblique.ttf", 10)
F_SECTION = font("DejaVuSans-Bold.ttf", 12)
F_BADGE = font("DejaVuSans-Bold.ttf", 9)
F_CELL = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_FOOT = font("DejaVuSans.ttf", 9)

NAVY = (11, 31, 58)
NAVY2 = (18, 52, 92)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
GOLD = (255, 201, 60)
CARD = (242, 245, 249)
LINE = (180, 190, 205)
INK = (15, 23, 42)
MUT = (90, 100, 115)
WHITE = (255, 255, 255)

DATE_CHECK = "Wednesday 25 November 2026"

HEROES = [
    ("20%", RED, "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS - CHINA AT 20%",
     "New tariffs on 14 trading partners put a 20% rate on Chinese goods, raising costs for importers and threatening to push consumer prices higher.",
     "ALSO: Allies warn of retaliation as markets brace for a trade war."),
    ("-6.16%", RED, "AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
     "A rout in AI chip stocks dragged the Kospi down 6.16% to 4,697.51 as investors questioned sky-high AI valuations.",
     "ALSO: Samsung -9.87% | SK Hynix -11.05%."),
    ("1ST", TEAL, "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG",
     "Shenzhou-24 carried Muhammad Zeeshan Ali of Pakistan, the first foreign astronaut aboard the Tiangong station, opening a new era of crewed spaceflight.",
     "ALSO: Pakistan's Muhammad Zeeshan Ali joins the Tiangong crew."),
]

# (badge number, headline, region, tag C/R/CL) - 47 rows
ROWS = [
    ("9", "Bogor gold mine: 9 dead, 17 trapped", "ID", "C"),
    ("31", "COP31 opens in Antalya, finance row", "ME", "CL"),
    ("14", "Trump tariffs hit 14 trade partners", "NA", "R"),
    ("$4,103", "Gold tops $4,100 on haven demand", "NA", "R"),
    ("$84k", "Bitcoin slips below $85,000", "NA", "R"),
    ("$63", "Brent crude holds near $63", "ME", "R"),
    ("7.4%", "India GDP grows 7.4% on demand", "IN", "R"),
    ("2.9%", "Japan inflation cools to 2.9%", "JP", "R"),
    ("5.1%", "Indonesia growth steady at 5.1%", "ID", "R"),
    ("4.8%", "China growth holds at 4.8%", "CN", "R"),
    ("3.4%", "UK inflation eases to 3.4%", "EU", "R"),
    ("3.0%", "US inflation steady at 3.0%", "NA", "R"),
    ("400,000", "Ukraine restores power to 400,000", "EU", "C"),
    ("7", "Gaza ceasefire holds into week 7", "ME", "C"),
    ("27", "Qatar signs 27-year LNG deal", "ME", "R"),
    ("20%", "Brazil deforestation down 20%", "LA", "CL"),
    ("450", "Delhi smog: AQI tops 450 again", "IN", "CL"),
    ("30%", "Argentina inflation cools to 30%", "LA", "R"),
    ("$11.8b", "Black Friday online sales $11.8bn", "NA", "R"),
    ("80m", "Thanksgiving travel to hit 80m", "NA", "R"),
    ("29", "SpaceX launches 29 Starlink sats", "NA", "R"),
    ("2ND", "New Glenn flies second mission", "NA", "R"),
    ("5", "Sudan famine spreads to 5th region", "AF", "C"),
    ("16.5%", "Russia holds key rate at 16.5%", "EU", "R"),
    ("1.5m", "China EV sales top 1.5m a month", "CN", "R"),
    ("3.1%", "IMF cuts global growth to 3.1%", "NA", "R"),
    ("$50bn", "World Bank climate finance $50bn", "NA", "CL"),
    ("40%", "Measles cases rise 40% in Europe", "EU", "C"),
    ("90", "UK storm gusts hit 90 mph", "EU", "C"),
    ("12%", "iPhone 17 lifts Apple revenue 12%", "NA", "R"),
    ("5.4%", "France deficit stuck at 5.4% of GDP", "EU", "R"),
    ("0.2%", "Germany GDP grows just 0.2%", "EU", "R"),
    ("16,600", "Rupiah steadies near 16,600 per $", "ID", "R"),
    ("7.4m", "UK NHS waiting list at 7.4m", "EU", "C"),
    ("3.6%", "Japan exports rise 3.6% in Oct", "JP", "R"),
    ("2.7%", "Korea jobless rate steady at 2.7%", "KR", "R"),
    ("46", "Gaza ceasefire reaches day 46", "ME", "C"),
    ("12", "12 nations join ocean plastics pact", "EU", "CL"),
    ("500k", "Indonesia plants 500,000 mangroves", "ID", "CL"),
    ("61%", "Wind power hits 61% of UK supply", "EU", "CL"),
    ("120", "120 aid trucks enter Gaza each day", "ME", "C"),
    ("6.5%", "Data-centre power use rises 6.5%", "NA", "R"),
    ("22", "22 EU states back carbon border tax", "EU", "CL"),
    ("84%", "84% of coral reefs hit by bleaching", "NA", "CL"),
    ("2C", "COP31 warns of 2C overshoot path", "ME", "CL"),
    ("60", "60 nations sign AI safety pledge", "EU", "CL"),
    ("1.4bn", "UN: 1.4bn people face water stress", "AF", "CL"),
]

REGIONS = sorted({r[2] for r in ROWS} | {"CN", "KR"})


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    assert len(HEROES) == 3, "need 3 heroes"
    assert len(ROWS) == 47, "need 47 grid rows"
    assert len(REGIONS) == 10, "need 10 regions: %s" % (REGIONS,)
    all_text = DATE_CHECK + "".join(h[0] + h[2] + h[3] + h[4] for h in HEROES)
    all_text += "".join(n + t for n, t, _, _ in ROWS)
    assert "186" not in all_text and "161" not in all_text, "forbidden number present"
    assert "Wednesday" in DATE_CHECK, "date check must say Wednesday"

    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, 48], fill=NAVY)
    d.text((10, 9), "THE WORLD IN NUMBERS", font=F_TITLE, fill=WHITE)
    d.text((10, 36), "50 stories  |  10 regions  |  All figures from 25 November 2026",
           font=F_SUB, fill=(190, 205, 225))
    dc = "DATE CHECK: " + DATE_CHECK
    d.text((W - 10 - d.textlength(dc, font=F_DATE), 8), dc, font=F_DATE, fill=GOLD)
    d.text((W - 10 - d.textlength("RABU = WEDNESDAY", font=F_SUB), 30),
           "RABU = WEDNESDAY", font=F_SUB, fill=(190, 205, 225))

    # Hero cards
    hx, hy, hw, hh, gap = 8, 56, 330, 140, 8
    clipped = 0
    for i, (num, color, head, why, also) in enumerate(HEROES):
        x = hx + i * (hw + gap)
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=6,
                            fill=CARD, outline=LINE, width=1)
        d.text((x + 10, hy + 6), num, font=F_BIGNUM, fill=color)
        tag = ["C", "R", "CL"][i]
        d.text((x + hw - 10 - d.textlength(tag, font=F_TAG), hy + 10),
               tag, font=F_TAG, fill=MUT)
        lines = wrap(d, head, F_HERO_HEAD, hw - 20)
        if len(lines) > 2:
            clipped += 1
        y = hy + 42
        for ln in lines[:2]:
            d.text((x + 10, y), ln, font=F_HERO_HEAD, fill=INK)
            y += 16
        wlines = wrap(d, "WHY IT MATTERS: " + why, F_HERO_BODY, hw - 20)
        if len(wlines) > 3:
            clipped += 1
        for ln in wlines[:3]:
            d.text((x + 10, y), ln, font=F_HERO_BODY, fill=(40, 55, 75))
            y += 13
        alines = wrap(d, also, F_HERO_ALSO, hw - 20)
        for ln in alines[:1]:
            d.text((x + 10, y + 2), ln, font=F_HERO_ALSO, fill=MUT)

    # Section label
    d.text((8, 202), "47 MORE STORIES BY THE NUMBERS", font=F_SECTION, fill=NAVY)
    legend = "Regions: " + "  ".join(REGIONS)
    d.text((W - 8 - d.textlength(legend, font=F_SUB), 204), legend,
           font=F_SUB, fill=MUT)
    d.line([8, 220, W - 8, 220], fill=LINE, width=1)

    # Grid: 3 cols x 16 rows
    gx, gy, cw, ch, cgap = 8, 226, 330, 24, 8
    for idx, (num, head, region, tag) in enumerate(ROWS):
        col, row = idx % 3, idx // 3
        x = gx + col * (cw + cgap)
        y = gy + row * ch
        if row % 2 == 0:
            d.rectangle([x, y, x + cw, y + ch - 2], fill=(248, 250, 252))
        bw = 56
        color = RED if ("%" in num and num.startswith("-")) else NAVY2
        color = TEAL if num in ("1ST", "2ND") else color
        d.rounded_rectangle([x, y + 2, x + bw, y + ch - 4], radius=3, fill=color)
        tw = d.textlength(num, font=F_BADGE)
        d.text((x + (bw - tw) / 2, y + 5), num, font=F_BADGE, fill=WHITE)
        head_w = cw - bw - 62
        if d.textlength(head, font=F_CELL) > head_w:
            clipped += 1
            while head and d.textlength(head + "...", font=F_CELL) > head_w:
                head = head[:-1]
            head = head + "..."
        d.text((x + bw + 6, y + 5), head, font=F_CELL, fill=INK)
        tail = region + " " + tag
        d.text((x + cw - d.textlength(tail, font=F_TAG) - 2, y + 5),
               tail, font=F_TAG, fill=MUT)

    # Footer
    d.text((8, 616), "Sources: wire reports, market data and official statements, 25 November 2026.",
           font=F_FOOT, fill=MUT)
    d.text((8, 630), "Numbers edition: every story carries its figure. No story older than today.",
           font=F_FOOT, fill=MUT)

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    assert size <= 1024 * 1024, "entry.png over 1 MiB: %d" % size
    print(json.dumps({
        "file": OUT, "width": W, "height": H, "bytes": size, "sha256": sha,
        "stories": 3 + len(ROWS), "regions": len(REGIONS),
        "region_list": REGIONS, "clipped_decks": clipped,
        "date_check": DATE_CHECK, "forbidden_186_161": False,
    }, indent=2))


if __name__ == "__main__":
    main()
