import nodemailer from 'nodemailer';
import { connect } from 'node:tls';

export function makeTransport(env) {
  return nodemailer.createTransport({
    host: env.DEMO_SMTP_HOST, port: 465, secure: true,
    // Connect by hostname: Workers cannot reliably dial Nodemailer's resolved IP.
    // TLS still verifies Zoho's certificate using its hostname.
    getSocket(options, callback) {
      const socket = connect({ host: env.DEMO_SMTP_HOST, port: 465, servername: env.DEMO_SMTP_HOST });
      const timer = setTimeout(() => socket.destroy(new Error('SMTP connection timed out')), 10000);
      const fail = error => { clearTimeout(timer); callback(error); };
      socket.once('error', fail);
      socket.once('secureConnect', () => { clearTimeout(timer); socket.removeListener('error', fail); callback(null, { connection: socket, secured: true }); });
    },
    auth: { user: env.DEMO_SMTP_USER, pass: env.DEMO_SMTP_PASSWORD },
    connectionTimeout: 10000, greetingTimeout: 10000, socketTimeout: 15000,
  });
}

export async function sendChecked(transport, message) {
  const result = await transport.sendMail(message);
  if (!result.accepted?.length || result.rejected?.length) throw new Error('Mail rejected');
}

export function errorCode(error) {
  return /^[A-Z_0-9]+$/.test(error?.code || '') ? error.code : 'UNKNOWN';
}
