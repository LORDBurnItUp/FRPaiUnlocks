/**
 * API Service
 * Handles external API calls and integrations
 * 
 * Supported integrations:
 * - REST APIs
 * - GraphQL endpoints
 * - Webhooks
 */

const axios = require('axios');
const discordService = require('./discord');

const API_BASE_URL = process.env.API_BASE_URL || 'https://api.example.com';
const API_KEY = process.env.API_KEY;
const API_TIMEOUT = process.env.API_TIMEOUT || 10000;

// Create axios instance with defaults
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
    ...(API_KEY && { 'Authorization': `Bearer ${API_KEY}` })
  }
});

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('API Request Error:', error.message);
    return Promise.reject(error);
  }
);

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    console.log(`API Response: ${response.status} from ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('API Response Error:', error.message);
    return Promise.reject(error);
  }
);

/**
 * Generic GET request
 */
async function get(endpoint, params = {}) {
  return apiClient.get(endpoint, { params });
}

/**
 * Generic POST request
 */
async function post(endpoint, data = {}) {
  return apiClient.post(endpoint, data);
}

/**
 * Generic PUT request
 */
async function put(endpoint, data = {}) {
  return apiClient.put(endpoint, data);
}

/**
 * Generic DELETE request
 */
async function remove(endpoint) {
  return apiClient.delete(endpoint);
}

// Example: Create Express router with routes
const express = require('express');
const router = express.Router();

// Example API route
router.get('/data', async (req, res) => {
  try {
    const response = await get('/data');
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Example: Post data to external API
router.post('/sync', async (req, res) => {
  try {
    const response = await post('/sync', req.body);
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Discord notification route
router.post('/notify', async (req, res) => {
  try {
    const { message } = req.body;
    if (!message) {
      return res.status(400).json({ error: 'Message is required' });
    }
    const success = await discordService.sendMessage(message);
    if (success) {
      res.json({ status: 'sent' });
    } else {
      res.status(500).json({ error: 'Failed to send message' });
    }
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = {
  apiClient,
  get,
  post,
  put,
  remove,
  router
};
