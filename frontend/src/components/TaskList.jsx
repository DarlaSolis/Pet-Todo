function TaskList({ tasks, onComplete, onDelete }) {
  const freqLabel = (task) => {
    if (task.frequency === "diaria")      return "DIARIA";
    if (task.frequency === "semanal")     return "SEMANAL";
    if (task.frequency === "cada_n_dias") return `CADA ${task.interval_days} DIAS`;
    return task.frequency.toUpperCase();
  };

  return (
    <div className="pixel-box">
      <div className="section-title">▸ MIS TAREAS</div>

      {tasks.length === 0 ? (
        <div className="empty-state">
          NO HAY TAREAS AUN<br />
          AGREGA UNA ABAJO!
        </div>
      ) : (
        tasks.map((task) => (
          <div
            key={task.id}
            className={`task-item ${task.completed_today ? "completed" : ""}`}
          >
            <div style={{ flex: 1 }}>
              <div className={`task-title ${task.completed_today ? "done" : ""}`}>
                {task.completed_today ? "■ " : "□ "}
                {task.title.toUpperCase()}
              </div>
              <div className="task-frequency">
                {freqLabel(task)} • {task.points_reward}PT
              </div>
            </div>

            <div className="task-actions">
              <button
                className="pixel-btn green"
                onClick={() => onComplete(task.id)}
                disabled={task.completed_today}
              >
                {task.completed_today ? "OK" : "DONE"}
              </button>
              <button
                className="pixel-btn red"
                onClick={() => onDelete(task.id)}
              >
                DEL
              </button>
            </div>
          </div>
        ))
      )}
    </div>
  );
}

export default TaskList;