from pathlib import Path
from PIL import Image

DELETAR_PNG = True

convertidos = 0
for arquivo in sorted(Path(".").rglob("*")):
    if not arquivo.is_file() or arquivo.suffix.lower() != ".png":
        continue
    pasta = arquivo.parent.name
    if not (pasta.isdigit() and 0 <= int(pasta) <= 40):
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