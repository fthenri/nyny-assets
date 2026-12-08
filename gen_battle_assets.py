from pathlib import Path
from PIL import Image, ImageOps

WAIFUS_DIR = Path("waifus")
CANVAS_W, CANVAS_H = 640, 400
ART_SIZE = 400
VALID_EXTS = {".webp", ".png", ".jpg", ".jpeg"}

for path in sorted(WAIFUS_DIR.rglob("*")):
    if not path.is_file() or path.suffix.lower() not in VALID_EXTS:
        continue
    if path.stem.endswith("_battle"):
        continue

    out_path = path.with_name(f"{path.stem}_battle.webp")
    with Image.open(path) as img:
        art = ImageOps.fit(img.convert("RGBA"), (ART_SIZE, ART_SIZE), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (CANVAS_W, CANVAS_H))
        canvas.paste(art, ((CANVAS_W - ART_SIZE) // 2, 0), art)
        canvas.save(out_path, format="WEBP", quality=85, method=6)
        print(f"OK: {out_path}")