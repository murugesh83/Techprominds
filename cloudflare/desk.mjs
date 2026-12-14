// Front desk API for heating, cooling and plumbing companies.
//   GET  /api/desk/config?c=ID  -> the company's chat settings (CORS: the company's own site only)
//   POST /api/desk/job?c=ID     -> stores a homeowner's request, then emails it to the company
// Jobs are stored before email is attempted; the cron retries unsent jobs up to five times.
import { makeTransport, sendChecked, errorCode } from './mail.mjs';
import { digest, limited } from './util.mjs';

const FROM = { name: 'Techpro Front Desk', address: 'support@techpromindus.com' };
const ID_RE = /^[a-z0-9-]{3,40}$/;
const UUID_RE = /^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/i;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const KEEP_DAYS = 30;

const oneLine = (v, max) => String(v ?? '').replace(/[\u0000-\u001f\u007f]+/g, ' ').trim().slice(0, max);
const multiLine = (v, max) => String(v ?? '').replace(/[\u0000-\u0008\u000b-\u001f\u007f]+/g, ' ').trim().slice(0, max);

function reply(data, status, origin) {
  const headers = { 'Cache-Control': 'no-store', Vary: 'Origin' };
  if (origin) Object.assign(headers, {
    'Access-Control-Allow-Origin': origin,
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400',
  });
  return data === null ? new Response(null, { status, headers }) : Response.json(data, { status, headers });
}

function originAllowed(client, origin, ownOrigin) {
  if (!origin) return false;
  if (origin === ownOrigin) return true; // lets Techpro Minds test a client's setup on its own site
  return client.allowed_origins.split(',').map(s => s.trim().replace(/\/$/, '')).includes(origin);
}

function parseList(text) {
  try { const v = JSON.parse(text); return Array.isArray(v) ? v : []; } catch { return []; }
}

export function validateJob(body) {
  if (!body || typeof body !== 'object') return null;
  if (!UUID_RE.test(body.id || '')) return null;
  const job = {
    id: body.id.toLowerCase(),
    problem: oneLine(body.problem, 120),
    urgency: oneLine(body.urgency, 120),
    details: multiLine(body.details, 1000),
    address: oneLine(body.address, 200),
    name: oneLine(body.name, 120),
    phone: oneLine(body.phone, 40),
    email: oneLine(body.email, 200).toLowerCase(),
    textConsent: body.textConsent === true,
    slot: oneLine(body.slot, 120),
    transcript: (Array.isArray(body.transcript) ? body.transcript : []).slice(0, 80).map(t => oneLine(t, 1200)),
  };
  if (!job.problem || !job.name || job.address.length < 5) return null;
  if (job.phone.replace(/\D/g, '').length < 10) return null;
  if (job.email && !EMAIL_RE.test(job.email)) return null;
  return job;
}

export function jobMessage(client, job) {
  const urgent = job.urgency.startsWith('URGENT');
  const town = job.address.split(',').slice(-2).join(',').trim();
  const subject = oneLine(`${urgent ? 'URGENT: ' : 'New request: '}${job.problem} — ${job.name}${town ? ', ' + town : ''}`, 180);
  const lines = [
    urgent ? 'URGENT — call this customer first.\n' : '',
    `Problem: ${job.problem}`,
    `Urgency: ${job.urgency || 'Normal'}`,
    `Requested window: ${job.slot || 'Not chosen'} (please confirm with the customer)`,
    '',
    `Name: ${job.name}`,
    `Phone: ${job.phone}`,
    `Texts OK: ${job.textConsent ? 'Yes (customer agreed in chat)' : 'No — call only'}`,
    `Email: ${job.email || 'Not given'}`,
    `Address: ${job.address}`,
    '',
    'Details from the customer:',
    job.details || '—',
    '',
    'Full chat:',
    ...job.transcript,
    '',
    `Reference: ${job.id}`,
    `Sent by the website assistant for ${client.company}. Replies to this email go to the customer${job.email ? '' : ' (no email given, so call them)'}.`,
  ];
  return {
    from: FROM,
    to: client.job_email,
    ...(job.email ? { replyTo: { name: job.name, address: job.email } } : {}),
    subject,
    messageId: `<desk-${job.id}@techpromindus.com>`,
    priority: urgent ? 'high' : 'normal',
    text: lines.filter((l, i) => l !== '' || i > 0).join('\n'),
  };
}

async function deliverJob(env, id, transport) {
  const now = Math.floor(Date.now() / 1000);
  const row = await env.DB.prepare('UPDATE desk_jobs SET lease_until=?, attempts=attempts+1 WHERE id=? AND sent=0 AND lease_until < ? AND attempts < 5 RETURNING *')
    .bind(now + 120, id, now).first();
  if (!row) return;
  try {
    const client = await env.DB.prepare('SELECT * FROM desk_clients WHERE id=?').bind(row.client_id).first();
    if (!client) throw Object.assign(new Error('Client missing'), { code: 'NO_CLIENT' });
    await sendChecked(transport, jobMessage(client, JSON.parse(row.payload)));
    await env.DB.prepare('UPDATE desk_jobs SET sent=1 WHERE id=?').bind(id).run();
  } catch (error) {
    console.error('Desk job email incomplete; will retry.', { code: errorCode(error), responseCode: Number(error?.responseCode) || 0 });
  } finally {
    await env.DB.prepare('UPDATE desk_jobs SET lease_until=0 WHERE id=?').bind(id).run();
  }
}

export async function deliverDeskJobs(env) {
  const now = Math.floor(Date.now() / 1000);
  const { results } = await env.DB.prepare('SELECT id FROM desk_jobs WHERE sent=0 AND attempts<5 AND lease_until < ? ORDER BY created_at LIMIT 20').bind(now).all();
  if (results.length) {
    const transport = makeTransport(env);
    try { for (const r of results) await deliverJob(env, r.id, transport); } finally { transport.close(); }
  }
  // Homeowner details are only kept long enough to deliver and troubleshoot.
  await env.DB.prepare('DELETE FROM desk_jobs WHERE created_at < ?').bind(now - KEEP_DAYS * 86400).run();
}

export async function handleDesk(request, env, ctx, url) {
  const route = url.pathname.replace(/\/$/, '');
  if (route !== '/api/desk/config' && route !== '/api/desk/job') return reply({ error: 'Not found' }, 404);
  const id = url.searchParams.get('c') || '';
  if (!ID_RE.test(id)) return reply({ error: 'Unknown client' }, 404);
  const client = await env.DB.prepare('SELECT * FROM desk_clients WHERE id=? AND active=1').bind(id).first();
  if (!client) return reply({ error: 'Unknown client' }, 404);
  const origin = request.headers.get('Origin');
  if (!originAllowed(client, origin, url.origin)) return reply({ error: 'Origin not allowed' }, 403);

  if (request.method === 'OPTIONS') return reply(null, 204, origin);

  if (route === '/api/desk/config') {
    if (request.method !== 'GET') return reply({ error: 'Method not allowed' }, 405, origin);
    return reply({
      company: client.company, phone: client.phone, city: client.city, accent: client.accent,
      services: parseList(client.services_json), faq: parseList(client.faq_json),
    }, 200, origin);
  }

  if (request.method !== 'POST') return reply({ error: 'Method not allowed' }, 405, origin);
  if (!env.DEMO_SMTP_PASSWORD) return reply({ error: 'Temporarily unavailable' }, 503, origin);
  if (!request.headers.get('Content-Type')?.startsWith('application/json')) return reply({ error: 'Unsupported content type' }, 415, origin);
  const text = await request.text();
  if (text.length > 40000) return reply({ error: 'Request too large' }, 413, origin);
  let body;
  try { body = JSON.parse(text); } catch { return reply({ error: 'Invalid JSON' }, 400, origin); }
  const job = validateJob(body);
  if (!job) return reply({ error: 'Please check your details' }, 400, origin);
  const existing = await env.DB.prepare('SELECT id FROM desk_jobs WHERE id=?').bind(job.id).first();
  if (existing) return reply({ received: true }, 200, origin);
  const ipKey = await digest(request.headers.get('CF-Connecting-IP') || 'unknown');
  if (await limited(env, 'desk-ip:' + ipKey, 5, 3600) || await limited(env, 'desk-client:' + id, 200, 86400)) {
    return reply({ error: 'Please wait before trying again' }, 429, origin);
  }
  await env.DB.prepare('INSERT INTO desk_jobs(id,client_id,payload,urgent,created_at) VALUES(?,?,?,?,?)')
    .bind(job.id, id, JSON.stringify(job), job.urgency.startsWith('URGENT') ? 1 : 0, Math.floor(Date.now() / 1000)).run();
  ctx.waitUntil((async () => {
    const transport = makeTransport(env);
    try { await deliverJob(env, job.id, transport); } finally { transport.close(); }
  })());
  return reply({ received: true }, 201, origin);
}
