#!/usr/bin/env python3
"""Build entry.png: a one-page newspaper front for Friday 27 November 2026.

Six verified photographs are laid out on a 1024x1024 white canvas:
a large headline story across the top, then three rows of two cells,
and a black news ticker along the very bottom edge.
"""

from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
PHOTOS = ROOT / "photos"
OUT = ROOT / "entry.png"

W = 1024
H = 1024
MARGIN = 24
GAP = 12
INK = (18, 18, 18)
PAPER = (255, 255, 255)
ACCENT = (178, 24, 32)
GREY = (92, 92, 92)
RULE = (30, 30, 30)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_photo(name, box_w, box_h):
    """Centre-crop a photo so it fills the box without distortion."""
    img = Image.open(PHOTOS / name).convert("RGB")
    return ImageOps.fit(img, (box_w, box_h), method=Image.LANCZOS)


def wrap(draw, text, fnt, max_w):
    """Word-wrap text to a pixel width, breaking on word boundaries."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_block(draw, xy, title, body, box_w, box_h,
               title_size=21, body_size=15):
    """Draw a headline plus body inside a box, shrinking type if needed."""
    x, y = xy
    while title_size > 13:
        t_font = font(SANS_BOLD, title_size)
        b_font = font(SANS, body_size)
        t_lines = wrap(draw, title, t_font, box_w)
        b_lines = wrap(draw, body, b_font, box_w)
        t_h = len(t_lines) * (title_size + 4)
        b_h = len(b_lines) * (body_size + 5)
        if t_h + 6 + b_h <= box_h:
            break
        title_size -= 1
        body_size -= 1
    cy = y
    for line in t_lines:
        draw.text((x, cy), line, font=t_font, fill=INK)
        cy += title_size + 4
    cy += 2
    for line in b_lines:
        draw.text((x, cy), line, font=b_font, fill=(45, 45, 45))
        cy += body_size + 5
    return cy


def cell(canvas, draw, x, y, w, h, photo, title, body):
    """One news cell: thumbnail on the left, words on the right."""
    thumb_w = 168
    thumb_h = h - 16
    canvas.paste(fit_photo(photo, thumb_w, thumb_h), (x, y + 8))
    text_x = x + thumb_w + 14
    text_w = w - thumb_w - 14
    draw_block(draw, (text_x, y + 6), title, body, text_w, h - 12)


def main():
    canvas = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(canvas)

    # ---- masthead ------------------------------------------------------
    mast = font(SERIF_BOLD, 56)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, 10), title, font=mast, fill=INK)
    draw.line([(MARGIN, 82), (W - MARGIN, 82)], fill=ACCENT, width=4)
    date_font = font(SANS_BOLD, 17)
    date_text = "FRIDAY 27 NOVEMBER 2026"
    dw = draw.textlength(date_text, font=date_font)
    draw.text(((W - dw) / 2, 90), date_text, font=date_font, fill=ACCENT)
    sub_font = font(SANS_ITALIC, 19)
    sub = "US disables a blockade-runner as Black Friday rallies markets"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((W - sw) / 2, 116), sub, font=sub_font, fill=GREY)
    draw.line([(MARGIN, 146), (W - MARGIN, 146)], fill=RULE, width=2)

    # ---- headline story -------------------------------------------------
    top = 158
    head_h = 292
    photo_w = 492
    canvas.paste(fit_photo("hormuz.jpg", photo_w, head_h), (MARGIN, top))
    hx = MARGIN + photo_w + 18
    hw = W - MARGIN - hx
    draw_block(
        draw, (hx, top + 4),
        "US DISABLES BLOCKADE-RUNNER",
        "CENTCOM says a US aircraft disabled the Palau-flagged Pacific "
        "Archer in the Gulf of Oman \u2014 the 15th ship stopped since "
        "spring. Iran says more tankers hit mines on Friday; the JMIC "
        "counts 17 tankers attacked in the strait in November. The mine "
        "claims are unverified.",
        hw, head_h - 8, title_size=34, body_size=18,
    )
    draw.line([(MARGIN, top + head_h + 10),
               (W - MARGIN, top + head_h + 10)], fill=RULE, width=2)

    # ---- two-by-two grid -------------------------------------------------
    col_w = (W - 2 * MARGIN - GAP) // 2
    row_h = 150
    rows_y = [472, 634, 796]
    stories = [
        ("storm.jpg", "STORM WRECKS THANKSGIVING",
         "More than 700,000 homes lost power and 400+ flights were "
         "cancelled. New York's Macy's parade was postponed to "
         "Saturday \u2014 the first postponement in its 100-year history."),
        ("zelensky.jpg", "ZELENSKY: PUTIN 'CAN'T BE A FRIEND'",
         "In a BBC interview he called Putin 'an aggressor and a "
         "killer' and said delays to Patriot missile deliveries "
         "'are people's lives'."),
        ("rally.jpg", "BLACK FRIDAY RALLY",
         "The Nasdaq jumped 2.31% and the S&P 500 1.6% in the half-day "
         "session, memory chips leading. Shanghai soared 3.73% on "
         "Beijing's stabilisation pledge."),
        ("ebola.jpg", "CONGO EBOLA PASSES 12,000 CASES",
         "12,021 confirmed cases and 5,904 deaths \u2014 the second-largest "
         "Ebola outbreak on record. Fighting in the east is hampering "
         "the response."),
        ("kenya.jpg", "CULT LEADER GUILTY OVER 123 MORE DEATHS",
         "A Mombasa court convicted Paul Mackenzie of manslaughter over "
         "123 starvation deaths. He is already serving 200 years for "
         "191 murders."),
    ]
    positions = [
        (MARGIN, rows_y[0]), (MARGIN + col_w + GAP, rows_y[0]),
        (MARGIN, rows_y[1]), (MARGIN + col_w + GAP, rows_y[1]),
        (MARGIN, rows_y[2]),
    ]
    for (photo, ttl, body), (x, y) in zip(stories, positions):
        cell(canvas, draw, x, y, col_w, row_h, photo, ttl, body)
    for y in (rows_y[0] - 10, rows_y[1] - 10, rows_y[2] - 10):
        draw.line([(MARGIN, y), (W - MARGIN, y)], fill=(200, 200, 200), width=1)

    # ---- ALSO TODAY text cell -------------------------------------------
    ax = MARGIN + col_w + GAP
    ay = rows_y[2]
    draw.rectangle([ax, ay + 8, ax + col_w, ay + row_h - 8],
                   outline=ACCENT, width=2)
    draw_block(
        draw, (ax + 16, ay + 20),
        "ALSO TODAY",
        "France slips into a technical recession as Q3 GDP is revised "
        "down to -0.2%.",
        col_w - 32, row_h - 40, title_size=22, body_size=17,
    )

    # ---- bottom ticker ----------------------------------------------------
    tick_y = 962
    draw.rectangle([0, tick_y, W, H], fill=(12, 12, 12))
    ticker = ("SPAIN VOTES SUNDAY: POLLS GIVE PP + VOX A MAJORITY \u2022 "
              "FRANCE IN TECHNICAL RECESSION \u2022 RUSSIA APPROVES "
              "RECORD $609BN DEFENCE BUDGET")
    t_size = 16
    while t_size > 10:
        t_font = font(SANS_BOLD, t_size)
        if draw.textlength(ticker, font=t_font) <= W - 32:
            break
        t_size -= 1
    # fall back to two centred lines if one line still does not fit
    if draw.textlength(ticker, font=t_font) > W - 32:
        halves = textwrap.wrap(ticker, width=64)
        cy = tick_y + 8
        for line in halves[:2]:
            lw = draw.textlength(line, font=t_font)
            draw.text(((W - lw) / 2, cy), line, font=t_font, fill=PAPER)
            cy += t_size + 6
    else:
        tw2 = draw.textlength(ticker, font=t_font)
        draw.text(((W - tw2) / 2, tick_y + (H - tick_y - t_size) // 2),
                  ticker, font=t_font, fill=PAPER)

    canvas.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
