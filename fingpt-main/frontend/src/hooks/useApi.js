import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000"; // FastAPI backend URL

export const sendQuery = async (text) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/query`, { params: { text } });
    return response.data;
  } catch (error) {
    console.error("API Error:", error);
    return { error: "Backend not reachable" };
  }
};