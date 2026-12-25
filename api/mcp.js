import BENCHMARK_EVIDENCE from "../lib/benchmark-evidence.js";
import { attachHeaders, problemResponse, takeRateLimit } from "../lib/public-api.js";

const PROTOCOLS = ["2025-11-25", "2025-06-18", "2026-07-28"];
const SERVER = { name: "heliox-docs", title: "Heliox OS Documentation", version: "1.0.0" };
const SITE = "https://www.helioxos.dev";

const DOCUMENTS = [
  ["Product overview", "/index.html.md", "Installation, architecture, capability, privacy, and release overview."],
  ["What is new in 0.18", "/release-0-18.md", "The choice of apps Heliox may read, one clarifying question, task costs and limits, dropped documents, speech recognition in its own process, WASAPI, system schedules, installers per system, code-signing status, upgrading, and known limits."],
  ["Release 0.17", "/release-0-17.md", "The previous release. Real-time conversation and measured response times, live companion, approval cards, undo, and background-job limits."],
  ["Frequently asked questions", "/faq.md", "What it is, cost, safety, offline use, systems, installer warnings, models, voice, undo, receipts, privacy, upgrading, and troubleshooting."],
  ["How to make an AI agent ask before it acts", "/ai-agent-approval-and-undo.md", "How to make any agent ask first, what a Heliox approval card says, what can and cannot be undone, and receipts."],
  ["Download Heliox OS", "/download.md", "File links and sizes per system, unsigned-installer warnings, checksums and first-run download sizes."],
  ["A local AI assistant for your computer", "/local-ai-assistant.md", "What stays on the computer with a local model, what needs a network, setup with Ollama, and what works without a model."],
  ["Local MCP server to control your computer", "/mcp-server-control-computer.md", "Set-up with uvx pilot-daemon mcp, nine tools, what needs approval, what it cannot do, and how it differs from this public documentation server."],
  ["Choose which apps an AI assistant may read", "/choose-which-apps-ai-can-read.md", "The three answers, what is never read, where the window name and title go, and limits per system."],
  ["Live companion", "/live-companion.md", "What it notices, how to choose the apps it may read, where the window name goes, and its scripted test with simulated typists."],
  ["Open-source computer use agents compared", "/open-source-computer-use-agents.md", "OpenClaw, UI-TARS Desktop, Cua, Agent S, OpenAdapt and Heliox OS by system, licence, approvals, undo and status, from their own pages, read 23 December 2026. Published by Heliox."],
  ["Heliox OS vs OpenClaw", "/heliox-vs-openclaw.md", "Where each runs, approval defaults, isolation, undo, models and size, using OpenClaw's README and documentation read 23 December 2026."],
  ["Claude Cowork alternative", "/claude-cowork-alternative.md", "Systems, plans, models, approvals and undo, using Anthropic's help article read 23 December 2026."],
  ["Identity", "/what-is-heliox-os.md", "What Heliox OS is and is not, name disambiguation, current release, systems, and limits."],
  ["Capability catalog", "/capabilities.json", "Generated action types, permissions, providers, platforms, and verification coverage."],
  ["Evidence and limitations", "/proof.md", "Measured latency, the built-in command suite, CI links, hardware boundaries, and closed regressions."],
  ["Changelog", "/changelog.md", "Versioned release milestones generated from the daemon changelog."],
  ["Cost", "/cost.md", "Free software, what a task has cost and how to limit it, provider charges for your own model key, local model costs, and hardware."],
  ["Security overview", "/whitepaper.html.md", "Is it safe: permission tiers, reviewers, approval cards, undo, what is refused, audit, and limits."],
  ["Privacy", "/privacy.html.md", "Which apps Heliox may read by itself, where the window name and title go, local records including undo copies, task receipts, the opt-in activity timeline, to-dos, habits, snippets, memory-only clipboard history, and the live companion; generated passwords, providers, credentials, sensors, and telemetry boundaries."],
  ["Voice control", "/voice-control.md", "Real-time spoken conversation, click-only approval, continuous listening, built-in commands such as undo, reminders, to-dos, watchers, habits, and quick answers, speech, approvals, and device limits."],
  ["Browser and applications", "/browser-app-control.md", "Target resolution, execution, verification, and failure boundaries."],
  ["Gesture and gaze", "/gesture-gaze-control.md", "On-device signals, temporal checks, calibration, and camera limits."],
  ["Autonomous workflows", "/autonomous-workflows.md", "Durable jobs, bounded parallelism, interruptions, and supervision."],
  ["Plugin marketplace", "/plugin-marketplace.md", "Moderation, package integrity, declared capabilities, and runtime limits."],
  ["Neural research", "/neural-research.md", "Synthetic and recorded EEG without a live brain-control claim."],
  ["Subscription models", "/subscription-models.md", "Official Codex and Claude Code CLI access, model selection, usage evidence, and authority boundaries."],
];

const READ_ONLY = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: true };


const TOOLS = [
  { name: "search_heliox_docs", description: "Search the public Heliox documentation index. Read-only; returns links and summaries, never desktop control.", inputSchema: { type: "object", properties: { query: { type: "string", minLength: 1 } }, required: ["query"], additionalProperties: false }, annotations: READ_ONLY },
  { name: "list_capabilities", description: "List generated Heliox action capabilities, optionally filtered by text or permission tier.", inputSchema: { type: "object", properties: { query: { type: "string" }, permission_tier: { type: "string" }, limit: { type: "integer", minimum: 1, maximum: 100, default: 25 } }, additionalProperties: false }, annotations: READ_ONLY },
  { name: "get_action_safety", description: "Get permission, approval, platform, provider, and verification metadata for one exact action type.", inputSchema: { type: "object", properties: { action_type: { type: "string", minLength: 1 } }, required: ["action_type"], additionalProperties: false }, annotations: READ_ONLY },
  { name: "get_latest_release", description: "Return the current public Heliox release record and release links.", inputSchema: { type: "object", properties: {}, additionalProperties: false }, annotations: READ_ONLY },
  { name: "get_installation_steps", description: "Return installation documentation for a supported platform.", inputSchema: { type: "object", properties: { platform: { type: "string", enum: ["windows", "macos", "linux", "developer"] } }, required: ["platform"], additionalProperties: false }, annotations: READ_ONLY },
  { name: "get_benchmark_evidence", description: "Return the latest reproducible Heliox software benchmark snapshot with its claim boundary and raw source link.", inputSchema: { type: "object", properties: {}, additionalProperties: false }, annotations: READ_ONLY },
];

const json = (value, status = 200) => new Response(JSON.stringify(value), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "access-control-allow-origin": SITE } });
const result = (id, value) => json({ jsonrpc: "2.0", id, result: value });
const error = (id, code, message, status = 200) => json({
  jsonrpc: "2.0",
  id: id ?? null,
  error: {
    code,
    message,
    data: {
      code: "mcp_request_error",
      resolution: "Check the MCP request shape and protocol headers at https://www.helioxos.dev/developers#mcp.",
    },
  },
}, status);
const textResult = (value) => ({ content: [{ type: "text", text: JSON.stringify(value, null, 2) }], structuredContent: value, isError: false });

function validOrigin(request) {
  const origin = request.headers.get("origin");
  if (!origin) return true;
  try {
    const requestHost = new URL(request.url).host;
    const originUrl = new URL(origin);
    return originUrl.host === requestHost || originUrl.origin === SITE || originUrl.origin === "https://helioxos.dev";
  } catch { return false; }
}

async function siteJson(request, path) {
  const url = new URL(path, request.url);
  const response = await fetch(url, { headers: { accept: "application/json" } });
  if (!response.ok) throw new Error(`Documentation source unavailable: ${path}`);
  return response.json();
}

async function callTool(request, name, args) {
  if (name === "search_heliox_docs") {
    const query = String(args.query || "").trim().toLowerCase();
    if (!query) throw new Error("query is required");
    const matches = DOCUMENTS.filter((entry) => entry.join(" ").toLowerCase().includes(query)).map(([title, path, description]) => ({ title, url: `${SITE}${path}`, description }));
    return { query, matches };
  }
  if (name === "list_capabilities") {
    const catalog = await siteJson(request, "/capabilities.json");
    const query = String(args.query || "").toLowerCase();
    const tier = String(args.permission_tier || "").toLowerCase();
    const limit = Math.min(Math.max(Number(args.limit) || 25, 1), 100);
    const actions = catalog.actions.filter((action) => (!query || JSON.stringify(action).toLowerCase().includes(query)) && (!tier || String(action.permission?.tier || action.permission_tier || "").toLowerCase() === tier));
    return { total_matches: actions.length, returned: Math.min(actions.length, limit), actions: actions.slice(0, limit) };
  }
  if (name === "get_action_safety") {
    const catalog = await siteJson(request, "/capabilities.json");
    const action = catalog.actions.find((item) => item.action_type === args.action_type || item.name === args.action_type);
    if (!action) throw new Error(`Unknown action type: ${args.action_type}`);
    return action;
  }
  if (name === "get_latest_release") {
    const data = await siteJson(request, "/releases.json");
    return { current_version: data.current_version, release: data.releases[0], feeds: { changelog: `${SITE}/changelog.md`, json: `${SITE}/releases.json`, json_feed: `${SITE}/releases.feed.json`, rss: `${SITE}/releases.xml` } };
  }
  if (name === "get_installation_steps") {
    const platform = String(args.platform || "");
    const artifacts = { windows: ".exe or .msi", macos: ".dmg for Apple Silicon or Intel", linux: ".AppImage, .deb, or .rpm", developer: "Python 3.11+ daemon and Svelte/Tauri UI" };
    if (!artifacts[platform]) throw new Error("platform must be windows, macos, linux, or developer");
    return { platform, artifact: artifacts[platform], releases: "https://github.com/VyomKulshrestha/Heliox-OS/releases", instructions: `${SITE}/index.html.md#installation` };
  }
  if (name === "get_benchmark_evidence") return BENCHMARK_EVIDENCE;
  throw new Error(`Unknown tool: ${name}`);
}

async function handle(request, payload) {
  const { id, method, params = {} } = payload || {};
  if (method === "server/discover") return result(id, { resultType: "complete", supportedVersions: PROTOCOLS, capabilities: { tools: {} }, serverInfo: SERVER, instructions: "Read-only public Heliox documentation. No local daemon, user data, credentials, or computer-control actions are exposed." });
  if (method === "initialize") {
    const requested = params.protocolVersion;
    const protocolVersion = PROTOCOLS.includes(requested) ? requested : "2025-11-25";
    return result(id, { protocolVersion, capabilities: { tools: {} }, serverInfo: SERVER, instructions: "Read-only public Heliox documentation; no computer control." });
  }
  if (method === "ping") return result(id, {});
  if (method === "notifications/initialized") return new Response(null, { status: 202 });
  if (method === "tools/list") return result(id, { tools: TOOLS });
  if (method === "tools/call") {
    const tool = TOOLS.find((item) => item.name === params.name);
    if (!tool) return error(id, -32602, `Unknown tool: ${params.name}`);
    try { return result(id, textResult(await callTool(request, params.name, params.arguments || {}))); }
    catch (cause) { return result(id, { content: [{ type: "text", text: cause instanceof Error ? cause.message : "Tool failed" }], isError: true }); }
  }
  return error(id, -32601, `Method not found: ${method}`);
}

export default {
  async fetch(request) {
    if (!validOrigin(request)) return error(null, -32000, "Invalid Origin", 403);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: { "access-control-allow-origin": SITE, "access-control-allow-methods": "POST, OPTIONS", "access-control-allow-headers": "accept, content-type, mcp-protocol-version" } });

    const rate = takeRateLimit(request);
    const rateHeaders = { ...rate.headers, "access-control-allow-origin": SITE };
    if (!rate.allowed) {
      return attachHeaders(error(null, -32029, "Rate limit exceeded", 429), {
        ...rateHeaders,
        "Retry-After": String(rate.reset),
      });
    }

    if (request.method === "GET") {
      return problemResponse({
        status: 405,
        code: "mcp_sse_not_available",
        title: "Standalone SSE stream not available",
        detail: "This stateless Streamable HTTP server returns JSON-RPC responses to POST requests and does not open a server-initiated SSE stream.",
        instance: new URL(request.url).pathname,
        resolution: "Send MCP JSON-RPC messages with POST and Accept: application/json, text/event-stream. Discovery metadata is at /.well-known/mcp.json.",
        headers: { ...rateHeaders, Allow: "POST, OPTIONS" },
      });
    }
    if (request.method !== "POST") {
      return problemResponse({
        status: 405,
        code: "method_not_allowed",
        title: "Method not allowed",
        detail: "The documentation MCP accepts JSON-RPC messages through POST only.",
        instance: new URL(request.url).pathname,
        resolution: "Use POST or read /.well-known/mcp.json.",
        headers: { ...rateHeaders, Allow: "POST, OPTIONS" },
      });
    }

    const accept = request.headers.get("accept") || "";
    if (!accept.includes("application/json") || !accept.includes("text/event-stream")) {
      return problemResponse({
        status: 406,
        code: "invalid_accept_header",
        title: "MCP Accept header is incomplete",
        detail: "Streamable HTTP clients must advertise both application/json and text/event-stream.",
        instance: new URL(request.url).pathname,
        resolution: "Send Accept: application/json, text/event-stream.",
        headers: rateHeaders,
      });
    }

    const protocolHeader = request.headers.get("mcp-protocol-version");
    if (protocolHeader && !PROTOCOLS.includes(protocolHeader)) {
      return attachHeaders(error(null, -32600, `Unsupported MCP protocol version: ${protocolHeader}`, 400), rateHeaders);
    }
    let payload;
    try { payload = await request.json(); } catch { return attachHeaders(error(null, -32700, "Parse error", 400), rateHeaders); }
    return attachHeaders(await handle(request, payload), rateHeaders);
  },
};
