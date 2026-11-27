#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126.

Flat-illustration newspaper style, from the research brief
~/workspace/makefun/news-image-20261126-brief.md. No faces anywhere,
no text inside illustrations. Run: python3 generate.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (25, 25, 25)
MUTED = (90, 90, 90)
RED = (179, 38, 30)
RULE = (180, 175, 165)
LAND = (201, 214, 222)
SEA = (233, 238, 240)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines fitting max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def line_h(fnt, leading=None):
    asc, desc = fnt.getmetrics()
    return (asc + desc) if leading is None else leading


def draw_lines(draw, x, y, lines, fnt, fill=INK, leading=None, align="left",
               max_w=None):
    lh = line_h(fnt, leading)
    for ln in lines:
        if align == "center" and max_w is not None:
            tx = x + (max_w - draw.textlength(ln, font=fnt)) / 2
        else:
            tx = x
        draw.text((tx, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- data
KICKER = "THE WORLD IN ONE IMAGE  —  THURSDAY"
MASTHEAD = "26 NOVEMBER 2026"
SUBLINE = "49 stories from 7 regions — every one dated today"

FEATURES = [
    {
        "tag": "EUROPE / POLITICS",
        "color": (46, 74, 107),
        "bg": (222, 230, 238),
        "headline": "EU BUDGET SUMMIT COLLAPSES",
        "deck": ("Seven states revolt against Costa's handling; leaders will not "
                 "reconvene Friday. His \u20ac1.78tn compromise was rejected by all "
                 "sides; Macron: deal by December or walk away. At stake: a "
                 "\u20ac45bn loan to fund Ukraine through 2027."),
        "source": "Euronews · POLITICO · consilium.europa.eu",
        "label": "CONFIRMED",
    },
    {
        "tag": "MIDDLE EAST / SECURITY",
        "color": (138, 109, 59),
        "bg": (238, 228, 205),
        "headline": "IRANIAN DRONES KILL TWO ITALIAN TECHNICIANS IN KUWAIT",
        "deck": ("Drones hit a Kuwaiti air-defence station; Antonio Saccoccio, 65, "
                 "and Emanuele Lo Russo, 36, of Rheinmetall Italia died of "
                 "injuries. Tajani: \u201cseveral drones of Iranian origin\u201d. "
                 "Iran denies any role."),
        "source": "Reuters · CNN · WSJ",
        "label": "CLAIM on attribution; deaths CONFIRMED",
    },
    {
        "tag": "AMERICAS / WEATHER",
        "color": (31, 58, 95),
        "bg": (220, 228, 238),
        "headline": "THANKSGIVING STORMS CUT POWER FOR 800,000+",
        "deck": ("Coastal storms hit both US coasts; 2,000+ flights delayed, New "
                 "Jersey declares an emergency. The 100th Macy's Parade is "
                 "postponed to Sat 28 Nov — a first in its 100-year history."),
        "source": "NBC Sports · USA Today · Fox",
        "label": "CONFIRMED",
    },
    {
        "tag": "GLOBAL / MARKETS",
        "color": (15, 118, 110),
        "bg": (214, 235, 230),
        "headline": "ASIAN AND EUROPEAN MARKETS REBOUND AFTER THE ROUT",
        "deck": ("Nikkei +0.86% to 57,499.16; KOSPI +0.29%; Taiex +2.50%; Hang "
                 "Seng +1.2%. Europe: STOXX 600 +1.83%, DAX +2.14%, FTSE 100 "
                 "+1.75%. Bank of Korea raises its rate to 3.25%."),
        "source": "AP · Reuters · QNA",
        "label": "CONFIRMED",
    },
]

MINIS = [
    ("M1", "HOUTHIS HIT ARAMCO'S JAZAN REFINERY; BRENT SETTLES $96.57",
     "Projectile hits Jazan refinery (400,000 bpd), 1 worker killed; Brent settles $96.57 (+1.2%)."),
    ("M2", "FCC CLEARS SPACEX'S 1-MILLION-SATELLITE STARMIND",
     "FCC authorises up to 1m satellites for 'Starmind'; vote 25 Nov, announced Thu 26 Nov."),
    ("M3", "RUSSIA HITS KYIV WITH BALLISTIC MISSILES; 7 WOUNDED",
     "Overnight missiles hit a Kyiv shopping centre; 113 Shahed drones launched, 87 downed."),
    ("M4", "ISRAELI STRIKES KILL 10 IN GAZA",
     "Five strikes and a shooting kill 10; third straight night of attacks despite the ceasefire."),
    ("M5", "SPAIN'S HERN\u00c1NDEZ DE COS PICKED AS NEXT ECB PRESIDENT",
     "Ex-Bank of Spain governor to succeed Lagarde; Boone and Brunnermeier join the board."),
    ("M6", "NVIDIA HALTS CHIP SHIPMENTS TO SOUTHEAST ASIA",
     "Nvidia halts sales as the US tightens China export curbs on AI computing power."),
    ("M7", "CAIRO TANKER-FIRE TOLL RISES TO 31",
     "Fuel tanker overturned on Cairo's Ring Road; driver arrested for speeding at 110 km/h."),
    ("M8", "BOGOR GOLD-MINE FLOOD TOLL RISES TO 16",
     "Toll at the flooded unauthorised mine in Nanggung reaches 16; 10 miners still missing."),
    ("M9", "DR CONGO EBOLA CASES PASS 12,000",
     "Cases reach 12,021 with 5,904 deaths; responders evacuated as fighting nears Bunia."),
    ("M10", "NFL THANKSGIVING: BEARS, EAGLES AND BILLS ALL WIN CLOSE ONES",
     "Bears 39-35 Lions; Eagles 39-38 Cowboys; Bills 13-10 Chiefs on a last-second FG."),
    ("M11", "EUROPA LEAGUE MATCHDAY 5: 18 FIXTURES, 56 GOALS",
     "18 fixtures, 56 goals: Plze\u0148 4-0 Benfica; Milan from 2-0 down; Bournemouth stay perfect."),
    ("M12", "US TARIFF PLAN DRAWS FORMAL PROTESTS",
     "Japan formally protests the Section 301 plan; China, the EU and Brazil push back as details emerge."),
]

ONE_LINERS = [
    "Anthropic reports Claude was used in cyberattacks and military weapons work \u2014 six weapons-related cases spanning China, Russia and Yemen (missiles, drones, electronic warfare, an anti-torpedo system).",
    "Treasury's FinCEN confirms a cyber breach and takes its filing systems offline (reported Thu; breach Nov 24\u201325).",
    "Switzerland confirms its first autonomous AI-agent cyberattacks on local organisations.",
    "Hong Kong exports jump 65.6%, the fastest since 1956.",
    "Michael Burry plans to short Nvidia if the stock nears $200.",
    "Rescuers recover 26 bodies from a candy-factory fire in Cikande, Banten; 28 people still missing.",
    "UK net migration falls to 77,000 in the year to June 2026, the lowest since 1997 outside the pandemic.",
    "Germany arrests two Iraqi suspects in Cologne and Heidelberg over a late-March plot to attack synagogues.",
    "An explosion and fire at Bangkok's Bangchak refinery injures 9; units shut.",
    "Lenacapavir, the twice-yearly HIV prevention injection, reaches Africa at lower cost.",
    "A Kenyan court rules the US-backed Ebola quarantine site at a Laikipia military base unconstitutional; work halted.",
    "Guinea-Bissau's military rulers postpone elections until November 2028 (decree by Transitional President Horta Inta-a).",
    "The AU welcomes Ethiopia's proposal to mediate/host Sudan peace talks; Khartoum rebuffs it.",
    "ECOWAS launches an $850m regional rice development programme.",
    "Qatar lifts Ebola travel restrictions on Uganda (Africa CDC welcomes).",
    "Ramaphosa puts small businesses at the centre of South Africa's jobs plan (R2.5bn).",
    "WHO chief Tedros gives $1m to La Paix, the last major public hospital still operating in Port-au-Prince, Haiti.",
    "Von der Leyen tells Western Balkans leaders a bigger Europe is a strategic imperative.",
    "G\u00e9rard Depardieu faces a rape trial in France as a Paris appeals court rejects his bid to stop the case (Charlotte Arnould).",
    "Italy's parliament passes a controversial school integration reform \u2014 a 30% cap per class on pupils with insufficient Italian.",
    "The UK awards Babcock an \u00a38bn contract to maintain its nuclear submarine fleet.",
    "Kinshasa summons a Ugandan diplomat over army chief Gen. Muhoozi Kainerugaba's remarks (DRC\u2013Uganda tensions).",
    "Libya's eastern commander Khalifa Haftar meets Turkish President Erdo\u011fan.",
    "Argentina's Chamber of Deputies bars the central bank from financing the treasury (141\u20130, 99 abstentions).",
    "Argentina's Senate approves electoral reform suspending the 2027 PASO primaries (43\u201329).",
    "Lula sounds out Bradesco chairman Luiz Carlos Trabuco as finance minister (Reuters sources; unconfirmed by the presidency or Bradesco).",
    "Brazil's Bovespa jumps 4.3%, its strongest day in 7+ weeks, after softer inflation (IPCA-15 +0.22% vs 0.34% expected).",
    "Venezuela reveals public debt of $237.5bn.",
    "The US approves a $621.9m F-16 sustainment sale to Ukraine (funded by European countries).",
    "Poland will create a no-fly zone near the Ukrainian border (deputy defence minister).",
    "Copernicus: global temperatures ran more than 2\u00b0C above pre-industrial levels for seven straight days in November \u2014 a first on record (daily anomaly hit 2.25\u00b0C on 23 Nov).",
    "Campbell Wright becomes the first American to win a biathlon World Cup event (Kontiolahti, Finland).",
    "Duran Duran's original guitarist Andy Taylor dies at 65.",
]

TIMELINE = [
    ("EARLY HOURS UTC", "Russia's overnight attack: 113 drones, Kyiv shopping centre hit"),
    ("MORNING, ASIA", "Markets rebound: Nikkei +0.86%, KOSPI +0.29%, Taiex +2.5%; BoK raises rate to 3.25%"),
    ("MIDDAY", "EU summit opens; ECB pick (Hern\u00e1ndez de Cos) announced"),
    ("AFTERNOON", "Kuwait attack kills 2 Italians; Jazan hit; Gaza 10 killed; Cairo toll 31; Bogor toll 16"),
    ("EVENING, EUROPE", "Europa League Matchday 5; EU budget summit collapses"),
    ("EVENING, US", "Thanksgiving storms (800,000+ without power); NFL: Bears 39-35, Eagles 39-38"),
    ("~04:35 UTC 27 NOV", "Bills beat Chiefs 13-10 on a last-second field goal"),
]

# (lon, lat, short label) — map's own 1-12 sequence, keyed to the pin list
PINS = [
    (47.98, 29.38, "Kuwait City"),
    (42.55, 16.89, "Jazan"),
    (30.52, 50.45, "Kyiv"),
    (34.35, 31.42, "Deir al-Balah"),
    (4.35, 50.85, "Brussels"),
    (31.21, 30.01, "Giza"),
    (106.79, -6.60, "Bogor"),
    (23.0, -2.5, "DR Congo"),
    (126.98, 37.57, "Seoul"),
    (121.56, 25.03, "Taipei"),
    (139.69, 35.68, "Tokyo"),
    (-74.01, 40.71, "New York"),
]

DATE_CHECK = ("DATE CHECK \u2014 Every story above happened or was first reported on 26 November 2026. "
    "Excluded near-misses: Dow's first 50,000 close (Tue 24 Nov), CAS Senegal ruling (Tue), Huawei "
    "conviction (Tue), Dell Q3 (Tue), UCL Tue + Wed results, COP31 collapse (Sun), Hormuz tanker-mine "
    "incident (Wed), Ras Tanura claim (Wed), Savasleyka strike (overnight 24\u201325 Nov), tariff proposal "
    "unveiling (Wed), Macy's postponement decision (Wed), FCC Starmind vote (Wed, reported Thu), "
    "Duterte ICC trial announcement (Fri 27 Nov).")

SOURCES = ("Sources: Reuters, AP, CNN, WSJ, Yonhap, UEFA.com, Euronews, POLITICO, consilium.europa.eu, "
    "europarl.europa.eu, UN News, PANA, Today News Africa, Xinhua, Kyiv Independent, h.ua, EuropeSays, "
    "devdiscourse, InvestingLive, Barchart, El Pa\u00eds, The Guardian, TBS News, QNA, IRNA, OilPrice, "
    "Fana News, Fox News, NBC Sports, USA Today, Democrat & Chronicle, Bills Wire, The Times, "
    "Just Security, IBD, Fool, Sharecast, Pollar, Particle News, yourNews, SpacePolicyOnline, "
    "Advanced Television, AI Expert Magazine, The Verge, People, VNN/valcorednews, Kilambi News, "
    "PiQ Markets. Oceania/Pacific: no Pacific story made the final 49 this edition.")


# ------------------------------------------------------- flat illustrations
def illu_f1(d, x, y, w, h):
    """EU summit hall: empty round table, seven chairs pushed back, torn document."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 230, 238))
    # wall flags (muted EU colours) along the top
    flag_cols = [(46, 74, 107), (179, 38, 30), (201, 162, 39), (60, 110, 80),
                 (120, 90, 140), (180, 120, 60), (70, 110, 140)]
    fx = x + 8
    for c in flag_cols:
        d.rectangle([fx, y + 8, fx + 14, y + 24], fill=c)
        d.rectangle([fx + 6, y + 24, fx + 8, y + 34], fill=(120, 120, 120))
        fx += 20
    # round table
    d.ellipse([x + 30, y + 52, x + w - 30, y + 92], fill=(245, 240, 225),
              outline=(46, 74, 107), width=2)
    d.ellipse([x + 38, y + 56, x + w - 38, y + 84], outline=(150, 150, 140))
    # torn budget document on the table (white, zigzag tear)
    d.polygon([(x + 58, y + 64), (x + 92, y + 64), (x + 86, y + 72),
               (x + 94, y + 76), (x + 88, y + 82), (x + 60, y + 82)],
              fill=(255, 255, 255), outline=(150, 150, 140))
    d.line([x + 63, y + 69, x + 82, y + 69], fill=(120, 120, 120))
    d.line([x + 63, y + 75, x + 78, y + 75], fill=(120, 120, 120))
    # seven empty chairs pushed back around the table
    for i in range(7):
        cx = x + 18 + i * 19
        d.rectangle([cx, y + 100, cx + 13, y + 118], fill=(90, 105, 125))
        d.rectangle([cx + 2, y + 118, cx + 4, y + 128], fill=(70, 80, 95))
        d.rectangle([cx + 9, y + 118, cx + 11, y + 128], fill=(70, 80, 95))
    # gold star accent
    d.ellipse([x + w - 22, y + h - 20, x + w - 10, y + h - 8], fill=(201, 162, 39))


def illu_f2(d, x, y, w, h):
    """Desert radar station at dusk, drone silhouettes, faint smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 205))
    # dusk sky band
    d.rectangle([x, y, x + w, y + 52], fill=(214, 196, 168))
    # sun low on horizon
    d.ellipse([x + w - 34, y + 22, x + w - 12, y + 44], fill=(200, 130, 80))
    # drones as dark silhouettes
    for dx, dy, s in [(x + 22, y + 16, 1.0), (x + 58, y + 26, 0.8),
                      (x + 96, y + 12, 1.1), (x + 122, y + 30, 0.7)]:
        d.ellipse([dx, dy, dx + 12 * s, dy + 4 * s], fill=(60, 55, 50))
        d.line([dx - 5 * s, dy + 2 * s, dx, dy + 2 * s], fill=(60, 55, 50), width=2)
        d.line([dx + 12 * s, dy + 2 * s, dx + 17 * s, dy + 2 * s],
               fill=(60, 55, 50), width=2)
    # dunes
    d.pieslice([x - 40, y + 70, x + 90, y + 150], 180, 360, fill=(206, 178, 140))
    d.pieslice([x + 60, y + 78, x + w + 40, y + 160], 180, 360, fill=(196, 164, 122))
    # radar dish + antenna array
    d.line([x + 34, y + 96, x + 34, y + 62], fill=(90, 85, 75), width=3)
    d.pieslice([x + 16, y + 44, x + 52, y + 74], 180, 360, fill=(120, 115, 105))
    d.line([x + 34, y + 62, x + 52, y + 52], fill=(90, 85, 75), width=2)
    for ax in (x + 62, x + 72, x + 82):
        d.line([ax, y + 96, ax, y + 70], fill=(90, 85, 75), width=2)
        d.ellipse([ax - 3, y + 66, ax + 3, y + 72], fill=(179, 38, 30))
    # faint smoke wisps
    d.ellipse([x + 100, y + 66, x + 118, y + 80], fill=(170, 165, 155))
    d.ellipse([x + 112, y + 56, x + 128, y + 68], fill=(185, 180, 170))


def illu_f3(d, x, y, w, h):
    """Thanksgiving storm: drooping balloons, rain, swaying power lines."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 228, 238))
    # storm clouds
    for cx, cy, r in [(x + 24, y + 14, 16), (x + 48, y + 8, 20),
                      (x + 76, y + 16, 15), (x + 108, y + 10, 18)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(90, 105, 125))
    # rain streaks
    for rx in range(x + 8, x + w - 8, 14):
        d.line([rx, y + 34, rx - 4, y + 50], fill=(120, 140, 160), width=2)
    # drooping balloon shapes (deflated)
    d.ellipse([x + 18, y + 56, x + 62, y + 88], fill=(179, 80, 60))
    d.ellipse([x + 66, y + 62, x + 100, y + 86], fill=(60, 110, 140))
    d.ellipse([x + 104, y + 56, x + 140, y + 84], fill=(201, 162, 39))
    d.line([x + 40, y + 88, x + 40, y + 100], fill=(90, 90, 90), width=2)
    d.line([x + 83, y + 86, x + 83, y + 98], fill=(90, 90, 90), width=2)
    d.line([x + 122, y + 84, x + 122, y + 96], fill=(90, 90, 90), width=2)
    # street + swaying power line
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(150, 155, 165))
    d.line([x + 6, y + h - 40, x + w - 6, y + h - 30], fill=(70, 75, 85), width=2)
    d.line([x + 40, y + h - 36, x + 40, y + h - 22], fill=(70, 75, 85), width=2)
    d.line([x + 110, y + h - 32, x + 110, y + h - 22], fill=(70, 75, 85), width=2)
    # small turkey silhouette
    d.ellipse([x + w - 26, y + h - 34, x + w - 14, y + h - 24], fill=(90, 70, 50))
    d.ellipse([x + w - 22, y + h - 40, x + w - 14, y + h - 32], fill=(90, 70, 50))


def illu_f4(d, x, y, w, h):
    """Rebounding chart over Asian and European skylines, chip motifs."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 235, 230))
    # skyline silhouettes
    base = y + h - 26
    sky = [(x + 6, 26, 14), (x + 24, 40, 12), (x + 40, 20, 14),
           (x + 58, 34, 12), (x + 74, 48, 14), (x + 92, 30, 12),
           (x + 108, 42, 14), (x + 126, 24, 12)]
    for sx, sh, sw in sky:
        d.rectangle([sx, base - sh, sx + sw, base], fill=(60, 110, 100))
    d.rectangle([x, base, x + w, y + h], fill=(90, 140, 130))
    # chip motif
    d.rectangle([x + w - 34, y + 10, x + w - 14, y + 30], fill=(15, 118, 110))
    for cx in (x + w - 30, x + w - 24, x + w - 18):
        d.line([cx, y + 6, cx, y + 10], fill=(15, 118, 110), width=2)
        d.line([cx, y + 30, cx, y + 34], fill=(15, 118, 110), width=2)
    # rebounding chart line
    pts = [(x + 8, y + 74), (x + 30, y + 68), (x + 48, y + 76),
           (x + 68, y + 58), (x + 88, y + 62), (x + 108, y + 40),
           (x + 128, y + 44), (x + 148, y + 22)]
    d.line(pts, fill=(179, 38, 30), width=3, joint="curve")
    for px, py in pts[::2]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(179, 38, 30))
    # upward arrow at the end
    ex, ey = pts[-1]
    d.polygon([(ex - 2, ey + 8), (ex + 8, ey + 2), (ex + 2, ey - 6),
               (ex + 6, ey - 6), (ex + 6, ey - 12), (ex - 2, ey - 12)],
              fill=(15, 118, 110))
    # grid dots
    for gx in range(x + 12, x + w - 10, 22):
        for gy in range(y + 40, y + 66, 16):
            d.ellipse([gx, gy, gx + 1, gy + 1], fill=(140, 170, 160))


ILLUS = [illu_f1, illu_f2, illu_f3, illu_f4]

# ---------------------------------------------------------------- world map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-70, 62),
     (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-30, 68), (-40, 76), (-58, 75)],
    # South America
    [(-78, 7), (-72, 11), (-60, 9), (-50, 0), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-68, -50), (-70, -55),
     (-75, -40), (-80, -20), (-81, -5), (-79, 2)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (48, 11), (51, 10), (40, -2), (40, -12), (35, -20),
     (32, -29), (25, -34), (18, -35), (15, -27), (12, -18), (9, 4),
     (-8, 5), (-13, 8)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 70), (40, 68), (45, 68),
     (40, 60), (35, 55), (30, 46), (28, 44), (23, 40), (19, 42), (12, 44),
     (8, 44), (3, 42), (0, 39)],
    # Asia
    [(40, 68), (60, 70), (75, 73), (90, 75), (110, 76), (130, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (150, 60), (142, 50),
     (135, 45), (130, 40), (127, 35), (122, 30), (120, 25), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 13),
     (77, 8), (75, 20), (70, 25), (60, 25), (55, 26), (50, 29),
     (48, 30), (44, 29), (40, 32), (38, 36), (36, 36), (35, 42),
     (40, 45), (45, 50), (48, 55), (50, 60)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
]

# manual nudges (dx, dy in px) so close pins do not overlap
PIN_NUDGE = {3: (5, -4), 5: (-4, 5), 1: (0, 0)}


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA)
    def proj(lon, lat):
        px = x0 + (lon + 180) / 360.0 * w
        py = y0 + (75 - lat) / 130.0 * h
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND)
    f_pin = font(8, bold=True)
    f_lab = font(7)
    # label side per pin: default right; left/below/above where the cluster is tight
    LAB_SIDE = {3: "left", 9: "above", 10: "left", 2: "below-right",
                6: "below"}
    for i, (lon, lat, lab) in enumerate(PINS):
        px, py = proj(lon, lat)
        dx, dy = PIN_NUDGE.get(i, (0, 0))
        px += dx
        py += dy
        r = 7
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        num = str(i + 1)
        tw = d.textlength(num, font=f_pin)
        d.text((px - tw / 2, py - 5.5), num, font=f_pin, fill=(255, 255, 255))
        # short label with a white halo so it stays readable in the cluster
        lw = d.textlength(lab, font=f_lab)
        side = LAB_SIDE.get(i + 1, "right")
        if side == "left":
            lx, ly = px - 9 - lw, py - 4
        elif side == "below":
            lx, ly = px - lw / 2, py + 9
        elif side == "below-right":
            lx, ly = px + 2, py + 9
        elif side == "above":
            lx, ly = px - lw / 2, py - 16
        else:
            lx = px + 9 if px + 9 + lw <= x0 + w - 2 else px - 9 - lw
            ly = py - 4
        d.rectangle([lx - 2, ly - 1, lx + lw + 2, ly + 9], fill=(255, 255, 255))
        d.text((lx, ly), lab, font=f_lab, fill=(40, 40, 40))


# ------------------------------------------------------------------- layout
def section_head(d, x, y, text, color=RED):
    f = font(10, bold=True)
    d.text((x, y), text, font=f, fill=color)
    d.line([x, y + 14, x + 992, y + 14], fill=RULE, width=1)
    return y + 18


def draw_feature(d, x, y, w, h, feat, illu):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    illu(d, x + 1, y + 1, 150, h - 2)
    d.line([x + 152, y, x + 152, y + h], fill=RULE, width=1)
    tx = x + 160
    tw = w - 168
    f_tag = font(9, bold=True)
    d.text((tx, y + 5), feat["tag"], font=f_tag, fill=feat["color"])
    f_head = font(15, bold=True)
    lines = wrap(d, feat["headline"], f_head, tw)[:2]
    yy = draw_lines(d, tx, y + 20, lines, f_head, leading=18)
    f_deck = font(10)
    dlines = wrap(d, feat["deck"], f_deck, tw)[:4]
    yy = draw_lines(d, tx, yy + 3, dlines, f_deck, leading=12.5)
    f_src = font(8)
    src = feat["source"] + "  ·  " + feat["label"]
    slines = wrap(d, src, f_src, tw)
    draw_lines(d, tx, y + h - 13 * len(slines) - 4, slines, f_src,
               fill=MUTED, leading=11)


def draw_mini(d, x, y, w, tag, headline, deck):
    f_h = font(10, bold=True)
    f_d = font(9)
    d.text((x, y), tag + "  ", font=f_h, fill=RED)
    tw = d.textlength(tag + "  ", font=f_h)
    hlines = wrap(d, headline, f_h, w - tw)
    yy = draw_lines(d, x + tw, y, hlines[:1], f_h, leading=13)
    dlines = wrap(d, deck, f_d, w)
    yy = draw_lines(d, x, yy + 1, dlines[:1], f_d, fill=(50, 50, 50),
                    leading=11)
    return yy + 4


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)

    # kicker
    f_kick = font(12, bold=True)
    kw = d.textlength(KICKER, font=f_kick)
    kx = (W - kw) / 2
    d.text((kx, 10), KICKER, font=f_kick, fill=INK)
    d.rectangle([kx - 16, 14, kx - 8, 22], fill=RED)
    d.rectangle([kx + kw + 8, 14, kx + kw + 16, 22], fill=RED)

    # masthead
    f_mast = font(46, bold=True)
    mw = d.textlength(MASTHEAD, font=f_mast)
    d.text(((W - mw) / 2, 26), MASTHEAD, font=f_mast, fill=INK)
    f_sub = font(13)
    sw = d.textlength(SUBLINE, font=f_sub)
    d.text(((W - sw) / 2, 78), SUBLINE, font=f_sub, fill=MUTED)
    d.line([16, 96, W - 16, 96], fill=INK, width=2)
    d.line([16, 99, W - 16, 99], fill=INK, width=1)

    # features 2x2
    fw, fh = 488, 134
    for i, feat in enumerate(FEATURES):
        fx = 16 + (i % 2) * (fw + 16)
        fy = 106 + (i // 2) * (fh + 6)
        draw_feature(d, fx, fy, fw, fh, feat, ILLUS[i])

    # minis
    y = section_head(d, 16, 384, "THE DAY IN BRIEF — 12 STORIES")
    col_y = [y, y]
    for i, (tag, head, deck) in enumerate(MINIS):
        col = i % 2
        cx = 16 + col * (488 + 16)
        col_y[col] = draw_mini(d, cx, col_y[col], 488, tag, head, deck)
    print("minis end y:", col_y)

    # world map
    y = section_head(d, 16, 576, "THE WORLD — 12 PINS")
    draw_map(d, 16, y, 992, 86)
    print("map end y:", y + 86)

    # one-liners, 3 columns x 11
    y = section_head(d, 16, 684, "ALSO ON 26 NOVEMBER")
    f_ol = font(7.5)
    ends = []
    for col in range(3):
        cx = 16 + col * (325 + 8)
        cy = y
        for j in range(11):
            n = col * 11 + j
            text = "%d. %s" % (n + 1, ONE_LINERS[n])
            lines = wrap(d, text, f_ol, 325)
            cy = draw_lines(d, cx, cy, lines, f_ol, leading=9)
            cy += 1
        ends.append(cy)
    print("one-liners end y:", ends)

    # UTC timeline strip
    f_tlh = font(10, bold=True)
    d.text((16, 896), "UTC TIMELINE — THURSDAY 26 NOVEMBER", font=f_tlh,
           fill=RED)
    strip = [
        ("EARLY HOURS", "Russia's overnight attack: 113 drones, Kyiv hit"),
        ("MORNING, ASIA", "Markets rebound; BoK raises rate to 3.25%"),
        ("MIDDAY", "EU summit opens; ECB pick announced"),
        ("AFTERNOON", "Kuwait attack; Jazan hit; Gaza 10 killed"),
        ("EVENING, EUROPE", "Europa League; EU summit collapses"),
        ("EVENING, US", "Thanksgiving storms; NFL close games"),
        ("~04:35 UTC", "Bills beat Chiefs 13-10"),
    ]
    line_y = 916
    d.line([24, line_y, W - 24, line_y], fill=RULE, width=2)
    f_tx = font(7)
    slot = (W - 48) / 7
    for i, (tm, tx) in enumerate(strip):
        cx = 24 + slot * i + slot / 2
        d.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=RED)
        lab = tm + " — " + tx
        lines = wrap(d, lab, f_tx, slot - 8)
        draw_lines(d, cx - (slot - 8) / 2, line_y + 7, lines[:2],
                   f_tx, leading=9)
    print("timeline end y:", line_y + 26)

    # date check box
    y = 950
    d.rectangle([16, y, W - 16, y + 40], outline=RED, width=1)
    f_dc = font(8)
    dlines = wrap(d, DATE_CHECK, f_dc, 992 - 20)
    draw_lines(d, 26, y + 4, dlines[:3], f_dc, leading=11)
    print("date check end y:", y + 40)

    # sources footer
    f_src = font(7)
    slines = wrap(d, SOURCES, f_src, 992)
    draw_lines(d, 16, 996, slines[:2], f_src, fill=MUTED, leading=9)
    print("sources end y:", 996 + 9 * len(slines[:2]))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print("saved", out, img.size, size, "bytes")
    return out


if __name__ == "__main__":
    render()
