import { useState, useEffect } from "react";
import Pet from "./components/Pet";
import TaskList from "./components/TaskList";
import TaskForm from "./components/TaskForm";
import {
  getTasks,
  createTask,
  completeTask,
  deleteTask,
  getPetStatus,
} from "./api";
import "./styles/app.css";

function App() {
  const [tasks, setTasks]                 = useState([]);
  const [pet, setPet]                     = useState(null);
  const [rewardMessage, setRewardMessage] = useState("");
  const [loading, setLoading]             = useState(true);

  // Carga inicial: tareas y estado de la mascota
  useEffect(() => {
    loadAll();
  }, []);

  const loadAll = async () => {
    try {
      const [tasksRes, petRes] = await Promise.all([
        getTasks(),
        getPetStatus(),
      ]);
      setTasks(tasksRes.data);
      setPet(petRes.data);
    } catch (err) {
      console.error("Error cargando datos:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleComplete = async (taskId) => {
    try {
      const res = await completeTask(taskId);
      const { pet: newPet, tasks_completed_today } = res.data;

      // Actualizar mascota
      setPet(newPet);

      // Mensaje de recompensa según el mood
      if (newPet.mood === "euforico") {
        showReward("🎉 ¡Nina está eufórica! ¡Completaste 3 tareas!");
      } else {
        showReward(`⭐ ¡Bien hecho! Nina subió de felicidad`);
      }

      // Refrescar lista de tareas para actualizar completed_today
      const tasksRes = await getTasks();
      setTasks(tasksRes.data);
    } catch (err) {
      console.error("Error completando tarea:", err);
    }
  };

  const handleAdd = async (taskData) => {
    try {
      await createTask(taskData);
      const tasksRes = await getTasks();
      setTasks(tasksRes.data);
    } catch (err) {
      console.error("Error creando tarea:", err);
    }
  };

  const handleDelete = async (taskId) => {
    try {
      await deleteTask(taskId);
      setTasks((prev) => prev.filter((t) => t.id !== taskId));
    } catch (err) {
      console.error("Error eliminando tarea:", err);
    }
  };

  const showReward = (message) => {
    setRewardMessage(message);
    setTimeout(() => setRewardMessage(""), 3000);
  };

  if (loading) {
    return (
      <div className="app">
        <h1>🐱 Pet Todo</h1>
        <div className="card" style={{ textAlign: "center" }}>
          Cargando...
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <h1>🐱 Pet Todo</h1>

      <div className="card">
        <Pet pet={pet} rewardMessage={rewardMessage} />
      </div>

      <TaskList
        tasks={tasks}
        onComplete={handleComplete}
        onDelete={handleDelete}
      />

      <TaskForm onAdd={handleAdd} />
    </div>
  );
}

export default App;