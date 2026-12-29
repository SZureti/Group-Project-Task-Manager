import { useEffect, useState } from "react";
import { apiRequest } from "../api.js";

function EditForm({ item, onSave, onCancel }) {
  const [form, setForm] = useState({
    title: item.title,
    description: item.description || "",
    date_started: item.date_started || "",
    due_date: item.due_date || "",
  });

  const change = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = (e) => {
    e.preventDefault();
    onSave({
      ...form,
      date_started: form.date_started || null,
      due_date: form.due_date || null,
    });
  };

  return (
    <form
      onSubmit={submit}
      style={{ display: "grid", gap: "0.5rem", margin: "0.5rem 0" }}
    >
      <input
        name="title"
        aria-label="Title"
        value={form.title}
        onChange={change}
        required
      />
      <textarea
        name="description"
        aria-label="Description"
        value={form.description}
        onChange={change}
      />
      <label>
        Start:{" "}
        <input
          type="date"
          name="date_started"
          value={form.date_started}
          onChange={change}
        />
      </label>
      <label>
        Due:{" "}
        <input
          type="date"
          name="due_date"
          value={form.due_date}
          onChange={change}
        />
      </label>
      <div>
        <button type="submit">Save</button>{" "}
        <button type="button" onClick={onCancel}>
          Cancel
        </button>
      </div>
    </form>
  );
}

export default function TasksPage() {
  const [tasks, setTasks] = useState([
    {
      id: 1,
      title: "Sample task",
      description: "A description to style",
      completed: false,
      date_started: "2026-12-29",
      due_date: "2027-01-05",
      subtasks: [
        { id: 1, title: "Finished sub-task", completed: true },
        { id: 2, title: "Open sub-task", completed: false },
      ],
    },
  ]);
  const [error, setError] = useState("");

  // New task form state
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dateStarted, setDateStarted] = useState("");
  const [dueDate, setDueDate] = useState("");

  // Sub-task input per task id
  const [subtaskTitles, setSubtaskTitles] = useState({});

  const [editing, setEditing] = useState(null);

  const handleSave = async (url, values) => {
    setError("");
    try {
      await apiRequest(url, { method: "PATCH", body: JSON.stringify(values) });
      setEditing(null);
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const loadTasks = async () => {
    try {
      const data = await apiRequest("/tasks/");
      setTasks(data);
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const handleCreateTask = async (e) => {
    e.preventDefault();
    setError("");
    try {
      await apiRequest("/tasks/", {
        method: "POST",
        body: JSON.stringify({
          title,
          description,
          date_started: dateStarted || null,
          due_date: dueDate || null,
        }),
      });
      setTitle("");
      setDescription("");
      setDateStarted("");
      setDueDate("");
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleToggleTask = async (task) => {
    setError("");
    try {
      await apiRequest(`/tasks/${task.id}/`, {
        method: "PATCH",
        body: JSON.stringify({ completed: !task.completed }),
      });
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleDeleteTask = async (taskId) => {
    setError("");
    try {
      await apiRequest(`/tasks/${taskId}/`, { method: "DELETE" });
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleAddSubtask = async (e, taskId) => {
    e.preventDefault();
    setError("");
    const subTitle = (subtaskTitles[taskId] || "").trim();
    if (!subTitle) return;

    try {
      await apiRequest(`/tasks/${taskId}/subtasks/`, {
        method: "POST",
        body: JSON.stringify({ title: subTitle }),
      });
      setSubtaskTitles((prev) => ({ ...prev, [taskId]: "" }));
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleToggleSubtask = async (taskId, subtask) => {
    setError("");
    try {
      await apiRequest(`/tasks/${taskId}/subtasks/${subtask.id}/`, {
        method: "PATCH",
        body: JSON.stringify({ completed: !subtask.completed }),
      });
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleDeleteSubtask = async (taskId, subtaskId) => {
    setError("");
    try {
      await apiRequest(`/tasks/${taskId}/subtasks/${subtaskId}/`, {
        method: "DELETE",
      });
      loadTasks();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div>
      {error && (
        <div
          style={{
            color: "crimson",
            background: "#ffe6e6",
            padding: "0.75rem",
            marginBottom: "1rem",
          }}
        >
          <strong>Error:</strong> {error}
        </div>
      )}

      <form
        onSubmit={handleCreateTask}
        style={{
          display: "grid",
          gap: "0.5rem",
          padding: "1rem",
          border: "1px solid #ddd",
          marginBottom: "1.5rem",
        }}
      >
        <h3 style={{ margin: 0 }}>New Task</h3>
        <input
          type="text"
          placeholder="Task title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <textarea
          placeholder="Description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <div style={{ display: "flex", gap: "0.75rem" }}>
          <label>
            Start:{" "}
            <input
              type="date"
              value={dateStarted}
              onChange={(e) => setDateStarted(e.target.value)}
            />
          </label>
          <label>
            Due:{" "}
            <input
              type="date"
              value={dueDate}
              onChange={(e) => setDueDate(e.target.value)}
            />
          </label>
        </div>
        <button type="submit">Add Task</button>
      </form>

      <h3>Your Tasks</h3>
      {tasks.length === 0 ? (
        <p style={{ color: "#666" }}>No tasks yet. Create one above!</p>
      ) : (
        tasks.map((task) => (
          <div
            key={task.id}
            style={{
              border: "1px solid #ccc",
              padding: "1rem",
              marginBottom: "1rem",
              background: task.completed ? "#f0fff4" : "#fff",
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
              }}
            >
              <label style={{ fontWeight: "bold", fontSize: "1.1rem" }}>
                <input
                  type="checkbox"
                  checked={task.completed}
                  onChange={() => handleToggleTask(task)}
                />{" "}
                <span
                  style={{
                    textDecoration: task.completed ? "line-through" : "none",
                  }}
                >
                  {task.title}
                </span>
              </label>
              <div>
                <button onClick={() => setEditing(`task-${task.id}`)}>
                  Edit
                </button>{" "}
                <button onClick={() => handleDeleteTask(task.id)}>
                  Delete Task
                </button>
              </div>
            </div>

            {editing === `task-${task.id}` && (
              <EditForm
                item={task}
                onSave={(values) => handleSave(`/tasks/${task.id}/`, values)}
                onCancel={() => setEditing(null)}
              />
            )}

            {task.description && (
              <p style={{ margin: "0.5rem 0" }}>{task.description}</p>
            )}
            <small style={{ color: "#666" }}>
              {task.date_started && `Started: ${task.date_started} `}
              {task.due_date && `| Due: ${task.due_date}`}
            </small>

            <div
              style={{
                marginTop: "0.75rem",
                paddingLeft: "1.25rem",
                borderLeft: "2px solid #eee",
              }}
            >
              <strong>Sub-Tasks</strong>
              {task.subtasks.map((sub) => (
                <div key={sub.id} style={{ marginTop: "0.35rem" }}>
                  <div
                    style={{ display: "flex", justifyContent: "space-between" }}
                  >
                    <label>
                      <input
                        type="checkbox"
                        checked={sub.completed}
                        onChange={() => handleToggleSubtask(task.id, sub)}
                      />{" "}
                      <span
                        style={{
                          textDecoration: sub.completed
                            ? "line-through"
                            : "none",
                        }}
                      >
                        {sub.title}
                      </span>
                    </label>
                    <div>
                      <button onClick={() => setEditing(`sub-${sub.id}`)}>
                        Edit
                      </button>{" "}
                      <button
                        onClick={() => handleDeleteSubtask(task.id, sub.id)}
                      >
                        x
                      </button>
                    </div>
                  </div>
                  {sub.description && (
                    <p style={{ margin: "0.25rem 0" }}>{sub.description}</p>
                  )}
                  <small style={{ color: "#666" }}>
                    {sub.date_started && `Started: ${sub.date_started} `}
                    {sub.due_date && `Due: ${sub.due_date}`}
                  </small>
                  {editing === `sub-${sub.id}` && (
                    <EditForm
                      item={sub}
                      onSave={(values) =>
                        handleSave(
                          `/tasks/${task.id}/subtasks/${sub.id}/`,
                          values,
                        )
                      }
                      onCancel={() => setEditing(null)}
                    />
                  )}
                </div>
              ))}

              <form
                onSubmit={(e) => handleAddSubtask(e, task.id)}
                style={{ display: "flex", gap: "0.5rem", marginTop: "0.5rem" }}
              >
                <input
                  type="text"
                  placeholder="Add a sub-task..."
                  value={subtaskTitles[task.id] || ""}
                  onChange={(e) =>
                    setSubtaskTitles((prev) => ({
                      ...prev,
                      [task.id]: e.target.value,
                    }))
                  }
                />
                <button type="submit">Add</button>
              </form>
            </div>
          </div>
        ))
      )}
    </div>
  );
}
