// api typed wrappers (jsdoc types so editors can autocomplete)

/**
 * @typedef {object} Cotisation
 * @property {string} name
 * @property {number} amount
 *
 * @typedef {object} CalcResult
 * @property {number} year
 * @property {number} brut
 * @property {boolean} cadre
 * @property {Cotisation[]} cotisations
 * @property {number} total
 * @property {number} net
 */

const BASE = import.meta.env.VITE_API_BASE || "";

/** @returns {Promise<CalcResult>} */
export async function calc({ brut, cadre, year }) {
  const r = await fetch(`${BASE}/calc`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ brut, cadre, year }),
  });
  if (!r.ok) throw new Error(`API ${r.status}`);
  return r.json();
}
