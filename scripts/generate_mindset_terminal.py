from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

QUOTES = [
    ("You have power over your mind — not outside events.", "Marcus Aurelius"),
    ("Waste no more time arguing what a good man should be. Be one.", "Marcus Aurelius"),
    ("We suffer more often in imagination than in reality.", "Seneca"),
    ("Some things are up to us, and some are not.", "Epictetus"),
    ("First say what you would be; then do what you have to do.", "Epictetus"),
    ("The beginning is the most important part of the work.", "Plato"),
    ("The unexamined life is not worth living.", "Socrates"),
    ("He who has a why to live can bear almost any how.", "Nietzsche (paraphrase)"),
    ("Fall seven times, stand up eight.", "Japanese proverb"),
    ("Fortune favors the bold.", "Latin proverb"),
]

WIDTH, HEIGHT = 1100, 220
BACKGROUND, PANEL, BORDER = "#080d13", "#111a25", "#263545"
GREEN, BLUE, MUTED = "#8be9a1", "#65b8e8", "#8494a7"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "mindset-terminal.gif"


def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationMono-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation2/LiberationMono-Regular.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


FONT = load_font(22)
SMALL = load_font(14)
HEADER = load_font(14, bold=True)


def terminal_frame():
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((5, 5, WIDTH - 5, HEIGHT - 5), radius=12,
                           fill=BACKGROUND, outline=BORDER, width=2)
    draw.rounded_rectangle((6, 6, WIDTH - 6, 42), radius=10, fill=PANEL)
    draw.rectangle((6, 32, WIDTH - 6, 43), fill=PANEL)
    for x, color in ((25, "#ff5f57"), (45, "#febc2e"), (65, "#28c840")):
        draw.ellipse((x - 5, 14, x + 5, 24), fill=color)
    title = "mindset.sh — terminal"
    bounds = draw.textbbox((0, 0), title, font=SMALL)
    draw.text(((WIDTH - (bounds[2] - bounds[0])) / 2, 14),
              title, font=SMALL, fill=MUTED)
    draw.line((6, 43, WIDTH - 6, 43), fill=BORDER, width=1)
    draw.text((30, 62), "root@mindset:~$ ./mindset.sh --next",
              font=HEADER, fill=GREEN)
    draw.text((30, 93), ">", font=FONT, fill=GREEN)
    return image


def main():
    frames, durations = [], []

    frames.append(terminal_frame())
    durations.append(500)

    for number, (quote, author) in enumerate(QUOTES, start=1):
        prefix = f"{number:02d}  "

        # Reveal the quote with a typewriter cursor, two characters per frame.
        positions = list(range(0, len(quote) + 1, 2))
        if positions[-1] != len(quote):
            positions.append(len(quote))

        for position in positions:
            image = terminal_frame()
            draw = ImageDraw.Draw(image)
            visible = prefix + quote[:position]
            draw.text((58, 91), visible, font=FONT, fill=GREEN)
            cursor_x = 58 + draw.textlength(visible, font=FONT) + 2
            draw.rectangle((int(cursor_x), 94, int(cursor_x + 12), 119),
                           fill=GREEN)
            frames.append(image)
            durations.append(80)

        # Hold the completed quote, blinking the cursor.
        for tick in range(12):
            image = terminal_frame()
            draw = ImageDraw.Draw(image)
            visible = prefix + quote
            draw.text((58, 91), visible, font=FONT, fill=GREEN)
            draw.text((58, 137), "— " + author, font=SMALL, fill=BLUE)
            if tick % 2 == 0:
                cursor_x = 58 + draw.textlength(visible, font=FONT) + 2
                draw.rectangle((int(cursor_x), 94, int(cursor_x + 12), 119),
                               fill=GREEN)
            frames.append(image)
            durations.append(100)

        # Clear the line before the next quote starts typing.
        for tick in range(2):
            image = terminal_frame()
            draw = ImageDraw.Draw(image)
            if tick % 2 == 0:
                draw.rectangle((78, 94, 90, 119), fill=GREEN)
            frames.append(image)
            durations.append(100)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    palette = frames[0].quantize(colors=64, method=Image.Quantize.MEDIANCUT)
    indexed = [frame.quantize(palette=palette, dither=Image.Dither.NONE)
               for frame in frames]
    indexed[0].save(
        OUTPUT,
        save_all=True,
        append_images=indexed[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"Generated {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
