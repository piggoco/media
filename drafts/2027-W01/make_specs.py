"""Build W01 specs from W53 drafts + December candidates (K6, K7, K8)."""
import re, yaml
from pathlib import Path
D = Path(__file__).resolve().parent; P = D.parent
def cp(src, dst, header, subs=()):
    s = (P / src).read_text(encoding="utf-8")
    s = "\n".join(s.split("\n")[1:])  # drop old header
    s = re.sub(r"output: out/\S+", "output: out/W01/" + dst.replace(".yaml", "") + (".mp4" if "reel" in dst else (".png" if dst.endswith("linkedin.yaml") and "K8" not in src else "")), s)
    for a, b in subs:
        assert a in s, (src, a); s = s.replace(a, b)
    (D / dst).write_text(header + "\n" + s, encoding="utf-8"); yaml.safe_load(s)
cp("2026-W53/2026-W53-01-tiktok.yaml", "2027-W01-01-tiktok.yaml",
   "# 2027-W01-01 · TikTok · Skol-slideshow (Vinnare) · \"Vilken skola skulle du välja?\" · samma spec som W53-01 (ogranskad, aldrig publicerad)")
k6 = [("Sportlov, beror på kommun", "Sportlov, kolla din kommun"), ('"Vecka 7–10"', '"Februari–mars"'),
      ('"Datum du inte får missa i vår"', '"Datum du inte får missa i vår"')]
cp("kandidater-2026-12/K6-datumlista-tiktok.yaml", "2027-W01-02-tiktok.yaml",
   "# 2027-W01-02 · TikTok · K6 Datumlista att spara (Kandidat → Test, post 1) · högskoleprovet 7–14/1 och 10/4 kontrollerat su.se + uu.se 2/1. Sportlov utan veckonummer (gymnasiets lov varierar)", k6)
# IG 4:5 version of K6 (native labels, 0.8x sizes)
s = (D / "2027-W01-02-tiktok.yaml").read_text(encoding="utf-8")
s = s.replace("format: reel", "format: post").replace("out/W01/2027-W01-02-tiktok", "out/W01/2027-W01-02-ig-karusell").replace("sound: auto", "sound: none")
s = re.sub(r"size: (\d\.\d)", lambda m: f"size: {round(float(m.group(1))*0.8, 2)}", s)
s = s.replace("# 2027-W01-02 · TikTok", "# 2027-W01-02 · Instagram-karusell 4:5", 1)
(D / "2027-W01-02-ig-karusell.yaml").write_text(s, encoding="utf-8")
cp("kandidater-2026-12/K7-varlista-tiktok.yaml", "2027-W01-03-tiktok.yaml",
   "# 2027-W01-03 · TikTok · K7 Klassens vårlista (Kandidat → Test, post 1) · veckans tidsaktuella idé (januari, vision board-trenden)",
   [("konfetti-golv.jpg", "konfetti-farg.jpg")])
cp("2026-W53/2026-W53-04-tiktok.yaml", "2027-W01-04-tiktok.yaml",
   "# 2027-W01-04 · TikTok · Studietips (Test på TikTok, post 3, POV-hook) · sista lovhelgen före vårterminen. Inga personer i bild.",
   [("POV: jullovet är snart slut och du har inte öppnat en bok", "POV: lovet är nästan slut och du har inte öppnat en bok")])
cp("2026-W53/2026-W53-04-ig-reel.yaml", "2027-W01-04-ig-reel.yaml",
   "# 2027-W01-04 · Instagram Reel · Studietips (Vinnare på IG Reels) · samma som W53-04 (ogranskad). Tyst spår, låt via API.")
cp("2026-W53/2026-W53-05-ig-karusell.yaml", "2027-W01-05-ig-karusell.yaml",
   "# 2027-W01-05 · Instagram-karusell 4:5 · K1 Per-produkt-förtjänst (Kandidat → Test, post 1) · samma som W53-05. [KONTROLLERA] priser (lista från 2/11)")
cp("kandidater-2026-12/K8-sasongsplan-linkedin.yaml", "2027-W01-06-linkedin.yaml",
   "# 2027-W01-06 · LinkedIn-dokument (PDF) · K8 Vårplan för lagledaren (Kandidat → Test, post 1) · Piggos grafik, siffror endast från 01")
cp("2026-W53/2026-W53-07-fb-reel.yaml", "2027-W01-07-fb-reel.yaml",
   "# 2027-W01-07 · Facebook-video · 3-stegs-förklaring (Test, post 2) · samma som W53-07 (ogranskad)")
cp("2026-W53/2026-W53-08-fb-karusell.yaml", "2027-W01-08-fb-karusell.yaml",
   "# 2027-W01-08 · Facebook-karusell · Säljtips-karusell (Test, post 3) · samma som W53-08 (ogranskad)")
print("ok")
