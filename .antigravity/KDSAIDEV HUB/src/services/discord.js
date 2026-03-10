/**
 * GravityClaw - Discord Bot Service
 * Connects Discord → Antigravity API → OpenClaw agents
 */

const { Client, GatewayIntentBits, Events, REST, Routes, SlashCommandBuilder } = require('discord.js');
const axios = require('axios');

const DISCORD_TOKEN = process.env.DISCORD_TOKEN;
const DISCORD_CLIENT_ID = process.env.DISCORD_CLIENT_ID;
const DISCORD_GUILD_ID = process.env.DISCORD_GUILD_ID;
const DISCORD_CHANNEL_ID = process.env.DISCORD_CHANNEL_ID;
const OPENCLAW_API = process.env.OPENCLAW_API || 'http://localhost:8080';
const SELF_API = `http://localhost:${process.env.PORT || 3000}`;

let client = null;
let isReady = false;

// ─── Slash Commands ──────────────────────────────────────────────────────────

const commands = [
  new SlashCommandBuilder()
    .setName('status')
    .setDescription('GravityClaw + Antigravity system status'),

  new SlashCommandBuilder()
    .setName('ask')
    .setDescription('Ask OpenClaw AI agent anything')
    .addStringOption(opt =>
      opt.setName('prompt').setDescription('Your question or task').setRequired(true)
    ),

  new SlashCommandBuilder()
    .setName('deploy')
    .setDescription('Trigger a deployment or sync action')
    .addStringOption(opt =>
      opt.setName('target').setDescription('What to deploy (site, bot, all)').setRequired(false)
    ),

  new SlashCommandBuilder()
    .setName('db')
    .setDescription('Database status check'),

  new SlashCommandBuilder()
    .setName('agent')
    .setDescription('Control OpenClaw agents')
    .addSubcommand(sub => sub.setName('list').setDescription('List running agents'))
    .addSubcommand(sub =>
      sub.setName('run')
        .setDescription('Run a named agent')
        .addStringOption(opt => opt.setName('name').setDescription('Agent name').setRequired(true))
        .addStringOption(opt => opt.setName('task').setDescription('Task for the agent').setRequired(true))
    ),
].map(cmd => cmd.toJSON());

async function registerCommands() {
  if (!DISCORD_TOKEN || !DISCORD_CLIENT_ID) {
    console.log('⚠ Discord credentials missing — skipping command registration');
    return;
  }
  const rest = new REST({ version: '10' }).setToken(DISCORD_TOKEN);
  const route = DISCORD_GUILD_ID
    ? Routes.applicationGuildCommands(DISCORD_CLIENT_ID, DISCORD_GUILD_ID)
    : Routes.applicationCommands(DISCORD_CLIENT_ID);
  await rest.put(route, { body: commands });
  console.log('✓ GravityClaw slash commands registered');
}

// ─── Command Handlers ────────────────────────────────────────────────────────

async function handleStatus(interaction) {
  await interaction.deferReply();
  try {
    const health = await axios.get(`${SELF_API}/health`);
    await interaction.editReply(
      `**🦞 GravityClaw Status**\n🟢 Antigravity API: online\n🕒 ${health.data.timestamp}\n🤖 OpenClaw: ${OPENCLAW_API}`
    );
  } catch {
    await interaction.editReply('🔴 Antigravity API unreachable');
  }
}

async function handleAsk(interaction) {
  const prompt = interaction.options.getString('prompt');
  await interaction.deferReply();
  try {
    const res = await axios.post(`${OPENCLAW_API}/api/chat`, { message: prompt }, { timeout: 30000 });
    const reply = res.data?.reply || res.data?.message || JSON.stringify(res.data);
    await interaction.editReply(`**🤖 OpenClaw:** ${reply.slice(0, 1900)}`);
  } catch (err) {
    await interaction.editReply(`⚠ OpenClaw not reachable at ${OPENCLAW_API}: ${err.message}`);
  }
}

async function handleDeploy(interaction) {
  const target = interaction.options.getString('target') || 'all';
  await interaction.deferReply();
  try {
    const res = await axios.post(`${SELF_API}/api/sync`, { target });
    await interaction.editReply(`✅ Deploy triggered for **${target}**: ${JSON.stringify(res.data)}`);
  } catch (err) {
    await interaction.editReply(`❌ Deploy failed: ${err.message}`);
  }
}

async function handleDb(interaction) {
  await interaction.deferReply();
  const db = require('./database');
  const connected = db.isConnected();
  await interaction.editReply(`Database connected: **${connected}**`);
}

async function handleAgent(interaction) {
  const sub = interaction.options.getSubcommand();
  await interaction.deferReply();
  try {
    if (sub === 'list') {
      const res = await axios.get(`${OPENCLAW_API}/api/agents`, { timeout: 10000 });
      const list = res.data?.agents?.map(a => `• ${a.name} (${a.status})`).join('\n') || 'No agents found';
      await interaction.editReply(`**OpenClaw Agents:**\n${list}`);
    } else if (sub === 'run') {
      const name = interaction.options.getString('name');
      const task = interaction.options.getString('task');
      const res = await axios.post(`${OPENCLAW_API}/api/agents/${name}/run`, { task }, { timeout: 30000 });
      await interaction.editReply(`🤖 Agent **${name}** started: ${JSON.stringify(res.data).slice(0, 1800)}`);
    }
  } catch (err) {
    await interaction.editReply(`⚠ OpenClaw error: ${err.message}`);
  }
}

const handlers = { status: handleStatus, ask: handleAsk, deploy: handleDeploy, db: handleDb, agent: handleAgent };

// ─── Public API ───────────────────────────────────────────────────────────────

async function sendMessage(message, channelId = DISCORD_CHANNEL_ID) {
  if (!isReady || !client || !channelId) return false;
  try {
    const channel = await client.channels.fetch(channelId);
    await channel.send(message);
    return true;
  } catch (err) {
    console.error('Discord sendMessage error:', err.message);
    return false;
  }
}

async function initialize() {
  if (!DISCORD_TOKEN) {
    console.log('⚠ DISCORD_TOKEN not set — Discord bot disabled');
    return;
  }

  await registerCommands();

  client = new Client({
    intents: [
      GatewayIntentBits.Guilds,
      GatewayIntentBits.GuildMessages,
      GatewayIntentBits.MessageContent,
    ],
  });

  client.once(Events.ClientReady, c => {
    isReady = true;
    console.log(`✓ GravityClaw online as ${c.user.tag}`);
    if (DISCORD_CHANNEL_ID) {
      sendMessage('🦞 **GravityClaw online.** Antigravity + OpenClaw connected and ready.');
    }
  });

  client.on(Events.InteractionCreate, async interaction => {
    if (!interaction.isChatInputCommand()) return;
    const handler = handlers[interaction.commandName];
    if (handler) {
      await handler(interaction).catch(err =>
        console.error(`Command error [${interaction.commandName}]:`, err)
      );
    }
  });

  await client.login(DISCORD_TOKEN);
}

module.exports = { initialize, sendMessage, isReady: () => isReady, getClient: () => client };
