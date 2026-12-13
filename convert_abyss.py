from pathlib import Path
from PIL import Image

ABYSS_DIR = Path(__file__).parent / "abyss"

MAPPING = {
    "001": "abyss_l1_m1",
    "002": "abyss_l1_m2",
    "003": "abyss_l1_m3",
    "004": "abyss_l1_boss",
    "005": "abyss_l2_m1",
    "006": "abyss_l2_m2",
    "007": "abyss_l2_m3",
    "008": "abyss_l2_boss",
    "009": "abyss_l3_m1",
    "010": "abyss_l3_m2",
    "011": "abyss_l3_m3",
    "012": "abyss_l3_boss",
}

for num, target_name in MAPPING.items():
    src = ABYSS_DIR / f"{num}.jpeg"
    dst = ABYSS_DIR / f"{target_name}.webp"

    if not src.exists():
        print(f"Faltando: {src}")
        continue

    with Image.open(src) as img:
        img.save(dst, "WEBP", quality=90)

    src.unlink()
    print(f"{src.name} -> {dst.name}")