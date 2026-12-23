// Căutare în limbaj obișnuit, fără diacritice, în denumiri și în termeni uzuali.
export const simplu = (s) => String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
const LEGATURA = new Set("si sau de la in cu pe pentru din un o ca sa al a ale vreau fac deschid am as dori firma pfa srl imi eu care prin".split(" "));
const cuvinte = (s) => simplu(s).split(" ").filter((c) => c && !LEGATURA.has(c));
// Cât din cuvinte este comun de la început: 1 înseamnă identic.
const apropiere = (a, b) => {
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  return i / Math.max(a.length, b.length);
};
// Prinde pluralul, articolul și femininul: zugrav, zugravi; mașină, mașinilor.
const seamana = (a, b) => a === b || (Math.min(a.length, b.length) > 3 && apropiere(a, b) >= 0.62);

export function cauta(intrebare, date, termeni, maxim = 8) {
  const q = cuvinte(intrebare);
  if (!q.length) return [];
  const dupaCod = new Map(date.map((d) => [d.cod, d]));
  const puncte = new Map();
  const adauga = (cod, p, extra) => {
    const v = puncte.get(cod);
    if (!v || p > v.p) puncte.set(cod, { p, ...v?.extra, extra: { ...v?.extra, ...extra } });
  };
  if (/^\d{1,4}$/.test(simplu(intrebare))) {
    const n = simplu(intrebare);
    for (const d of date) {
      if (d.cod === n) adauga(d.cod, 1000);
      else if (d.vechi?.includes(n)) adauga(d.cod, 900, { dinVechi: n });
    }
  }
  for (const t of termeni) {
    let bun = 0;
    for (const f of t.termeni) {
      const w = cuvinte(f);
      const toate = w.every((x) => q.some((y) => seamana(y, x)));
      const exact = w.every((x) => q.includes(x));
      // Un termen care acoperă doar o parte din întrebare valorează mai puțin.
      if (toate) bun = Math.max(bun, (100 * w.length + (exact ? 40 : 0)) * Math.min(1, w.length / q.length));
    }
    if (bun) t.coduri.forEach((c, i) => adauga(c, bun - i, { uzual: true, ...(t.nota ? { nota: t.nota } : {}) }));
  }
  for (const d of date) {
    const w = cuvinte(d.nume);
    const note = q.map((x) => Math.max(0, ...w.filter((y) => seamana(x, y)).map((y) => apropiere(x, y))));
    const g = note.filter(Boolean).length;
    if (g) adauga(d.cod, (60 * note.reduce((s, n) => s + n, 0)) / q.length + (g === q.length ? 25 : 0) - w.length / 10, { partial: g < q.length });
  }
  const lista = [...puncte].map(([cod, v]) => ({ ...dupaCod.get(cod), ...v.extra, puncte: v.p })).sort((a, b) => b.puncte - a.puncte);
  const prag = lista.length ? lista[0].puncte * 0.3 : 0;
  return lista.filter((x) => x.puncte >= prag).slice(0, maxim);
}
