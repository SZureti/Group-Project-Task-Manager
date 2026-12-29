export default function Navbar({ user, onLogout }) {
  return (
    <nav
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        borderBottom: "1px solid #ddd",
        paddingBottom: "0.75rem",
        marginBottom: "1.5rem",
      }}
    >
      <h2 style={{ margin: 0 }}>Task Manager</h2>
      {user ? (
        <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
          <span>
            Signed in as <strong>{user.username}</strong> ({user.email})
          </span>
          <button onClick={onLogout}>Log Out</button>
        </div>
      ) : (
        <span style={{ color: "#666" }}>Not signed in</span>
      )}
    </nav>
  );
}