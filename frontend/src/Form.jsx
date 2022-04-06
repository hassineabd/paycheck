import React, { useState } from "react";

export default function Form({ onSubmit }) {
  const [brut, setBrut] = useState(3000);
  const [cadre, setCadre] = useState(false);
  const [year, setYear] = useState(2022);
  const [error, setError] = useState(null);

  function submit(e) {
    e.preventDefault();
    if (brut < 0)         return setError("brut doit etre positif");
    if (brut > 1_000_000) return setError("brut trop eleve, verifie l'unite");
    setError(null);
    onSubmit({ brut, cadre, year });
  }

  return (
    <form onSubmit={submit}>
      <label>
        Brut mensuel:
        <input type="number" min="0" value={brut} onChange={e => setBrut(+e.target.value)} />
      </label>
      <label>
        <input type="checkbox" checked={cadre} onChange={e => setCadre(e.target.checked)} />
        Cadre
      </label>
      <label>
        Annee:
        <select value={year} onChange={e => setYear(+e.target.value)}>
          <option value={2020}>2020</option>
          <option value={2021}>2021</option>
          <option value={2022}>2022</option>
        </select>
      </label>
      {error && <div role="alert" style={{ color: "crimson" }}>{error}</div>}
      <button type="submit">Calculer</button>
    </form>
  );
}
