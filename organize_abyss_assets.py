from pathlib import Path
from PIL import Image, ImageOps

SCENES = {
    1: "abyss_event_vein",
    2: "abyss_event_relic",
    3: "abyss_event_elevator",
    4: "abyss_event_merchant",
    5: "abyss_event_traveler",
}

EMOJIS = {
    6: "AbyssAmberShell",
    7: "AbyssBronzeFeather",
    8: "AbyssPetrifiedSap",
    9: "AbyssHammerShard",
    10: "AbyssGuardianCore",
    11: "AbyssSporeSilk",
    12: "AbyssMistBlade",
    13: "AbyssVenomFang",
    14: "AbyssDenseSpore",
    15: "AbyssColossusCore",
    16: "AbyssBasaltEmber",
    17: "AbyssGlacialSpike",
    18: "AbyssObsidianHorn",
    19: "AbyssVoidShard",
    20: "AbyssSentinelEssence",
    21: "RelicSolar",
    22: "RelicMycelial",
    23: "RelicDeepAbyss",
    24: "EmblemRed",
    25: "EmblemBlue",
    26: "EmblemMoon",
    27: "EquipAmberBuckler",
    28: "EquipSporeCloak",
    29: "EquipVoidRing",
    30: "ItemEscapeRope",
    31: "ItemElevatorFlare",
    32: "AbyssPack",
    33: "AbyssDroppedPack",
    34: "AbyssElevator",
}

EXTENSIONS = (".png", ".jpeg", ".jpg", ".webp")


def find_source(src_dir: Path, num: int) -> Path | None:
    for ext in EXTENSIONS:
        candidate = src_dir / f"{num}{ext}"
        if candidate.exists():
            return candidate
    return None


def main() -> None:
    root = Path(__file__).resolve().parent
    src_dir = root / "output"
    if not src_dir.exists():
        src_dir = root / "abyss" / "output"
    if not src_dir.exists():
        raise SystemExit("Pasta 'output' não encontrada na raiz nem em 'abyss/output'.")

    scenes_dir = root / "abyss"
    emojis_dir = root / "abyss" / "emojis_upload"
    scenes_dir.mkdir(parents=True, exist_ok=True)
    emojis_dir.mkdir(parents=True, exist_ok=True)

    missing = []

    for num, name in SCENES.items():
        src = find_source(src_dir, num)
        if not src:
            missing.append(num)
            continue
        with Image.open(src) as img:
            converted = ImageOps.fit(img.convert("RGB"), (640, 400), Image.Resampling.LANCZOS)
            out = scenes_dir / f"{name}.webp"
            converted.save(out, "WEBP", quality=90, method=6)
            print(f"[CENA]  {src.name} -> {out.relative_to(root)}")

    for num, name in EMOJIS.items():
        src = find_source(src_dir, num)
        if not src:
            missing.append(num)
            continue
        with Image.open(src) as img:
            rgba = img.convert("RGBA")
            rgba.thumbnail((128, 128), Image.Resampling.LANCZOS)
            canvas = Image.new("RGBA", (128, 128))
            offset = ((128 - rgba.width) // 2, (128 - rgba.height) // 2)
            canvas.paste(rgba, offset, rgba)
            out = emojis_dir / f"{name}.png"
            canvas.save(out, "PNG", optimize=True)
            print(f"[EMOJI] {src.name} -> {out.relative_to(root)}")

    if missing:
        print(f"\nArquivos não encontrados: {missing}")
    else:
        print("\nConcluído: 5 cenas em abyss/ e 29 emojis em abyss/emojis_upload/.")


if __name__ == "__main__":
    main()