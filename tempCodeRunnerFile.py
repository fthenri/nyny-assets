from pathlib import Path
from PIL import Image

DELETAR_PNG = True

pastas_com_webp = {p.parent for p in Path(".").rglob("*") if p.is_file() and p.suffix.lower() == ".webp"}  # alterado: mapeia pastas que já possuem .webp antes de converter

convertidos = 0
for arquivo in sorted(Path(".").rglob("*")):
    if not arquivo.is_file() or arquivo.suffix.lower() != ".png":
        continue
    pasta = arquivo.parent.name
    if not pasta.isdigit() or arquivo.parent in pastas_com_webp:  # alterado: remove teto <= 40 e pula pastas que já têm .webp
        continue

    stem = arquivo.stem
    alvos = [arquivo.with_name(f"{stem}.webp")]
    if not stem.endswith("_battle"):
        alvos.append(arquivo.with_name(f"{stem}_battle.webp"))

    with Image.open(arquivo) as img:
        modo = "RGBA" if ("A" in img.getbands() or "transparency" in img.info) else "RGB"
        img_conv = img.convert(modo)
        for destino in alvos:
            img_conv.save(destino, format="WEBP", quality=85, method=6)
            print(f"OK: {destino}")

    if DELETAR_PNG:
        arquivo.unlink()
    convertidos += 1

print(f"Total de PNGs processados: {convertidos}")