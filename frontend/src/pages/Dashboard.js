import React, { useEffect, useState } from "react";
import api from "../api/axios";

export default function Dashboard() {
  const [items, setItems] = useState([]);
  const [risk, setRisk] = useState([]);

  useEffect(() => {
    api.get("items/").then(res => setItems(res.data));
    api.get("risk-report/").then(res => setRisk(res.data));
  }, []);

  const totalItems = items.length;
  const lowStock = items.filter(i => i.quantity < 50).length;
  const highRisk = risk.filter(r => r.risk?.level === "HIGH").length;

  return (
    <div style={{ padding: 40 }}>
      <h1>📊 Supply Chain Dashboard</h1>

      <div style={{ display: "flex", gap: 20, marginTop: 30 }}>
        <Card title="📦 Total Products" value={totalItems} />
        <Card title="📉 Low Stock Items" value={lowStock} />
        <Card title="⚠️ High Risk Items" value={highRisk} />
      </div>
    </div>
  );
}

function Card({ title, value }) {
  return (
    <div
      style={{
        background: "#f5f7fa",
        padding: 30,
        borderRadius: 10,
        width: 220,
        textAlign: "center",
        boxShadow: "0 2px 10px rgba(0,0,0,0.1)"
      }}
    >
      <h3>{title}</h3>
      <h1>{value}</h1>
    </div>
  );
}
