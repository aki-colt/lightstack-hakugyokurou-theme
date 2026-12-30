"""Build an installable data-only ZIP and a local development catalog."""
import base64
import hashlib
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).parent


def build(dest):
    entry = json.loads((ROOT / "addon.json").read_bytes())
    config = json.loads((ROOT / "plugin/theme.json").read_bytes())
    assert config["version"] == entry["Version"]
    colors = config["contributes"]
    sheet = json.loads((ROOT / "sheet.json").read_bytes())
    sheet["Images"] = {"twig": base64.b64encode((ROOT / "artwork/twig.png").read_bytes()).decode()}
    banner = (ROOT / "assets/header.jpg").read_bytes()
    package = {
        "ID": entry["ID"], "Name": entry["Name"], "Version": entry["Version"],
        "Palette": {"Version": entry["Version"], "Light": colors["light"], "Dark": colors["dark"]},
        "Backgrounds": {"library.header": base64.b64encode(banner).decode(),
                        "library.canvas": base64.b64encode((ROOT / "assets/garden.jpg").read_bytes()).decode()},
        "Light": {"Text": "#372E42", "Muted": "#635567", "Border": "#DFCDD7", "OnAccent": "#FFFFFF"},
        "Dark": {"Text": "#F9EBF4", "Muted": "#C2C0D8", "Border": "#494963", "OnAccent": "#291B32"},
        "Type": {"Display": "serif", "TitleWeight": 600, "TitleSize": 18, "HeadingSize": 26},
        "Icons": {p.stem: base64.b64encode(p.read_bytes()).decode()
                  for p in sorted((ROOT / "assets").glob("*.png"))},
        "Controls": json.loads((ROOT / "controls.json").read_bytes()),
        "Sheet": sheet,
        "Layout": {"Navigation": "inline", "HeaderHeight": 106, "IconSize": 27,
                   "Indicator": 2, "Radius": 2, "FontSize": 16, "Gap": 12,
                   "Cover": "leading", "CoverWidth": 56, "CardBorder": 1,
                   "CardRadius": 2, "CardGap": 12, "Spacing": 4},
    }
    body = json.dumps(package, ensure_ascii=False, separators=(",", ":")).encode()
    if len(banner) > 128 * 1024 or len(body) > 192 * 1024:
        raise ValueError("Package exceeds the theme budget")
    dest.mkdir(parents=True, exist_ok=True)
    for name, file, data in [
        ("Icon", "icon.jpg", (ROOT / "assets/icon.jpg").read_bytes()),
        ("Preview", "preview.jpg", (ROOT / "assets/preview.jpg").read_bytes()),
        ("Package", "theme.json", body)
    ]:
        with (dest / file).open("xb") as f:
            f.write(data)
        entry[name] = {"URL": file, "SHA256": hashlib.sha256(data).hexdigest()}
    archive = dest / ("hakugyokurou-" + entry["Version"] + ".zip")
    with zipfile.ZipFile(archive, "x") as bundle:
        for name, data in [("manifest.json", json.dumps(entry, ensure_ascii=False).encode()), ("theme.json", body)]:
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, data)
    with (dest / "index.json").open("x", encoding="utf-8") as f:
        json.dump({"Schema": 1, "Entries": [entry]}, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
