
import pygame
import random
import math
import os
import sys

# ==========================================
# RAiden SHOGUN - CINEMATIC ASCII PORTRAIT
# ==========================================

pygame.init()

WIDTH, HEIGHT = 1000, 1200
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Raiden Shogun | ASCII Digital Art")

clock = pygame.time.Clock()

# Put raiden.jpg in the same folder as this Python file
IMAGE_PATH = os.path.join(os.path.dirname(__file__), "raiden.jpg")

# Colors
BLACK = (0, 0, 0)
PURPLE = (175, 65, 255)
VIOLET = (110, 35, 200)
PINK = (255, 125, 210)
WHITE = (240, 225, 255)

# ASCII characters: dark -> bright
ASCII_CHARS = " .,:;irsXA253hMHGS#9B&@"

# Font
FONT = pygame.font.SysFont("consolas", 9, bold=True)
RAIN_FONT = pygame.font.SysFont("consolas", 13, bold=True)
INFO_FONT = pygame.font.SysFont("consolas", 15)

CELL_W = FONT.size("M")[0]
CELL_H = FONT.get_linesize()

# Image quality
COLUMNS = 105

# Animation settings
running = True
animation = True
zoom = 1.0
rain_speed = 1.0

# ==========================================
# LOAD AND CONVERT IMAGE
# ==========================================

def create_ascii_image(image_path):

    if not os.path.exists(image_path):
        raise FileNotFoundError(
            "Image not found! Put raiden.jpg beside ascii_raiden.py"
        )

    original = pygame.image.load(image_path).convert()

    image_width, image_height = original.get_size()
    aspect_ratio = image_width / image_height

    rows = round(
        COLUMNS * CELL_W / (aspect_ratio * CELL_H)
    )

    small_image = pygame.transform.smoothscale(
        original,
        (COLUMNS, rows)
    )

    ascii_surface = pygame.Surface(
        (COLUMNS * CELL_W, rows * CELL_H),
        pygame.SRCALPHA
    )

    ascii_surface.fill((0, 0, 0, 0))

    print("Generating ASCII portrait...")
    print(f"Resolution: {COLUMNS} x {rows}")

    random.seed(10)

    for y in range(rows):

        for x in range(COLUMNS):

            r, g, b, _ = small_image.get_at((x, y))

            # Calculate brightness
            brightness = (
                0.2126 * r +
                0.7152 * g +
                0.0722 * b
            )

            # Keep very dark areas mostly black
            if brightness < 12:
                continue

            # Choose character based on brightness
            index = int(
                brightness / 255 * (len(ASCII_CHARS) - 1)
            )

            char = ASCII_CHARS[index]

            # Slightly enhance the purple color palette
            red = min(255, int(r * 1.08 + 5))
            green = min(255, int(g * 0.88))
            blue = min(255, int(b * 1.22 + 8))

            # Add a little brightness
            boost = brightness / 255

            red = min(255, int(red * (0.75 + boost * 0.35)))
            green = min(255, int(green * (0.75 + boost * 0.35)))
            blue = min(255, int(blue * (0.75 + boost * 0.35)))

            color = (red, green, blue)

            # Small character variation
            if brightness > 170 and random.random() < 0.08:
                char = random.choice(["@", "#", "%", "&"])

            rendered = FONT.render(char, True, color)

            ascii_surface.blit(
                rendered,
                (x * CELL_W, y * CELL_H)
            )

    return ascii_surface


# ==========================================
# DIGITAL RAIN
# ==========================================

RAIN_CHARACTERS = (
    "01アイウエオカキクケコ"
    "サシスセソタチツテト"
    "紫雷影電"
)

rain = []

for _ in range(75):

    rain.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(-HEIGHT, HEIGHT),
        "speed": random.uniform(80, 240),
        "length": random.randint(4, 13),
        "phase": random.random() * math.pi * 2
    })


def draw_digital_rain(surface, dt, elapsed):

    for stream in rain:

        stream["y"] += stream["speed"] * dt * rain_speed

        if stream["y"] > HEIGHT + 200:
            stream["y"] = random.randint(-500, -50)
            stream["x"] = random.randint(0, WIDTH)

        x = int(stream["x"])
        y = int(stream["y"])

        for i in range(stream["length"]):

            char_y = y - i * 15

            if not (0 <= char_y < HEIGHT):
                continue

            char = random.choice(RAIN_CHARACTERS)

            # Bright head, darker tail
            if i == 0:
                color = (210, 155, 255)
            else:
                fade = max(15, 100 - i * 7)
                color = (
                    fade // 2,
                    fade // 3,
                    fade
                )

            rendered = RAIN_FONT.render(
                char,
                True,
                color
            )

            surface.blit(rendered, (x, char_y))


# ==========================================
# SCANLINES AND GLITCH EFFECT
# ==========================================

def draw_scanlines(surface, elapsed):

    for y in range(0, HEIGHT, 4):

        pygame.draw.line(
            surface,
            (12, 5, 22),
            (0, y),
            (WIDTH, y),
            1
        )

    # Occasional purple glitch line
    if random.random() < 0.035:

        y = random.randint(0, HEIGHT)

        pygame.draw.line(
            surface,
            (65, 20, 100),
            (0, y),
            (WIDTH, y),
            1
        )


# ==========================================
# MAIN PROGRAM
# ==========================================

try:
    ascii_art = create_ascii_image(IMAGE_PATH)

except Exception as error:
    print("ERROR:", error)
    pygame.quit()
    sys.exit()


art_width, art_height = ascii_art.get_size()

# Initial scale to fit the screen
base_scale = min(
    (WIDTH - 80) / art_width,
    (HEIGHT - 100) / art_height
)

elapsed = 0

while running:

    dt = min(clock.tick(60) / 1000, 0.05)
    elapsed += dt

    # ======================================
    # EVENTS
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_SPACE:
                animation = not animation

            elif event.key == pygame.K_r:
                zoom = 1.0

        elif event.type == pygame.MOUSEWHEEL:

            zoom += event.y * 0.05
            zoom = max(0.5, min(2.0, zoom))

    # ======================================
    # BACKGROUND
    # ======================================

    screen.fill(BLACK)

    if animation:
        draw_digital_rain(screen, dt, elapsed)

    # ======================================
    # ASCII PORTRAIT
    # ======================================

    current_scale = base_scale * zoom

    new_width = int(art_width * current_scale)
    new_height = int(art_height * current_scale)

    scaled_art = pygame.transform.scale(
        ascii_art,
        (new_width, new_height)
    )

    art_x = (WIDTH - new_width) // 2
    art_y = (HEIGHT - new_height) // 2

    screen.blit(scaled_art, (art_x, art_y))

    # ======================================
    # PURPLE LIGHT EFFECT
    # ======================================

    glow_alpha = int(
        15 + 10 * math.sin(elapsed * 2)
    )

    glow_surface = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        glow_surface,
        (100, 30, 180, glow_alpha),
        (art_x, art_y, new_width, new_height),
        2
    )

    screen.blit(glow_surface, (0, 0))

    # ======================================
    # SCANLINES
    # ======================================

    draw_scanlines(screen, elapsed)

    # ======================================
    # TITLE AND CONTROLS
    # ======================================

    title = INFO_FONT.render(
        "RAIDEN SHOGUN  //  DIGITAL ASCENSION",
        True,
        PINK
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 18)
    )

    controls = INFO_FONT.render(
        "SPACE: PAUSE   |   MOUSE WHEEL: ZOOM   |   R: RESET   |   ESC: EXIT",
        True,
        (155, 110, 190)
    )

    screen.blit(
        controls,
        (WIDTH // 2 - controls.get_width() // 2, HEIGHT - 30)
    )

    pygame.display.flip()


pygame.quit()
sys.exit()
