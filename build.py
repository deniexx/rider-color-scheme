from pathlib import Path
import zipfile

root = Path(__file__).resolve().parent
src = root / "src"
dist = root / "dist"
version = "0.1.0"
jar_name = f"ppy-colours-islands-{version}.jar"
zip_name = f"ppy-colours-islands-{version}.zip"
plugin_dir = "ppy-colours-islands"

dist.mkdir(exist_ok=True)
jar_path = dist / jar_name
zip_path = dist / zip_name

for path in (jar_path, zip_path):
    if path.exists():
        path.unlink()

with zipfile.ZipFile(jar_path, "w", zipfile.ZIP_DEFLATED) as jar:
    files = [path for path in src.rglob("*") if path.is_file()]
    files.sort(key=lambda p: (p.as_posix() != (src / "META-INF" / "MANIFEST.MF").as_posix(), p.as_posix()))
    for path in files:
        jar.write(path, path.relative_to(src).as_posix())

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(jar_path, f"{plugin_dir}/lib/{jar_name}")

print(f"Built {jar_path}")
print(f"Built {zip_path}")

# Standalone editor color schemes for Settings > Editor > Color Scheme > Import Scheme.
# Rider only imports IntelliJ schemes with the .icls extension (.xml is treated as Eclipse format).
for scheme in sorted((src / "colorSchemes").glob("*.xml")):
    icls_path = dist / f"{scheme.stem}.icls"
    icls_path.write_bytes(scheme.read_bytes())
    print(f"Built {icls_path}")
