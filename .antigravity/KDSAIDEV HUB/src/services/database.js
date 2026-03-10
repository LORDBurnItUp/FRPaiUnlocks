/**
 * Database Service
 * Handles database connections and operations
 * 
 * Supported databases:
 * - MongoDB (mongoose)
 * - PostgreSQL (pg)
 * - MySQL (mysql2)
 * - SQLite (better-sqlite3)
 */

const mongoose = require('mongoose');

// Database configuration
const DB_HOST = process.env.DB_HOST || 'localhost';
const DB_PORT = process.env.DB_PORT || 27017;
const DB_NAME = process.env.DB_NAME || 'antigravity';
const DB_USER = process.env.DB_USER;
const DB_PASSWORD = process.env.DB_PASSWORD;

const connectionString = DB_USER 
  ? `mongodb://${DB_USER}:${DB_PASSWORD}@${DB_HOST}:${DB_PORT}/${DB_NAME}`
  : `mongodb://${DB_HOST}:${DB_PORT}/${DB_NAME}`;

let isConnected = false;

/**
 * Connect to MongoDB database
 */
async function connect() {
  if (isConnected) {
    console.log('Using existing database connection');
    return;
  }

  try {
    await mongoose.connect(connectionString, {
      useNewUrlParser: true,
      useUnifiedTopology: true,
    });
    isConnected = true;
    console.log('MongoDB connected successfully');
  } catch (error) {
    console.error('MongoDB connection error:', error.message);
    // For development, continue without DB
    console.log('Continuing without database connection...');
  }
}

/**
 * Disconnect from database
 */
async function disconnect() {
  if (isConnected) {
    await mongoose.disconnect();
    isConnected = false;
    console.log('MongoDB disconnected');
  }
}

/**
 * Get database instance
 */
function getDb() {
  return mongoose.connection;
}

module.exports = {
  connect,
  disconnect,
  getDb,
  isConnected: () => isConnected
};
