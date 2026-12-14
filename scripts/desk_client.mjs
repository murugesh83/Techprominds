#!/usr/bin/env node
// Make the SQL that adds (or updates) a front desk client, plus the line they paste on their site.
//
//   node scripts/desk_client.mjs answers.json > client.sql
//   npx wrangler d1 execute techpro-minds-inquiries --remote --file client.sql
//
// answers.json (from the setup form): {"id":"keystone-comfort","company":"Keystone Comfort Heating",
//   "phone":"(610) 555-0123","city":"Allentown, PA","job_email":"office@example.com",
//   "sites":["https://keystonecomfort.com","https://www.keystonecomfort.com"],
//   "services":["No heat","No cooling / AC","Water heater","Something else"],
//   "faq":[{"keywords":["hour","open"],"answer":"We're open Monday–Friday, 8 AM–5 PM."}]}
// Keep answers files on your Mac: they hold customer details. Never commit them.
import { readFileSync } from 'node:fs';

const file = process.argv[2];
if (!file) { console.error('Usage: node scripts/desk_client.mjs answers.json > client.sql'); process.exit(1); }
const a = JSON.parse(readFileSync(file, 'utf8'));
const fail = msg => { console.error('Error: ' + msg); process.exit(1); };
const id = String(a.id || '').toLowerCase();
if (!/^[a-z0-9-]{3,40}$/.test(id)) fail('id must be 3–40 lowercase letters, digits or dashes');
if (!a.company) fail('company is required');
if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(a.job_email || '')) fail('job_email is not a valid email');
const sites = (a.sites || []).map(s => new URL(s).origin);
if (!sites.length) fail('sites needs at least one https:// address');
if (sites.some(s => !s.startsWith('https://'))) fail('sites must use https://');
const accent = /^#[0-9a-f]{6}$/i.test(a.accent || '') ? a.accent : '#c2410c';
const q = v => "'" + String(v ?? '').replace(/'/g, "''") + "'";
const values = [id, a.company, a.phone || '', a.city || '', a.job_email, accent,
  JSON.stringify(a.services || []), JSON.stringify(a.faq || []), sites.join(',')].map(q).join(', ');

console.log(`INSERT INTO desk_clients(id,company,phone,city,job_email,accent,services_json,faq_json,allowed_origins,active,created_at)
VALUES(${values}, 1, ${Math.floor(Date.now() / 1000)})
ON CONFLICT(id) DO UPDATE SET company=excluded.company, phone=excluded.phone, city=excluded.city, job_email=excluded.job_email,
 accent=excluded.accent, services_json=excluded.services_json, faq_json=excluded.faq_json, allowed_origins=excluded.allowed_origins, active=1;`);
console.error(`\nTest it: https://techpromindus.com/desk/test.html?c=${id}`);
console.error(`Line for their website (before </body>):\n<script src="https://techpromindus.com/desk/desk.js" data-client="${id}" async></script>`);
