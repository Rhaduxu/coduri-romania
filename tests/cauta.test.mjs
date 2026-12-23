import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { cauta } from "../src/cauta.mjs";
const j = (n) => JSON.parse(readFileSync(new URL(`../data/${n}.json`, import.meta.url)));
const caen = j("caen"), ct = j("caen-termeni");
const primul = (q, d, t) => cauta(q, d, t)[0]?.cod;

for (const [q, cod] of Object.entries({
  "vreau să fac site-uri și programare": "6210", "Salon de unghii": "9622", "frizer": "9621", "șofer Uber": "4933",
  "deschid o cafenea": "5630", "zugrăveli": "4334", "psihoterapeut": "8693", "Airbnb": "5520", "consultanță IT": "6220",
  "magazin online de haine": "4771", "service auto": "9531", "meditații la matematică": "8559", "fotograf de nuntă": "7420",
  "croitorie": "1421", "albine": "0148", "design interior": "7413", "agent imobiliar": "6831", "montaj aer condiționat": "4322",
  "cultivarea orezului": "0112", "traduceri": "7430", "sală de fitness": "9313", "închiriere apartament": "6820", "6210": "6210",
})) test(`CAEN: ${q} → ${cod}`, () => assert.equal(primul(q, caen, ct), cod));
test("codul vechi 6201 duce la 6210", () => assert.equal(primul("6201", caen, ct), "6210"));
test("fără rezultat la text fără sens", () => assert.deepEqual(cauta("qwxyz", caen, ct), []));
test("potrivirea parțială este marcată", () => {
  const r = cauta("cultivarea bananelor cosmice", caen, ct);
  assert.ok(r.length && r.every((x) => x.partial && !x.uzual));
});
test("fiecare termen uzual duce la coduri existente", () => {
  const coduri = new Set(caen.map((x) => x.cod));
  for (const t of ct) for (const c of t.coduri) assert.ok(coduri.has(c), `${c} (${t.termeni[0]})`);
});
