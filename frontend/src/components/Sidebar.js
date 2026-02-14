import { Link } from "react-router-dom";

export default function Sidebar() {
  return (
    <div style={{ width: 200, background: "#111", color: "white", padding: 20 }}>
      <h3>Menu</h3>
      <Link style={linkStyle} to="/dashboard">Dashboard</Link>
      <Link style={linkStyle} to="/inventory">Inventory</Link>
      <Link style={linkStyle} to="/risk">Risk</Link>
    </div>
  );
}

const linkStyle = {
  display: "block",
  color: "white",
  textDecoration: "none",
  marginBottom: 10
};
