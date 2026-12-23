"""Pregătește data/caen.json din folderul data/ al proiectului leadgenro/caen-romania. Rulare: python3 scripts/date.py CAEN_DIR"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parents[1]
caen_dir = Path(sys.argv[1])
dia = str.maketrans("şţŞŢ", "șțȘȚ")
curat = lambda s: " ".join(s.split()).translate(dia)

vechi = defaultdict(list)
with open(caen_dir / "crosswalk_rev2_rev3.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["rev2"] and r["relation"] != "associated":
            vechi[r["rev3"]].append(r["rev2"])
with open(caen_dir / "caen_rev3.csv", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f)]
caen = [{"cod": r["code"], "nume": curat(r["title_ro"]), "vechi": sorted(set(vechi[r["code"]]))} for r in rows if r["level"] == "class"]
assert len(caen) == 651

(R / "data/caen.json").write_text("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in caen) + "\n]\n", encoding="utf-8")
print(len(caen), "clase")
