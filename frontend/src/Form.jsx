import React from "react";

export default function Form({ brut, setBrut, cadre, setCadre, year, setYear, onSubmit }) {
  return (
    <form onSubmit={e => { e.preventDefault(); onSubmit(); }}>
      <label>
        Brut mensuel:
        <input type="number" value={brut} onChange={e => setBrut(+e.target.value)} />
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
      <button type="submit">Calculer</button>
    </form>
  );
}
