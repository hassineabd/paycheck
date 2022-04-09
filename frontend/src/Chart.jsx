import React from "react";

// quick svg bar chart, no deps
export default function Chart({ rows }) {
  if (!rows || rows.length === 0) return null;
  const max = Math.max(...rows.map(r => r.amount));
  const W = 400, H = 200, BAR = (W - 40) / rows.length - 4;
  return (
    <svg width={W} height={H} role="img" aria-label="cotisations chart">
      {rows.map((r, i) => {
        const h = (r.amount / max) * (H - 40);
        return (
          <g key={i} transform={`translate(${20 + i * (BAR + 4)}, 0)`}>
            <rect y={H - h - 20} width={BAR} height={h} fill="#3b82f6" />
            <text x={BAR / 2} y={H - 5} textAnchor="middle" fontSize="9">
              {r.name.slice(0, 8)}
            </text>
          </g>
        );
      })}
    </svg>
  );
}
