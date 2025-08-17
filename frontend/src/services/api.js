import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API_BASE_URL = `${BACKEND_URL}/api`;

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('authToken');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('authToken');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth Service
export const authService = {
  register: async (userData) => {
    const response = await api.post('/auth/register', userData);
    if (response.data.token) {
      localStorage.setItem('authToken', response.data.token);
      localStorage.setItem('user', JSON.stringify(response.data.user));
    }
    return response.data;
  },

  login: async (credentials) => {
    const response = await api.post('/auth/login', credentials);
    if (response.data.token) {
      localStorage.setItem('authToken', response.data.token);
      localStorage.setItem('user', JSON.stringify(response.data.user));
    }
    return response.data;
  },

  getProfile: async () => {
    const response = await api.get('/auth/profile');
    return response.data;
  },

  logout: () => {
    localStorage.removeItem('authToken');
    localStorage.removeItem('user');
  },

  getCurrentUser: () => {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },

  isAuthenticated: () => {
    return !!localStorage.getItem('authToken');
  }
};

// Course Service
export const courseService = {
  getModules: async () => {
    const response = await api.get('/courses/modules');
    return response.data.modules;
  },

  getFinalExam: async () => {
    const response = await api.get('/courses/final-exam');
    return response.data.exam;
  },

  getRequirements: async () => {
    const response = await api.get('/courses/requirements');
    return response.data.requirements;
  },

  getModuleQuiz: async (moduleId) => {
    const response = await api.get(`/courses/quiz/${moduleId}`);
    return response.data.questions;
  }
};

// Progress Service
export const progressService = {
  getProgress: async () => {
    const response = await api.get('/user/progress');
    return response.data;
  },

  updateTimeSpent: async (moduleId, timeSpent) => {
    const response = await api.post('/user/progress/time', {
      moduleId,
      timeSpent
    });
    return response.data;
  },

  submitQuiz: async (moduleId, answers, timeSpent) => {
    const response = await api.post('/user/quiz/submit', {
      moduleId,
      answers,
      timeSpent
    });
    return response.data;
  },

  submitFinalExam: async (answers, timeSpent) => {
    const response = await api.post('/user/final-exam/submit', {
      answers,
      timeSpent
    });
    return response.data;
  }
};

// Certificate Service
export const certificateService = {
  getCertificate: async () => {
    const response = await api.get('/certificate/');
    return response.data;
  },

  downloadCertificate: async (certificateId) => {
    const response = await api.get(`/certificate/download/${certificateId}`, {
      responseType: 'blob'
    });
    
    // Create download link
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `certificate_${certificateId}.txt`);
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.URL.revokeObjectURL(url);
    
    return true;
  },

  verifyCertificate: async (certificateId) => {
    const response = await api.post('/certificate/verify', {
      certificateId
    });
    return response.data;
  }
};

export default api;