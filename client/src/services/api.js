/**
 * API Service Layer for RandaFrame Client
 * Handles all communication with the RandaFrame API
 */
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

// Create axios instance with default config
const apiClient = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Add request interceptor to include auth token
apiClient.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem('access_token');
        if (token) {
            config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
    },
    (error) => Promise.reject(error)
);

// Add response interceptor for error handling
apiClient.interceptors.response.use(
    (response) => response,
    (error) => {
        if (error.response?.status === 401) {
            // Clear token and redirect to login
            localStorage.removeItem('access_token');
            localStorage.removeItem('user');
            window.location.href = '/login';
        }
        return Promise.reject(error);
    }
);

// Authentication APIs
export const authAPI = {
    register: async (userData) => {
        const response = await apiClient.post('/api/auth/register', userData);
        return response.data;
    },

    login: async (credentials) => {
        const response = await apiClient.post('/api/auth/login', credentials);
        if (response.data.status === 200 && response.data.data.access_token) {
            // Store token and user info
            localStorage.setItem('access_token', response.data.data.access_token);
            localStorage.setItem('user', JSON.stringify(response.data.data.user));
        }
        return response.data;
    },

    logout: () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
    },

    getCurrentUser: () => {
        const userStr = localStorage.getItem('user');
        return userStr ? JSON.parse(userStr) : null;
    },
};

// Wallet APIs
export const walletAPI = {
    getBalance: async (username) => {
        const response = await apiClient.post('/api/wallet/balance', { username });
        return response.data;
    },

    getTransactions: async (username) => {
        const response = await apiClient.post('/api/wallet/transactions', { username });
        return response.data;
    },
};

// NIN Validation APIs
export const ninAPI = {
    verifyNIN: async (username, nin) => {
        const response = await apiClient.post('/api/nin/verify', { username, nin });
        return response.data;
    },
};

export default apiClient;
