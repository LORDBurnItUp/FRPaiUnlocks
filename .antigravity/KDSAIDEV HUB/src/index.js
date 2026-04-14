/**
 * SWAGCLAW - Main Entry Point
 * Backend API service with specialized AI integrations
 */

require('dotenv').config();
const express = require('express');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Import services
const databaseService = require('./services/database');
const apiService = require('./services/api');
const authService = require('./services/auth');
const discordService = require('./services/discord');

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// API Routes
app.use('/api', apiService.router);

// Start server
async function startServer() {
  try {
    // Connect to database
    await databaseService.connect();
    console.log('✓ Database connected');

    // Initialize auth service
    await authService.initialize();
    console.log('✓ Auth service initialized');

    // Initialize Discord service
    await discordService.initialize();
    console.log('✓ Discord service initializing');

    // Start Express server
    app.listen(PORT, () => {
      console.log(`🚀 SWAGCLAW running on http://localhost:${PORT}`);
    });
  } catch (error) {
    console.error('Failed to start server:', error);
    process.exit(1);
  }
}

// Handle graceful shutdown
process.on('SIGTERM', async () => {
  console.log('SIGTERM received. Shutting down gracefully...');
  await databaseService.disconnect();
  process.exit(0);
});

startServer();
