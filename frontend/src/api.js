import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_URL,
});

export const getTasks    = ()         => api.get("/tasks");
export const createTask  = (task)     => api.post("/tasks", task);
export const completeTask = (taskId)  => api.post(`/tasks/${taskId}/complete`);
export const deleteTask  = (taskId)   => api.delete(`/tasks/${taskId}`);
export const getPetStatus = ()        => api.get("/pet/status");