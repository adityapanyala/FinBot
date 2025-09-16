import axios from "axios";

// API Configuration
const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api/v1";

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem("token");
      localStorage.removeItem("user");
      window.location.href = "/auth";
    }
    return Promise.reject(error);
  }
);

// API endpoints
export const authAPI = {
  register: (userData) => api.post("/auth/register", userData),
  login: (credentials) => api.post("/auth/login-json", credentials),
  getCurrentUser: () => api.get("/auth/me"),
  refreshToken: () => api.post("/auth/refresh"),
};

export const chatAPI = {
  getSessions: () => api.get("/chat/sessions"),
  createSession: (sessionData) => api.post("/chat/sessions", sessionData),
  getConversation: (sessionId) => api.get(`/chat/sessions/${sessionId}`),
  sendMessage: (messageData) => api.post("/chat/message", messageData),
};

export const financialAPI = {
  getProfile: () => api.get("/financial/profile"),
  createProfile: (profileData) => api.post("/financial/profile", profileData),
  updateProfile: (profileData) => api.put("/financial/profile", profileData),
  getGoals: () => api.get("/financial/goals"),
  createGoal: (goalData) => api.post("/financial/goals", goalData),
  getSummary: () => api.get("/financial/summary"),
};

export const userAPI = {
  getProfile: () => api.get("/users/profile"),
  updateProfile: (profileData) => api.put("/users/profile", profileData),
};

export const portfolioAPI = {
  getDashboard: () => api.get("/portfolio/dashboard"),
  getAnalytics: () => api.get("/portfolio/analytics"),
  getInvestments: () => api.get("/portfolio/investments"),
  createInvestment: (investmentData) =>
    api.post("/portfolio/investments", investmentData),
  updateInvestment: (id, investmentData) =>
    api.put(`/portfolio/investments/${id}`, investmentData),
  deleteInvestment: (id) => api.delete(`/portfolio/investments/${id}`),
  getGoals: () => api.get("/portfolio/goals"),
  createGoal: (goalData) => api.post("/portfolio/goals", goalData),
  updateGoal: (id, goalData) => api.put(`/portfolio/goals/${id}`, goalData),
  deleteGoal: (id) => api.delete(`/portfolio/goals/${id}`),
};

// Utility functions
export const handleAPIError = (error) => {
  if (error.response) {
    // Server responded with error status
    const data = error.response.data;

    // Handle Pydantic validation errors
    if (Array.isArray(data.detail)) {
      const errorMessages = data.detail.map((err) => {
        const field = err.loc ? err.loc[err.loc.length - 1] : "field";
        return `${field}: ${err.msg}`;
      });
      return {
        message: errorMessages.join(", "),
        status: error.response.status,
      };
    }

    const message = data?.detail || data?.message || "An error occurred";
    return { message, status: error.response.status };
  } else if (error.request) {
    // Request made but no response
    return {
      message: "No response from server. Please check your connection.",
      status: 0,
    };
  } else {
    // Something else happened
    return {
      message: error.message || "An unexpected error occurred",
      status: -1,
    };
  }
};

// Helper function to format Indian currency
export const formatCurrency = (amount, currency = "INR") => {
  if (typeof amount !== "number") return "₹0";

  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: currency,
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(amount);
};

// Helper function to format percentages
export const formatPercentage = (value) => {
  if (typeof value !== "number") return "0%";
  return `${value.toFixed(1)}%`;
};

export default api;
