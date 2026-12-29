import { useState } from "react";

export default function Navbar({ user, onLogout }) {
  const [showAccount, setShowAccount] = useState(false);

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
          <div style={{ position: "relative" }}>
            <button
              aria-expanded={showAccount}
              onClick={() => setShowAccount(!showAccount)}
            >
              Account
            </button>
            {showAccount && (
              <div
                style={{
                  position: "absolute",
                  right: 0,
                  top: "110%",
                  background: "#fff",
                  border: "1px solid #ccc",
                  borderRadius: "14px",
                  padding: "0.75rem 1rem",
                  whiteSpace: "nowrap",
                  textAlign: "left",
                }}
              >
                <p style={{ margin: "0 0 0.25rem" }}>
                  <strong>{user.username}</strong>
                </p>
                <p style={{ margin: 0 }}>{user.email}</p>
              </div>
            )}
          </div>
          <button onClick={onLogout}>Log Out</button>
        </div>
      ) : (
        <span style={{ color: "#666" }}>Not signed in</span>
      )}
    </nav>
  );
}
