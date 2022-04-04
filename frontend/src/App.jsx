import React, { useState } from "react";

export default function App() {
  const [brut, setBrut] = useState(3000);
  return (
    <div style={{ padding: 24 }}>
      <h1>paycheck</h1>
      <input type="number" value={brut} onChange={e => setBrut(+e.target.value)} />
    </div>
  );
}
