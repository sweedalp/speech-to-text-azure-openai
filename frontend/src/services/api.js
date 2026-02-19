import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const speechToTextAPI = {
  // Health check
  healthCheck: async () => {
    const response = await api.get('/health');
    return response.data;
  },

  // Get configuration
  getConfig: async () => {
    const response = await api.get('/config');
    return response.data;
  },

  // Transcribe audio file
  transcribe: async (formData, onUploadProgress) => {
    const response = await api.post('/transcribe', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress,
    });
    return response.data;
  },

  // Validate transcript
  validate: async (transcript, confidence, confidenceThreshold) => {
    const response = await api.post('/validate', {
      transcript,
      confidence,
      confidence_threshold: confidenceThreshold,
    });
    return response.data;
  },

  // Correct transcript
  correct: async (transcript, corrections) => {
    const response = await api.post('/correct', {
      transcript,
      corrections,
    });
    return response.data;
  },
};

export default api;
