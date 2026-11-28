#!/usr/bin/env python3
"""Pre-composites for W49: whole-photo school composites (W49-02 "Vilken skola skulle du välja?")
and product cards/slides (W49-04 "Julklappar under 160 kr"). Helpers from drafts/2026-W46/compose.py;
output to renderer/assets/media/w49."""
import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("c46", Path(__file__).resolve().parent.parent / "2026-W46" / "compose.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
c.OUT = Path("/home/claude/renderer/assets/media/w49"); c.OUT.mkdir(parents=True, exist_ok=True)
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
P = {
    "herrgardsljus": "produkter/herrgardsljus/herrgardsljus-studio-01.jpg",
    "tryfflar": "produkter/havssaltstryfflar/havssaltstryfflar-studio-02.jpg",
    "olivtval": "produkter/olivtval-handkram/olivtval-handkram-studio-01.jpg",
    "olivolja": "produkter/olivolja/olivolja-studio-01.jpg",
    "mandelskorpor": "produkter/mandelskorpor/mandelskorpor-studio-01.jpg",
}
for n, src in P.items():
    print(c.card(src, n, "post"))
    print(c.product(src, n, "reel", center_y=round(1920 * 0.62)))
