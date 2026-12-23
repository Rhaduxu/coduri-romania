# coduri-romania

Găsește codul CAEN Rev. 3 scriind cu cuvintele tale ce vrei să faci: „vreau să deschid un salon de unghii” → `9622`.

**[Deschide căutarea](https://rhaduxu.github.io/coduri-romania/)**

> **Doar informativ.** Nu este consultanță juridică, fiscală sau contabilă. Verifică codul la sursa oficială înainte să depui acte. Vezi [DISCLAIMER.md](DISCLAIMER.md).

## Ce conține

| Fișier | Conținut |
|---|---|
| `data/caen.json` | Cele 651 de clase CAEN Rev. 3, cu codurile Rev. 2 corespunzătoare |
| `data/caen-termeni.json` | Cuvinte uzuale legate de coduri: „frizer”, „Airbnb”, „meditații” |
| `src/cauta.mjs` | Căutarea, fără dependențe |

## Contribuie, fără să programezi

Ai căutat ceva și nu ai găsit codul bun? [Propune un termen](https://github.com/Rhaduxu/coduri-romania/issues/new?template=termen.yml). Durează un minut.

Dacă vrei să modifici direct, adaugă o linie în `data/caen-termeni.json`:

```json
{"termeni": ["frizer", "frizerie", "coafor"], "coduri": ["9621"]}
```

Primul cod este cel mai potrivit. Apoi rulează:

```bash
node --test
python3 scripts/build.py
```

## Surse și licențe

- Denumiri și corespondențe: Institutul Național de Statistică, [www.insse.ro](https://insse.ro/cms/ro/caen), sub Licența pentru o Guvernare Deschisă (OGL-ROU-1.0). Au fost prelucrate de [caen-romania](https://github.com/leadgenro/caen-romania). Noi am uniformizat diacriticele și am păstrat doar clasele.
- Codul și termenii uzuali: licența MIT.
