"""Construiește docs/index.html."""
import base64
import hashlib
import json
import re
from pathlib import Path


def cu_csp(pagina: str) -> str:
    """Permite doar scripturile paginii, după amprentă, și interzice orice trimitere de date din script."""
    amprente = " ".join(
        "'sha256-" + base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode() + "'"
        for s in re.findall(r'<script type="module">(.*?)</script>', pagina, re.S))
    csp = f"default-src 'none'; script-src {amprente}; style-src 'unsafe-inline'; font-src 'self'; base-uri 'none'; form-action 'none'"
    assert pagina.count("<!--CSP-->") == 1
    return pagina.replace("<!--CSP-->", f'<meta http-equiv="Content-Security-Policy" content="{csp}">')


R = Path(__file__).resolve().parents[1]
j = lambda n: json.loads((R / f"data/{n}.json").read_text(encoding="utf-8"))
js = (R / "src/cauta.mjs").read_text(encoding="utf-8").replace("export ", "")
sablon = (R / "src/pagina.html").read_text(encoding="utf-8")
P = {
    "caen": dict(
        TITLU="Găsește codul CAEN", H1="Ce cod CAEN îți trebuie",
        DESCRIERE="Căutare de coduri CAEN Rev. 3 în limbaj obișnuit, pentru cine deschide un PFA sau SRL. Scrii ce vrei să faci și primești codurile potrivite, cu codul vechi Rev. 2 alături. Pagină albă cu negru și albastru. Se mai numește: nomenclator CAEN, convertor CAEN Rev. 2 în Rev. 3.",
        ACCENT="light-dark(#0a4bd6,#7ea6ff)", INTRO="Scrie cu cuvintele tale ce vrei să faci. Poți scrie și un cod vechi, ca să vezi codul nou.",
        ETICHETA="Ce activitate vei avea?", EXEMPLU="Vreau să deschid un salon de unghii",
        SUBSOL='<p><strong>Doar informativ.</strong> Pagina te ajută să găsești mai repede un cod. Nu este consultanță juridică, fiscală sau contabilă și poate conține greșeli. Verifică codul în nomenclatorul oficial, la ONRC sau cu un contabil înainte să depui actele. <a href="https://github.com/Rhaduxu/coduri-romania/blob/main/DISCLAIMER.md">Condițiile complete</a>.</p><p>Un PFA poate avea cel mult 5 clase CAEN, o întreprindere individuală cel mult 10. La SRL nu există o limită.</p><p>Firmele care mai au coduri Rev. 2 le pot actualiza până la 1 aprilie 2027, potrivit <a href="https://www.onrc.ro/index.php/ro/?id=1824">informării ONRC din 5 octombrie 2026</a>.</p><p>Sursa denumirilor și a corespondențelor: Institutul Național de Statistică (INS), <a href="https://insse.ro/cms/ro/caen">www.insse.ro</a>, prin proiectul caen-romania. Cuvintele uzuale sunt adăugate de noi. Pagină independentă, fără legătură cu INS sau ONRC. Ce scrii rămâne în browserul tău.</p>'),
}
EX = {"caen": ["programator", "cafenea", "magazin online", "Uber", "psiholog", "zugrav", "6201"]}
VID = {"caen": "Nu am găsit nimic. Încearcă un cuvânt mai simplu, de exemplu ce vinzi sau ce repari."}
(R / "docs").mkdir(exist_ok=True)
for n, v in P.items():
    h = sablon
    for k, x in v.items():
        h = h.replace("{{" + k + "}}", x)
    d = json.dumps({"date": j(n), "termeni": j(n + "-termeni"), "exemple": EX[n], "vid": VID[n]}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    h = h.replace("/*DATE*/", d).replace("/*CAUTA*/", js)
    assert "{{" not in h
    (R / "docs/index.html").write_text(cu_csp(h), encoding="utf-8")
    print(n, len(h))
