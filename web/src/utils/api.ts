// axios.ts
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.MODE === "production" ? "/api" : "http://localhost:8000",
  timeout: 10000,
});

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("auth_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
