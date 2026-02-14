import React, { useEffect, useState } from "react";
import api from "../api/axios";

export default function Inventory() {
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("items/")
      .then(res => setItems(res.data))
      .catch(() => setError("Failed to load inventory"))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div style={{ padding: 40 }}>
      <h2>📦 Inventory</h2>

      {loading && <p>Loading inventory...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}

      {!loading && items.length > 0 && (
        <table border="1" cellPadding="10" width="100%">
          <thead>
            <tr>
              <th>Name</th>
              <th>SKU</th>
              <th>Quantity</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {items.map(i => (
              <tr key={i.id}>
                <td>{i.name}</td>
                <td>{i.sku}</td>
                <td>{i.quantity}</td>
                <td>
                  {i.quantity < 50 ? "⚠️ Low" : "✅ OK"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
