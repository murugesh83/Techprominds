import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../cloudflare/worker.mjs';
import { validateJob, jobMessage } from '../cloudflare/desk.mjs';

const client = { id: 'acme-air', company: 'Acme Air', phone: '(610) 555-0123', city: 'York, PA', job_email: 'office@acme.example',
  accent: '#c2410c', services_json: '["No heat"]', faq_json: 'not json', allowed_origins: 'https://acme.example, https://www.acme.example/', active: 1 };
const job = { id: '3f2b8c1e-5d4a-4b6f-9a2e-1c3d5e7f9a0b', problem: 'No heat', urgency: 'URGENT — customer needs help today',
  details: 'Furnace off.\nBaby at home.', address: '12 Main St, York 17401', name: 'Sam', phone: '717 555 0199',
  email: 'sam@home.example', textConsent: true, slot: 'First available today', transcript: ['Customer: no heat'] };

function fakeDb({ withClient = true, existing = false } = {}) {
  const calls = [];
  return {
    calls,
    prepare(sql) {
      return {
        bind(...args) {
          calls.push({ sql, args });
          return {
            async first() {
              if (sql.includes('FROM desk_clients')) return withClient ? client : null;
              if (sql.includes('SELECT id FROM desk_jobs')) return existing ? { id: args[0] } : null;
              if (sql.includes('rate_limits')) return { count: 1 };
              return null;
            },
            async run() { return {}; },
          };
        },
      };
    },
  };
}
const req = (path, { method = 'GET', origin = 'https://acme.example', body, type = 'application/json' } = {}) =>
  new Request('https://techpromindus.com' + path, { method, headers: { Origin: origin, 'Content-Type': type }, body });

test('validateJob keeps good jobs and rejects bad ids, phones, emails and missing fields', () => {
  const ok = validateJob(job);
  assert.equal(ok.name, 'Sam');
  assert.equal(ok.details, 'Furnace off.\nBaby at home.');
  for (const bad of [{ id: 'nope' }, { phone: '555' }, { email: 'x@y' }, { name: '' }, { address: '12' }]) {
    assert.equal(validateJob({ ...job, ...bad }), null);
  }
  assert.equal(validateJob(null), null);
  assert.equal(validateJob({ ...job, textConsent: 'yes' }).textConsent, false);
});

test('job email flags urgent jobs and cannot be used for header injection', () => {
  const m = jobMessage(client, validateJob({ ...job, name: 'Sam\r\nBcc: evil@x.example', problem: 'No heat\nX-Hdr: 1' }));
  assert.match(m.subject, /^URGENT: No heat/);
  assert.doesNotMatch(m.subject, /[\r\n]/);
  assert.equal(m.to, 'office@acme.example');
  assert.equal(m.replyTo.address, 'sam@home.example');
  assert.equal(m.priority, 'high');
  assert.match(m.text, /please confirm with the customer/);
  const plain = jobMessage(client, validateJob({ ...job, urgency: 'This week is fine', email: '' }));
  assert.match(plain.subject, /^New request:/);
  assert.equal(plain.replyTo, undefined);
});

test('config is served only to the company\'s own sites, with CORS', async () => {
  const env = { DB: fakeDb() };
  const ok = await worker.fetch(req('/api/desk/config?c=acme-air', { origin: 'https://www.acme.example' }), env, {});
  assert.equal(ok.status, 200);
  assert.equal(ok.headers.get('Access-Control-Allow-Origin'), 'https://www.acme.example');
  const data = await ok.json();
  assert.equal(data.company, 'Acme Air');
  assert.deepEqual(data.faq, []);
  assert.equal(data.job_email, undefined, 'never expose the job inbox');
  assert.equal((await worker.fetch(req('/api/desk/config?c=acme-air', { origin: 'https://evil.example' }), env, {})).status, 403);
  assert.equal((await worker.fetch(req('/api/desk/config?c=acme-air', { origin: 'https://techpromindus.com' }), env, {})).status, 200);
  assert.equal((await worker.fetch(req('/api/desk/config?c=BAD!'), env, {})).status, 404);
  assert.equal((await worker.fetch(req('/api/desk/config?c=acme-air'), { DB: fakeDb({ withClient: false }) }, {})).status, 404);
  assert.equal((await worker.fetch(req('/api/desk/job?c=acme-air', { method: 'OPTIONS' }), env, {})).status, 204);
});

test('jobs are validated, stored once, and handed to email delivery', async () => {
  const db = fakeDb();
  const waited = [];
  const ctx = { waitUntil: p => { waited.push(p); p.catch(() => {}); } };
  const env = { DB: db, DEMO_SMTP_PASSWORD: 'test' };
  const post = (body, extra) => worker.fetch(req('/api/desk/job?c=acme-air', { method: 'POST', body, ...extra }), env, ctx);
  assert.equal((await post('{bad')).status, 400);
  assert.equal((await post(JSON.stringify({ ...job, phone: '1' }))).status, 400);
  assert.equal((await post('x', { type: 'text/plain' })).status, 415);
  assert.equal((await post(JSON.stringify(job))).status, 201);
  const insert = db.calls.find(c => c.sql.startsWith('INSERT INTO desk_jobs'));
  assert.equal(insert.args[1], 'acme-air');
  assert.equal(insert.args[3], 1);
  assert.equal(waited.length, 1);
  const dup = await worker.fetch(req('/api/desk/job?c=acme-air', { method: 'POST', body: JSON.stringify(job) }), { DB: fakeDb({ existing: true }), DEMO_SMTP_PASSWORD: 'test' }, ctx);
  assert.equal(dup.status, 200);
  assert.equal((await worker.fetch(req('/api/desk/job?c=acme-air', { method: 'POST', body: JSON.stringify(job) }), { DB: fakeDb() }, ctx)).status, 503);
});
