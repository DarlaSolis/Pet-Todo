import axios from "axios";

const API_URL = "http://192.168.0.106:8000";

const api = axios.create({
  baseURL: API_URL,
});

// ---  Tareas ---

export const getTasks = () => api.get("/tasks");

export const createTask = (task) => api.post("/tasks", task);

export const completeTask = (taskId) => api.post(`/tasks/${taskId}/complete`);

export const deleteTask = (taskId) => api.delete(`/tasks/${taskId}`);

// --- Mascota ---

export const getPetStatus = () => api.get("/pet/status");