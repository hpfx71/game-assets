from PIL import Image, ImageDraw

S = 32          # logical grid
SCALE = 16      # 32 * 16 = 512
OUT = 512

# Palette (limited, bright: teal, cyan, white, black + accents)
K = (10, 10, 14, 255)        # black outline
W = (240, 248, 255, 255)     # white
T = (0, 150, 160, 255)       # teal
D = (0, 90, 110, 255)        # dark teal shade
C = (80, 230, 255, 255)      # cyan glow
G = (150, 160, 170, 255)     # gray metal
L = (210, 220, 230, 255)     # light gray
R = (255, 60, 70, 255)       # red light
B = (70, 120, 255, 255)      # blue light
E = (90, 220, 110, 255)      # alien green
Y = (255, 230, 80, 255)      # power-up yellow
O = (255, 140, 40, 255)      # explosion orange
M = (255, 90, 40, 255)       # explosion core red-orange


def new_canvas():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def save(img, name):
    big = img.resize((OUT, OUT), Image.NEAREST)
    big.save(f"/workspace/sprites/{name}")
    print("saved", name)


def outline_rect(d, box, fill, outline=K, width=1):
    d.rectangle(box, fill=fill, outline=outline, width=width)


def heli():
    img, d = new_canvas()
    # main rotor
    d.rectangle((4, 2, 27, 2), fill=K)
    d.rectangle((14, 3, 17, 4), fill=K)
    # mast
    d.rectangle((15, 4, 16, 6), fill=K)
    # tail boom
    d.rectangle((3, 10, 10, 12), fill=T, outline=K)
    # tail fin + tail rotor
    d.rectangle((2, 7, 4, 8), fill=T, outline=K)
    d.rectangle((1, 6, 2, 14), fill=K)
    d.rectangle((2, 8, 3, 12), fill=G)
    # body
    d.rounded_rectangle((9, 7, 23, 14), radius=3, fill=T, outline=K, width=1)
    # metallic highlight
    d.rectangle((11, 8, 18, 9), fill=L)
    # cockpit window
    d.rectangle((19, 8, 22, 11), fill=C, outline=K)
    d.rectangle((20, 9, 21, 10), fill=W)
    # glowing accent stripe
    d.rectangle((10, 13, 22, 13), fill=C)
    # skids
    d.rectangle((12, 15, 13, 17), fill=K)
    d.rectangle((19, 15, 20, 17), fill=K)
    d.rectangle((9, 17, 22, 18), fill=K)
    # nose light
    d.rectangle((23, 10, 23, 11), fill=C)
    return img


def ufo():
    img, d = new_canvas()
    # dome (glass)
    d.ellipse((11, 4, 20, 11), fill=C, outline=K)
    d.ellipse((13, 5, 18, 9), fill=W)
    # saucer body
    d.ellipse((3, 11, 28, 19), fill=G, outline=K)
    d.ellipse((6, 12, 25, 16), fill=L)
    # rim lights (red/blue alternating)
    for i, x in enumerate(range(5, 27, 2)):
        col = R if i % 2 == 0 else B
        d.rectangle((x, 17, x + 1, 18), fill=col)
    # bottom engine glow
    d.ellipse((13, 19, 18, 23), fill=C, outline=K)
    d.ellipse((14, 20, 17, 22), fill=W)
    return img


def alien():
    img, d = new_canvas()
    # helmet
    d.ellipse((10, 5, 21, 13), fill=L, outline=K)
    d.rectangle((10, 11, 21, 13), fill=L, outline=K)
    # head
    d.ellipse((11, 8, 20, 17), fill=E, outline=K)
    # big eyes
    d.ellipse((13, 10, 15, 14), fill=K)
    d.ellipse((16, 10, 18, 14), fill=K)
    d.rectangle((14, 11, 14, 12), fill=W)
    d.rectangle((17, 11, 17, 12), fill=W)
    # body / outfit
    d.rectangle((12, 18, 19, 24), fill=T, outline=K)
    d.rectangle((12, 21, 19, 21), fill=C)
    # arms
    d.rectangle((10, 19, 11, 22), fill=E, outline=K)
    d.rectangle((20, 19, 21, 22), fill=E, outline=K)
    # legs
    d.rectangle((13, 25, 14, 27), fill=K)
    d.rectangle((17, 25, 18, 27), fill=K)
    return img


def powerup():
    img, d = new_canvas()
    cx, cy = 15, 15
    # glow
    d.ellipse((9, 9, 22, 22), fill=C)
    d.ellipse((11, 11, 20, 20), fill=W)
    # star
    star = [(cx, 6), (17, 12), (23, 13), (18, 17), (20, 24), (cx, 19),
            (11, 24), (13, 17), (8, 13), (14, 12)]
    d.polygon(star, fill=Y, outline=K)
    d.polygon([(cx, 9), (16, 12), (21, 13), (17, 16), (18, 21), (cx, 18),
               (12, 21), (13, 16), (9, 13), (15, 12)], fill=W)
    return img


def hit_effect():
    img, d = new_canvas()
    cx, cy = 15, 15
    # spark cross
    d.line((cx, 4, cx, 27), fill=W, width=2)
    d.line((4, cy, 27, cy), fill=W, width=2)
    d.line((8, 8, 23, 23), fill=C, width=2)
    d.line((23, 8, 8, 23), fill=C, width=2)
    d.ellipse((12, 12, 19, 19), fill=Y, outline=W)
    # spark tips
    for x, y in [(cx, 3), (cx, 28), (3, cy), (28, cy), (7, 7), (24, 7),
                 (7, 24), (24, 24)]:
        d.rectangle((x, y, x + 1, y + 1), fill=W)
    return img


def explosion():
    img, d = new_canvas()
    # outer blast
    d.ellipse((5, 7, 26, 25), fill=O, outline=K)
    d.ellipse((8, 5, 23, 27), fill=O)
    # mid
    d.ellipse((9, 10, 22, 22), fill=Y)
    # core
    d.ellipse((12, 13, 19, 19), fill=W)
    # jagged spikes
    for pts in [[(15, 2), (16, 8), (14, 8)], [(2, 15), (8, 16), (8, 14)],
                [(29, 15), (23, 16), (23, 14)], [(15, 29), (16, 24), (14, 24)]]:
        d.polygon(pts, fill=O, outline=K)
    return img


save(heli(), "heli.png")
save(ufo(), "ufo.png")
save(alien(), "alien.png")
save(powerup(), "powerup.png")
save(hit_effect(), "hit_effect.png")
save(explosion(), "explosion.png")
