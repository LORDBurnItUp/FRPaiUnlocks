/**
 * Discord Service
 * Handles Discord bot interaction and messaging
 */

const { Client, GatewayIntentBits } = require('discord.js');

const DISCORD_TOKEN = process.env.DISCORD_TOKEN;
const DISCORD_GUILD_ID = process.env.DISCORD_GUILD_ID;
const DISCORD_CHANNEL_ID = process.env.DISCORD_CHANNEL_ID;

let client = null;
let isReady = false;

/**
 * Initialize Discord bot client
 */
async function initialize() {
  if (!DISCORD_TOKEN) {
    console.log('Skipping Discord initialization: DISCORD_TOKEN not set');
    return;
  }

  try {
    client = new Client({
      intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent,
      ],
    });

    client.once('ready', () => {
      isReady = true;
      console.log(`🤖 Discord bot logged in as ${client.user.tag}`);
      console.log(`📡 Serving VOXCODE server (Guild ID: ${DISCORD_GUILD_ID})`);
      
      // Send startup message if channel ID is provided
      if (DISCORD_CHANNEL_ID) {
        sendMessage('🚀 SWAGCLAW is now online and connected to VOXCODE!');
      }
    });

    await client.login(DISCORD_TOKEN);
  } catch (error) {
    console.error('Failed to initialize Discord client:', error.message);
  }
}

/**
 * Send a message to the configured Discord channel
 */
async function sendMessage(message) {
  if (!isReady || !client) {
    console.log('Cannot send message: Discord client not ready');
    return false;
  }

  try {
    const channel = await client.channels.fetch(DISCORD_CHANNEL_ID);
    if (channel) {
      await channel.send(message);
      return true;
    } else {
      console.error('Discord channel not found');
      return false;
    }
  } catch (error) {
    console.error('Error sending Discord message:', error.message);
    return false;
  }
}

module.exports = {
  initialize,
  sendMessage,
  isReady: () => isReady,
  getClient: () => client
};
