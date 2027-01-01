
from PIL import Image, ImageDraw
import math

WIDTH = 640
HEIGHT = 360
FRAMES = 60

frames = []

for i in range(FRAMES):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#172033")
    draw = ImageDraw.Draw(image)

    # Moving animated ball
    x = 100 + (i * 7) % 440
    y = 180 + math.sin(i * 0.15) * 70

    # Draw the ball
    draw.ellipse(
        (x - 30, y - 30, x + 30, y + 30),
        fill="#ffb347"
    )

    # Add a title
    draw.text(
        (220, 40),
        "MY FIRST 2D ANIMATION",
        fill="white"
    )

    frames.append(image)

# Export animation
frames[0].save(
    "hello_animation.gif",
    save_all=True,
    append_images=frames[1:],
    duration=50,
    loop=0
)

print("Animation created successfully!")
