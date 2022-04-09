import React from "react";

export default function Result({ data }) {
  if (!data) return null;
  return (
    <div>
      <h2>Resultat</h2>
      <p>Brut: <strong>{data.brut.toFixed(2)} EUR</strong></p>
      <p>Net:  <strong>{data.net.toFixed(2)}  EUR</strong></p>
      <table>
        <tbody>
          {data.cotisations.map((c, i) => (
            <tr key={i}><td>{c.name}</td><td>{c.amount.toFixed(2)} EUR</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
