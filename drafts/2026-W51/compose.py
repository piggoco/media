#!/usr/bin/env python3
"""Pre-composites for W51: school composites (W51-02, same as W50-02), K1 product slides (W51-03, IG 4:5)
and product cards for the spring Sortimentskarusell (W51-08). Helpers from drafts/2026-W46/compose.py."""
import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("c46", Path(__file__).resolve().parent.parent / "2026-W46" / "compose.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
c.OUT = Path("/home/claude/renderer/assets/media/w51"); c.OUT.mkdir(parents=True, exist_ok=True)
S = [
    ("skolor/spyken-lund.jpg", "Foto: Me. / Wikimedia Commons, CC0", "spyken"),
    ("skolor/kungsholmens-gymnasium-stockholm.jpg", "Foto: Patrick Lönnberg / Wikimedia Commons, CC BY-SA 3.0", "kungsholmen"),
    ("skolor/hvitfeldtska-goteborg.jpg", "Foto: Historiker / Wikimedia Commons, CC BY-SA 3.0", "hvitfeldtska"),
    ("skolor/ostra-real-stockholm.jpg", "Foto: Patrick Lönnberg / Wikimedia Commons, CC BY-SA 3.0", "ostrareal"),
    ("skolor/rudbeckianska-vasteras.jpg", "Foto: Christer Johansson / Wikimedia Commons, CC BY-SA 2.5", "rudbeckianska"),
    ("skolor/katedralskolan-linkoping-1915.jpg", "Foto från 1915, okänd fotograf / Wikimedia Commons (public domain)", "linkoping"),
]
for src, cr, n in S:
    print(c.school(src, cr, n, "reel"))
K1 = {
    "k1-herrgardsljus": "produkter/herrgardsljus/herrgardsljus-studio-01.jpg",
    "k1-olivolja": "produkter/olivolja/olivolja-studio-01.jpg",
    "k1-pepparmix": "produkter/vild-pepparmix/vild-pepparmix-studio-01.jpg",
    "k1-badrumskit": "produkter/haxan-badrumskit/haxan-badrumskit-studio-01.jpg",
}
for n, src in K1.items():
    print(c.product(src, n, "post", center_y=round(1350 * 0.66), width=760))
P = {
    "olivolja": "produkter/olivolja/olivolja-studio-01.jpg",
    "chilisalt": "produkter/havssalt-chili-vitlok/havssalt-chili-vitlok-studio-01.jpg",
    "mandelskorpor": "produkter/mandelskorpor/mandelskorpor-studio-01.jpg",
    "kokskit": "produkter/haxan-kokskit/haxan-kokskit-studio-01.jpg",
    "badrumskit": "produkter/haxan-badrumskit/haxan-badrumskit-studio-01.jpg",
}
for n, src in P.items():
    print(c.card(src, n, "post"))
