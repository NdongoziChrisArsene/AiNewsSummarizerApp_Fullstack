import axios from "axios";

const API_BASE_URL = "http://192.168.40.209:8000/api"; 

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export const fetchNews = async () => {
  try {
    const response = await api.get("/articles/");
    return response.data;
  } catch (error) {
    console.error("Error fetching news:", error.message)
    throw error;
  }
};

export default api;
