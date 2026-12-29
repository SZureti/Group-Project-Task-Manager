import { useEffect, useState } from "react";
import { apiRequest, clearToken, getToken } from "./api.js";
import Navbar from "./components/Navbar.jsx";
import AuthPage from "./pages/AuthPage.jsx";
import TasksPage from "./pages/TasksPage.jsx";

export default function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = getToken();
    if (!token) {
      setLoading(false);
      return;
    }

    apiRequest("/users/me/")
      .then((data) => setUser(data))
      .catch(() => clearToken())
      .finally(() => setLoading(false));
  }, []);

  const handleLogout = async () => {
    try {
      await apiRequest("/auth/logout/", { method: "POST" });
    } catch {
      // Ignore errors on logout
    }
    clearToken();
    setUser(null);
  };

  if (loading) {
    return <p style={{ padding: "2rem" }}>Loading...</p>;
  }

  return (
    <div style={{ fontFamily: "system-ui, sans-serif", maxWidth: "800px", margin: "0 auto", padding: "1rem" }}>
      <Navbar user={user} onLogout={handleLogout} />
      {user ? <TasksPage user={user} /> : <AuthPage onAuthSuccess={setUser} />}
    </div>
  );
}
