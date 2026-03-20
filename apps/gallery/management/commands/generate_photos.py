"""
Generate sample abstract art photos for the gallery.
Creates 5 albums with 6 photos each using Pillow.
"""
import random
from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw


ALBUMS = [
    {
        "name": "Abstract Geometry",
        "description": "Mondrian-inspired compositions exploring color and form through bold geometric shapes.",
        "theme": "geometric",
        "featured_indices": [0, 2],
    },
    {
        "name": "Color Fields",
        "description": "Vast planes of flat color that invite the eye to rest and contemplate pure hue.",
        "theme": "colorfield",
        "featured_indices": [1],
    },
    {
        "name": "Minimalist",
        "description": "Single elements set against quiet backgrounds — finding the essential in the reduced.",
        "theme": "minimal",
        "featured_indices": [0, 3],
    },
    {
        "name": "Urban Grid",
        "description": "Architectural rhythms and the geometric language of the built environment.",
        "theme": "urban",
        "featured_indices": [2],
    },
    {
        "name": "Night Sky",
        "description": "Dark cosmic voids punctuated by vivid celestial bodies and scattered starlight.",
        "theme": "cosmos",
        "featured_indices": [0, 1],
    },
]

PHOTO_TITLES = {
    "geometric": [
        "Primary Division", "Segmented Plane", "Red Quarter", "Blue Axis",
        "Yellow Field", "Black Border",
    ],
    "colorfield": [
        "Horizon Line", "Flat Cadmium", "Three Bands", "Warm Threshold",
        "Cool Passage", "Even Split",
    ],
    "minimal": [
        "Single Circle", "Hollow Square", "Three Lines", "White Triangle",
        "Open Form", "Quiet Point",
    ],
    "urban": [
        "Night Windows", "Grid Sector", "City Block", "Lit Cells",
        "Dark Facade", "Amber Row",
    ],
    "cosmos": [
        "Blue Giant", "Red Dwarf", "Binary System", "Nebula Core",
        "Void Scatter", "Pale Orbit",
    ],
}

PHOTO_DESCRIPTIONS = {
    "geometric": "A Mondrian-style composition using flat planes of pure color separated by precise black lines.",
    "colorfield": "Horizontal bands of flat color inspired by the American color field painting movement.",
    "minimal": "A single geometric element on a quiet, neutral ground — space as subject.",
    "urban": "The repetitive grid of urban architecture reduced to light, shadow, and structure.",
    "cosmos": "An abstract interpretation of deep space rendered in flat, luminous color.",
}

THEME_TAGS = {
    "geometric": ["abstract", "geometric", "pattern", "bold"],
    "colorfield": ["abstract", "colorful", "art", "bold"],
    "minimal": ["minimal", "clean", "art", "monochrome"],
    "urban": ["pattern", "dark", "geometric", "urban"],
    "cosmos": ["abstract", "dark", "art", "cosmic"],
}

# Palettes for each theme
PALETTES = {
    "geometric": [
        ["#E63946", "#457B9D", "#1D3557", "#F1FAEE", "#A8DADC"],
        ["#E9C46A", "#F4A261", "#E76F51", "#264653", "#2A9D8F"],
        ["#6D6875", "#B5838D", "#E5989B", "#FFB4A2", "#F9F1F0"],
        ["#3D405B", "#81B29A", "#F2CC8F", "#E07A5F", "#F4F1DE"],
        ["#22223B", "#4A4E69", "#9A8C98", "#C9ADA7", "#F2E9E4"],
        ["#033F63", "#28666E", "#7C9885", "#B5B682", "#FEDC97"],
    ],
    "colorfield": [
        ["#E63946", "#4ECDC4", "#FFFAE0"],
        ["#96CEB4", "#FFEAA7", "#DDA0DD"],
        ["#FF8C00", "#008080", "#F5F5F0"],
        ["#E74C3C", "#3498DB", "#ECF0F1"],
        ["#F39C12", "#8E44AD", "#FAFAF8"],
        ["#E67E22", "#2980B9", "#FBFBF9"],
    ],
    "minimal": [
        {"bg": "#F5F5F0", "fg": "#1A1A2E"},
        {"bg": "#FAFAF8", "fg": "#2C3E50"},
        {"bg": "#F0F0EE", "fg": "#C0392B"},
        {"bg": "#FBF9F7", "fg": "#16213E"},
        {"bg": "#F8F6F4", "fg": "#2C2C54"},
        {"bg": "#FAFAFA", "fg": "#333333"},
    ],
    "urban": [
        {"bg": "#1A1A2E", "fg": "#E2E2E2", "accent": "#E63946"},
        {"bg": "#0D1117", "fg": "#C9D1D9", "accent": "#58A6FF"},
        {"bg": "#2D3436", "fg": "#DFE6E9", "accent": "#FDCB6E"},
        {"bg": "#16213E", "fg": "#E8E8E8", "accent": "#E94560"},
        {"bg": "#0F3460", "fg": "#E0E0E0", "accent": "#533483"},
        {"bg": "#1C1C1C", "fg": "#F0F0F0", "accent": "#FF6B35"},
    ],
    "cosmos": [
        {"bg": "#0D0D1A", "colors": ["#4CC9F0", "#F72585", "#7209B7"]},
        {"bg": "#030014", "colors": ["#00B4D8", "#E63946", "#FFD60A"]},
        {"bg": "#0A0A1A", "colors": ["#48CAE4", "#023E8A", "#ADE8F4"]},
        {"bg": "#050505", "colors": ["#E63946", "#457B9D", "#A8DADC"]},
        {"bg": "#0D1117", "colors": ["#58A6FF", "#F78166", "#3FB950"]},
        {"bg": "#0A0010", "colors": ["#9D4EDD", "#5A189A", "#E0AAFF"]},
    ],
}

SIZES = [
    (1200, 800),
    (800, 1200),
    (1000, 1000),
    (1400, 900),
    (900, 1200),
    (1200, 1000),
]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def generate_geometric(w, h, idx):
    rng = random.Random(idx * 13 + 7)
    palette = PALETTES["geometric"][idx % len(PALETTES["geometric"])]
    bg = palette[-1]
    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    cols = rng.choice([2, 3, 3, 4])
    rows = rng.choice([2, 3, 3, 4])
    line_t = max(4, min(w, h) // 60)

    col_w = w // cols
    row_h = h // rows

    for c in range(cols):
        for r in range(rows):
            color = rng.choice(palette[:-1])
            x0 = c * col_w + line_t
            y0 = r * row_h + line_t
            x1 = (c + 1) * col_w - line_t
            y1 = (r + 1) * row_h - line_t
            if rng.random() < 0.15 and c < cols - 1:
                x1 = (c + 2) * col_w - line_t
            draw.rectangle([x0, y0, x1, y1], fill=color)

    for c in range(1, cols):
        x = c * col_w
        draw.rectangle([x - line_t // 2, 0, x + line_t // 2, h], fill="#0A0A0A")
    for r in range(1, rows):
        y = r * row_h
        draw.rectangle([0, y - line_t // 2, w, y + line_t // 2], fill="#0A0A0A")

    return img


def generate_colorfield(w, h, idx):
    rng = random.Random(idx * 17 + 3)
    colors = PALETTES["colorfield"][idx % len(PALETTES["colorfield"])]
    img = Image.new("RGB", (w, h), colors[0])
    draw = ImageDraw.Draw(img)

    if idx % 2 == 0:
        cut1 = rng.randint(h // 5, 2 * h // 5)
        cut2 = rng.randint(3 * h // 5, 4 * h // 5)
        draw.rectangle([0, 0, w, cut1], fill=colors[0])
        draw.rectangle([0, cut1, w, cut2], fill=colors[1])
        draw.rectangle([0, cut2, w, h], fill=colors[2])
    else:
        cut1 = rng.randint(w // 5, 2 * w // 5)
        cut2 = rng.randint(3 * w // 5, 4 * w // 5)
        draw.rectangle([0, 0, cut1, h], fill=colors[0])
        draw.rectangle([cut1, 0, cut2, h], fill=colors[1])
        draw.rectangle([cut2, 0, w, h], fill=colors[2])

    return img


def generate_minimal(w, h, idx):
    rng = random.Random(idx * 11 + 5)
    config = PALETTES["minimal"][idx % len(PALETTES["minimal"])]
    img = Image.new("RGB", (w, h), config["bg"])
    draw = ImageDraw.Draw(img)

    cx, cy = w // 2, h // 2
    size = min(w, h) // 4
    shapes = ["circle", "square", "lines", "circle", "square", "dot_ring"]
    shape = shapes[idx % len(shapes)]
    lw = max(3, size // 30)

    if shape == "circle":
        draw.ellipse([cx - size, cy - size, cx + size, cy + size],
                     outline=config["fg"], width=lw)
        inner = size // 2
        draw.ellipse([cx - inner, cy - inner, cx + inner, cy + inner],
                     fill=config["fg"])

    elif shape == "square":
        draw.rectangle([cx - size, cy - size, cx + size, cy + size],
                       outline=config["fg"], width=lw)
        inner = size // 2
        draw.rectangle([cx - inner, cy - inner, cx + inner, cy + inner],
                       fill=config["fg"])

    elif shape == "lines":
        for i in range(-3, 4):
            y = cy + i * (size // 3)
            draw.line([cx - size, y, cx + size, y], fill=config["fg"], width=lw)

    elif shape == "dot_ring":
        count = 12
        import math
        for i in range(count):
            angle = 2 * math.pi * i / count
            dx = int(size * math.cos(angle))
            dy = int(size * math.sin(angle))
            dot = size // 8
            draw.ellipse([cx + dx - dot, cy + dy - dot, cx + dx + dot, cy + dy + dot],
                         fill=config["fg"])

    return img


def generate_urban(w, h, idx):
    rng = random.Random(idx * 19 + 2)
    config = PALETTES["urban"][idx % len(PALETTES["urban"])]
    img = Image.new("RGB", (w, h), config["bg"])
    draw = ImageDraw.Draw(img)

    cols, rows = 10, 7
    gap = 5
    cell_w = w // cols
    cell_h = h // rows

    for row in range(rows):
        for col in range(cols):
            x0 = col * cell_w + gap
            y0 = row * cell_h + gap
            x1 = (col + 1) * cell_w - gap
            y1 = (row + 1) * cell_h - gap
            roll = rng.random()
            if roll < 0.12:
                draw.rectangle([x0, y0, x1, y1], fill=config["accent"])
            elif roll < 0.35:
                draw.rectangle([x0, y0, x1, y1], fill=config["fg"])
            elif roll < 0.55:
                dim = tuple(max(0, c + 20) for c in hex_to_rgb(config["bg"]))
                draw.rectangle([x0, y0, x1, y1], fill=dim)
            else:
                draw.rectangle([x0, y0, x1, y1], outline=config["fg"], width=1)

    return img


def generate_cosmos(w, h, idx):
    rng = random.Random(idx * 23 + 11)
    config = PALETTES["cosmos"][idx % len(PALETTES["cosmos"])]
    img = Image.new("RGB", (w, h), config["bg"])
    draw = ImageDraw.Draw(img)

    for _ in range(400):
        x = rng.randint(0, w - 1)
        y = rng.randint(0, h - 1)
        size = rng.choice([0, 0, 0, 0, 1, 1, 2])
        b = rng.randint(100, 255)
        if size == 0:
            draw.point((x, y), fill=(b, b, b))
        else:
            draw.ellipse([x - size, y - size, x + size, y + size], fill=(b, b, b))

    for color_hex in config["colors"]:
        r, g, b = hex_to_rgb(color_hex)
        obj_size = rng.randint(min(w, h) // 10, min(w, h) // 5)
        x = rng.randint(obj_size + 20, w - obj_size - 20)
        y = rng.randint(obj_size + 20, h - obj_size - 20)

        halo = obj_size + obj_size // 2
        draw.ellipse([x - halo, y - halo, x + halo, y + halo],
                     fill=(r // 5, g // 5, b // 5))
        mid_halo = obj_size + obj_size // 4
        draw.ellipse([x - mid_halo, y - mid_halo, x + mid_halo, y + mid_halo],
                     fill=(r // 3, g // 3, b // 3))
        draw.ellipse([x - obj_size, y - obj_size, x + obj_size, y + obj_size],
                     fill=(r, g, b))

    return img


GENERATORS = {
    "geometric": generate_geometric,
    "colorfield": generate_colorfield,
    "minimal": generate_minimal,
    "urban": generate_urban,
    "cosmos": generate_cosmos,
}


class Command(BaseCommand):
    help = "Generate sample abstract-art photos for the gallery"

    def handle(self, *args, **options):
        from apps.gallery.models import Album, Photo, Tag

        if Photo.objects.exists():
            self.stdout.write("Photos already exist — skipping generation.")
            return

        all_tag_names = set()
        for tags in THEME_TAGS.values():
            all_tag_names.update(tags)

        tags_map = {}
        for name in all_tag_names:
            tag, _ = Tag.objects.get_or_create(name=name, defaults={"slug": name})
            tags_map[name] = tag

        for album_data in ALBUMS:
            theme = album_data["theme"]
            album = Album.objects.create(
                name=album_data["name"],
                description=album_data["description"],
            )
            self.stdout.write(f'Album: {album.name}')

            titles = PHOTO_TITLES[theme]
            generator = GENERATORS[theme]

            for i in range(6):
                w, h = SIZES[i]
                img = generator(w, h, i)
                img_io = BytesIO()
                img.save(img_io, "JPEG", quality=93)
                img_io.seek(0)

                title = titles[i]
                is_featured = i in album_data["featured_indices"]
                description = PHOTO_DESCRIPTIONS[theme]

                photo = Photo(
                    title=title,
                    description=description,
                    album=album,
                    is_featured=is_featured,
                )
                photo.image.save(
                    f"{theme}_{i+1:02d}.jpg",
                    ContentFile(img_io.read()),
                    save=True,
                )
                for tag_name in THEME_TAGS[theme]:
                    photo.tags.add(tags_map[tag_name])

                self.stdout.write(f"  + {title} ({w}x{h})")

        self.stdout.write(self.style.SUCCESS("\nAll sample photos generated successfully."))
