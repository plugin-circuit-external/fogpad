"""Sets the labels in FogPad's pictures in Amatic SC:
python3 wclap/lettering.py <the original's resource folder> <AmaticSC-Bold.ttf> <output folder>

Every label is taken out by repeating the background beside it, and drawn again in the same box and colour. All other pixels
stay as they are. Needs Pillow and NumPy."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 16  # drawn this much larger, then reduced
WHITE, BLUE, VERSION = (255, 255, 255), (113, 158, 183), (113, 158, 183)
# text, box of the original's letters (left, top, right, bottom), column with only background, colour
LABELS = [
    ("MIST", (18, 46, 71, 83), 8, WHITE), ("HUE", (308, 46, 350, 82), 300, WHITE), ("MURK", (637, 46, 697, 82), 628, WHITE),
    ("BOTHER", (21, 286, 103, 322), 10, WHITE), ("COMMINGLE", (459, 286, 590, 322), 446, WHITE),
    ("DENSE", (31, 178, 66, 196), 20, WHITE), ("HAZE", (125, 176, 155, 195), 110, WHITE), ("FREEZE", (211, 176, 253, 195), 200, WHITE),
    ("DOSE", (318, 178, 344, 196), 300, WHITE), ("PACE", (407, 177, 435, 195), 395, WHITE), ("OOMPH", (494, 175, 529, 194), 480, WHITE),
    ("WOBBLE", (640, 177, 683, 196), 630, WHITE), ("PRICK", (734, 175, 767, 194), 720, WHITE), ("PRE/POST", (312, 297, 368, 316), 305, WHITE),
    ("DOSE", (36, 432, 63, 450), 20, WHITE), ("PACE", (126, 433, 154, 451), 115, WHITE), ("OOMPH", (210, 431, 245, 450), 200, WHITE),
    ("DRY", (470, 430, 491, 449), 465, WHITE), ("WET", (561, 431, 583, 449), 550, WHITE), ("FOGPAD", (829, 461, 895, 488), 815, BLUE)]


def letters(text, box, size, font, across):
    """the text's coverage (0..1), as high as the box and spread over its width; across: more than S makes strokes narrower"""
    left, right, top, bottom = box[0] * across, box[2] * across, box[1] * S, box[3] * S
    probe = ImageFont.truetype(font, 1000)
    x0, y0, x1, y1 = probe.getbbox(text, anchor="ls")
    f = ImageFont.truetype(font, 1000 * (bottom - top) / (y1 - y0))
    boxes = [f.getbbox(c, anchor="ls") for c in text]
    starts, x = [], 0
    for c, b in zip(text, boxes):
        starts.append(x)
        x += f.getlength(c)
    natural = starts[-1] + boxes[-1][2] - boxes[0][0]
    gap = (right - left - natural) / (len(text) - 1)
    base = bottom - max(b[3] for b in boxes)
    m = Image.new("L", (size[0] * across, size[1] * S))
    draw = ImageDraw.Draw(m)
    for n, c in enumerate(text):
        draw.text((left - boxes[0][0] + starts[n] + n * gap, base), c, font=f, fill=255, anchor="ls")
    return np.asarray(m.resize(size, Image.BOX), float)[..., None] / 255


def relabel(name, labels, folder, font, output, across, strength):
    picture = np.array(Image.open(f"{folder}/{name}").convert("RGB"))
    result = picture.astype(float)
    for text, (left, top, right, bottom), clean, colour in labels:
        l, t, r, b = max(left - 1, 0), max(top - 1, 0), min(right + 1, result.shape[1]), min(bottom + 1, result.shape[0])
        beside = picture[t:b, clean][:, None] if clean is not None else np.zeros((1, 1, 3))
        result[t:b, l:r] = beside
        cover = letters(text, (left, top, right, bottom), (result.shape[1], result.shape[0]), font, across)[t:b, l:r]
        cover = np.minimum(cover * strength, 1)
        result[t:b, l:r] += cover * (np.array(colour) - result[t:b, l:r])
    Image.fromarray(result.round().astype(np.uint8)).save(f"{output}/{name}", optimize=True)


def main(folder, font, output):
    relabel("background.png", LABELS, folder, font, output, 20, 1)
    relabel("version.png", [("1.0.3", (0, 1, 15, 10), None, VERSION)], folder, font, output, 14, 1.25)  # so small that thin strokes would fade


main(*sys.argv[1:])
