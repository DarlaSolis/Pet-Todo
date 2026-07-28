import { useState } from "react";

function TaskForm({ onAdd }) {
  const [title, setTitle]               = useState("");
  const [frequency, setFrequency]       = useState("diaria");
  const [intervalDays, setIntervalDays] = useState(2);
  const [points, setPoints]             = useState(1);
  const [loading, setLoading]           = useState(false);

  const handleSubmit = async () => {
    if (!title.trim()) return;
    setLoading(true);
    await onAdd({
      title: title.trim(),
      frequency,
      interval_days: frequency === "cada_n_dias" ? intervalDays : null,
      points_reward: points,
    });
    setTitle("");
    setFrequency("diaria");
    setIntervalDays(2);
    setPoints(1);
    setLoading(false);
  };

  return (
    <div className="pixel-box">
      <div className="section-title">▸ NUEVA TAREA</div>

      <div className="form-group">
        <label className="form-label">NOMBRE</label>
        <input
          className="pixel-input"
          type="text"
          placeholder="LEER 30 MIN..."
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
      </div>

      <div className="form-group">
        <label className="form-label">FRECUENCIA</label>
        <select
          className="pixel-select"
          value={frequency}
          onChange={(e) => setFrequency(e.target.value)}
        >
          <option value="diaria">DIARIA</option>
          <option value="semanal">SEMANAL</option>
          <option value="cada_n_dias">CADA N DIAS</option>
        </select>
      </div>

      {frequency === "cada_n_dias" && (
        <div className="form-group">
          <label className="form-label">CADA CUANTOS DIAS?</label>
          <input
            className="pixel-input"
            type="number"
            min="1"
            value={intervalDays}
            onChange={(e) => setIntervalDays(Number(e.target.value))}
          />
        </div>
      )}

      <div className="form-group">
        <label className="form-label">PUNTOS: {points}PT</label>
        <input
          type="range"
          min="1"
          max="5"
          value={points}
          onChange={(e) => setPoints(Number(e.target.value))}
          style={{ width: "100%", accentColor: "#5b3a8a" }}
        />
      </div>

      <button
        className="pixel-btn full"
        onClick={handleSubmit}
        disabled={loading || !title.trim()}
      >
        {loading ? "GUARDANDO..." : "▸ AGREGAR TAREA"}
      </button>
    </div>
  );
}

export default TaskForm;