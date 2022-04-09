import React from "react";

export default function Chart({ rows }) {
  if (!rows || rows.length === 0) return null;
  const max = Math.max(...rows.map(r => r.amount));
  const W = 460, H = 240, MARGIN_BOTTOM = 60, BAR = (W - 40) / rows.length - 4;
  return (
    <svg width={W} height={H} role="img" aria-label="cotisations chart">
      <text x={10} y={20} fontSize="11" fill="#666">EUR</text>
      <line x1={20} y1={20} x2={20} y2={H - MARGIN_BOTTOM} stroke="#999" />
      <line x1={20} y1={H - MARGIN_BOTTOM} x2={W - 10} y2={H - MARGIN_BOTTOM} stroke="#999" />
      {rows.map((r, i) => {
        const h = (r.amount / max) * (H - MARGIN_BOTTOM - 20);
        const x = 24 + i * (BAR + 4);
        return (
          <g key={i}>
            <rect x={x} y={H - MARGIN_BOTTOM - h} width={BAR} height={h} fill="#3b82f6" />
            <text
              x={x + BAR / 2}
              y={H - MARGIN_BOTTOM + 12}
              textAnchor="end"
              fontSize="9"
              transform={`rotate(-45 ${x + BAR / 2} ${H - MARGIN_BOTTOM + 12})`}
            >{r.name}</text>
          </g>
        );
      })}
    </svg>
  );
}
