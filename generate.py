#!/usr/bin/env python3
"""Render one poster image summarising 28 November 2026 world news.

Stories are grouped by region/theme; the layout is deterministic so the
same poster can be reproduced from the data alone. Output: world-news-2026-11-28.png
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 6000  # buffer; final height is cropped to the content

BG = (18, 22, 32)
CARD = (30, 36, 52)
ACCENT = (240, 180, 60)
TEXT = (235, 238, 245)
MUTED = (150, 158, 175)

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

f_title = font("DejaVuSans-Bold.ttf", 64)
f_date = font("DejaVuSansMono-Bold.ttf", 30)
f_head = font("DejaVuSans-Bold.ttf", 27)
f_body = font("DejaVuSans.ttf", 24)
f_tag = font("DejaVuSansMono-Bold.ttf", 20)
f_foot = font("DejaVuSans.ttf", 18)

# (region tag, headline, one-line summary)
STORIES = [
    ("MIDEAST", "Israel offers PM rotation to rival Eisenkot",
     "Netanyahu offers to let Eisenkot be PM first, a day after he vowed to form a government by 6 Dec."),
    ("MIDEAST", "MSF: Israeli strike kills 2 staff at Gaza clinic",
     "Doctors Without Borders condemns the strike outside a medical clinic; Israel cites Hamas links."),
    ("MIDEAST", "US disables 6th ship defying Iran blockade",
     "US fires on a vessel breaching the blockade; Iran vows to keep the Strait of Hormuz shut."),
    ("MIDEAST", "Saudi coalition downs Houthi cruise missile",
     "Missile fired toward Riyadh intercepted; Italians killed in a Kuwait strike raise tensions."),
    ("EUROPE", "Taiwan local elections: KMT keeps Taipei",
     "KMT's Chiang Wan-an re-elected narrowly; DPP concedes Taipei but wins 10 of 22 cities."),
    ("EUROPE", "Albania clashes: thousands demand PM resign",
     "Police and protesters clash in Tirana as rallies against PM Edi Rama turn violent."),
    ("EUROPE", "France: nationwide marches against femicide",
     "Turnout down at largely peaceful protests over violence toward women."),
    ("EUROPE", "UK pensions department hit by cyberattack",
     "Whitehall's biggest-spending department confirms breach of its systems."),
    ("AMERICAS", "Court rejects Argentina's Falklands oil bid",
     "International tribunal dismisses bid to halt UK-linked drilling near the Falklands."),
    ("AMERICAS", "New Zealand election ends deadlocked",
     "No majority; a centrist newcomer party holds the deciding hand in coalition talks."),
    ("AMERICAS", "Australia: conservatives oust Labor in Victoria",
     "Coalition wins state election, seeing off One Nation."),
    ("ASIA-PACIFIC", "Afghan school blast kills 7, injures ~100",
     "Explosion at Kunar school traced to a mining explosives depot; students among the dead."),
    ("ASIA-PACIFIC", "Myanmar airstrikes kill at least 30",
     "Wedding-venue strike in Moe Bye and two Rakhine bombings among the deadliest this month."),
    ("ASIA-PACIFIC", "Bangladesh braces for Hasina's return",
     "56 of 120 border-guard platoons deployed to her home district amid unrest."),
    ("TECH & SCIENCE", "Hackers breach US Air Force cloud platform",
     "Cloud One, holding personnel and logistics data, is compromised."),
    ("TECH & SCIENCE", "AI-generated lawsuits flood German courts",
     "Courts struggle with fabricated filings as AI-drafted cases multiply."),
    ("TECH & SCIENCE", "BepiColombo burn stops 9 minutes early",
     "Software glitch disrupts the spacecraft's long-awaited Mercury arrival."),
    ("TECH & SCIENCE", "Nvidia Blackwell rack found at China site",
     "GB300 NVL72 tied to a project linked to a suspected Chinese spy."),
    ("WORLD", "Putin unveils new nuclear submarine",
     "Zelensky raps Trump for calling Putin a 'friend' as the war grinds on."),
    ("WORLD", "14 dead on migrant boat off Canary Islands",
     "Deadly week for migration as Spain heads to a general election on Sunday."),
]

SECTIONS = [
    ("MIDEAST", ACCENT),
    ("EUROPE", (90, 170, 255)),
    ("AMERICAS", (120, 220, 130)),
    ("ASIA-PACIFIC", (255, 120, 110)),
    ("TECH & SCIENCE", (200, 140, 255)),
    ("WORLD", (255, 210, 90)),
]

MARGIN = 60

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header
d.rectangle([0, 0, W, 10], fill=ACCENT)
d.text((MARGIN, 46), "THE WORLD IN ONE FRAME", font=f_date, fill=MUTED)
d.text((MARGIN, 92), "28 November 2026", font=f_title, fill=TEXT)
d.text((MARGIN, 178), "World news of the day, summarised", font=f_body, fill=MUTED)
d.line([MARGIN, 232, W - MARGIN, 232], fill=(70, 78, 96), width=2)

y = 268
inner_w = W - 2 * MARGIN - 24 - 20

for tag, color in SECTIONS:
    stories = [s for s in STORIES if s[0] == tag]
    # section marker
    d.rounded_rectangle([MARGIN, y, MARGIN + 8, y + 26], 4, fill=color)
    d.text((MARGIN + 22, y - 2), tag, font=f_tag, fill=color)
    y += 42
    for _, head, body in stories:
        card_h = 118
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + card_h], 14, fill=CARD)
        x0 = MARGIN + 24
        hl = wrap(d, head, f_head, inner_w)
        yy = y + 14
        for ln in hl[:2]:
            d.text((x0, yy), ln, font=f_head, fill=TEXT)
            yy += 32
        bl = wrap(d, body, f_body, inner_w)
        for ln in bl[:2]:
            d.text((x0, yy + 4), ln, font=f_body, fill=MUTED)
            yy += 30
        y += card_h + 14
    y += 12

# Footer
foot_y = y + 40
d.text((MARGIN, foot_y), "Sources: AP, NDTV, RNZ, Telegraph India, newsy.today — compiled 29 Nov 2026",
       font=f_foot, fill=MUTED)
d.text((MARGIN, foot_y + 28), "make.fun bounty: Sum up 28 November's world news in one image · @toni-banzai",
       font=f_foot, fill=(90, 98, 116))

img = img.crop((0, 0, W, foot_y + 70))
img.save("world-news-2026-11-28.png")
print("saved world-news-2026-11-28.png", img.size)
