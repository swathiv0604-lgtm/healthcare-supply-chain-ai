import React, { useEffect, useState } from "react";
import api from "../api/axios";
import { Bar } from "react-chartjs-2";
import "chart.js/auto";

export default function RiskAnalysis() {
  const [risk, setRisk] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("risk-report/")
      .then(res => setRisk(res.data))
      .catch(() => setError("Failed to load risk analysis"))
      .finally(() => setLoading(false));
  }, []);

  const chartData = {
    labels: risk.map(r => r.item),
    datasets: [
      {
        label: "AI Risk Score",
        data: risk.map(r => r.risk?.score ?? 0),
        backgroundColor: "#ff9800",
      },
    ],
  };

  return (
    <div style={{ padding: 40 }}>
      <h2>⚠️ AI Risk Analysis</h2>

      {loading && <p>Running AI analysis...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}

      {!loading && risk.length > 0 && (
        <>
          <Bar data={chartData} />
          <ul style={{ marginTop: 20 }}>
            {risk.map(r => (
              <li key={r.sku}>
                <b>{r.item}</b> → {r.risk.level} risk
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
