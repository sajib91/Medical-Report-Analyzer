import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api/v1'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add request interceptor
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Add response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const reportService = {
  uploadReport: (formData) => api.post('/reports/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  getUserReports: (userId, skip = 0, limit = 10) =>
    api.get(`/reports/user/${userId}?skip=${skip}&limit=${limit}`),
  getReport: (reportId) => api.get(`/reports/${reportId}`),
  getHealthAssessment: (reportId) => api.get(`/reports/${reportId}/analysis`),
  deleteReport: (reportId) => api.delete(`/reports/${reportId}`),
}

export const userService = {
  register: (userData) => api.post('/users/register', userData),
  getUser: (userId) => api.get(`/users/${userId}`),
  updateUser: (userId, userData) => api.put(`/users/${userId}`, userData),
  deleteUser: (userId) => api.delete(`/users/${userId}`),
}

export const healthService = {
  getStatus: () => api.get('/health/status'),
  getReadiness: () => api.get('/health/ready'),
}

export default api
