export function Topbar() {
  return (
    <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1.5rem" }}>
      <div>
        <p style={{ margin: 0, color: "#64748b", fontSize: "0.85rem" }}>SGAI / Plataforma corporativa</p>
        <strong style={{ fontSize: "1.1rem" }}>Sistema de Gestión de Abastecimiento Inteligente</strong>
      </div>
      <div className="badge" style={{ background: "#dcfce7", color: "#166534" }}>Entra ID Ready</div>
    </header>
  );
}
