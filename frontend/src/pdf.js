// Trigger a server-side PDF render of the current calculation.
export async function downloadPdf({ brut, cadre, year }) {
  const r = await fetch("/pdf", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ brut, cadre, year }),
  });
  if (!r.ok) throw new Error("pdf failed");
  const blob = await r.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `paycheck_${year}_${brut}.pdf`;
  a.click();
  URL.revokeObjectURL(url);
}
