/* LL Gift & Gab Co. — static site + contact-form relay to Brevo HTTP API (v3, 443).
 * Pattern per projects/websites/PAYMENT.md + t_41f1d177 (Railway SMTP egress dead; fetch only),
 * tavernatwestbend/server.js shape (field-proven 2026-11-21): htmlContent/textContent keys,
 * MAILERR-401 fail-closed, X-Robots-Tag on 200/303/404, /open pixel + runtime log line,
 * security guards, clean_log before any runtime log.
 * No SMTP anywhere in this file. */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

const PUBLIC_DIR = path.join(__dirname, 'public');
const PORT = process.env.PORT || 8080;

const BREVO_KEY = process.env.BREVO_API_KEY || '';
const FROM_EMAIL = process.env.FROM_EMAIL || 'jarvis@onsmalltalk.com';
const FROM_NAME = 'LL Gift & Gab Co. site form';
const SITE_HOST = 'll-gift-gab-co-mckenzie-demo.up.railway.app';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.gif': 'image/gif',
  '.txt': 'text/plain; charset=utf-8',
  '.ico': 'image/x-icon',
};

const pixel = fs.readFileSync(path.join(PUBLIC_DIR, 'pixel.gif'));

function readBody(req, limit = 64 * 1024) {
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on('data', (c) => {
      size += c.length;
      if (size > limit) {
        reject(new Error('body too large'));
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    req.on('error', reject);
  });
}

function parseForm(raw) {
  const out = {};
  for (const pair of raw.split('&')) {
    if (!pair) continue;
    const i = pair.indexOf('=');
    const k = decodeURIComponent(pair.slice(0, i).replace(/\+/g, ' '));
    const v = decodeURIComponent(pair.slice(i + 1).replace(/\+/g, ' '));
    if (['name', 'phone', 'email', 'message'].includes(k)) out[k] = v.trim();
  }
  return out;
}

function stripTags(s) {
  return String(s == null ? '' : s)
    .replace(/<script(\s[^>]*)?>[\s\S]*?<\/script>/gi, '')
    .replace(/<style(\s[^>]*)?>[\s\S]*?<\/style>/gi, '')
    .replace(/<[^>]*>/g, '')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&quot;/gi, '"')
    .replace(/&#x27;|&#39;/gi, "'")
    .trim();
}

const clean_log = (s) => stripTags(String(s || '')).replace(/\s+/g, ' ').slice(0, 120);

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function isLocalEmail(s) {
  if (typeof s !== 'string' || !s.trim()) return true;
  const email = s.trim().toLowerCase();
  const at = email.lastIndexOf('@');
  if (at <= 0) return false;
  const domain = email.slice(at + 1);
  return (
    ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'icloud.com', 'me.com', 'aol.com', 'protonmail.com'].includes(domain) ||
    /\.(com|net|org|info|biz|co|us|me|io|co\.uk|uk|ca|de|fr|au|ie|nl|se|no|dk|fi|ch|at|be|es|it|jp|nz|br|mx|in|za|edu|gov)$/.test(domain)
  );
}

function securityHeaders(res) {
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.setHeader('X-XSS-Protection', '1; mode=block');
  res.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
}

function send(res, status, body, ctype) {
  securityHeaders(res);
  res.setHeader('Content-Type', ctype || 'text/plain; charset=utf-8');
  res.end(body);
}

function notFoundPage(res) {
  securityHeaders(res);
  res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow' });
  fs.readFile(path.join(PUBLIC_DIR, '404.html'), (err, data) => {
    if (err) {
      res.end('404');
      return;
    }
    res.end(data);
  });
}

function serveStatic(req, res, urlPath) {
  let rel = urlPath === '/' ? 'index.html' : urlPath.replace(/^\/+/, '');
  if (!path.extname(rel)) rel += '.html'; // extensionless page routes -> static .html files
  const filePath = path.normalize(path.join(PUBLIC_DIR, rel));
  if (!filePath.startsWith(PUBLIC_DIR)) {
    securityHeaders(res);
    res.writeHead(403, { 'X-Robots-Tag': 'noindex, nofollow' });
    res.end('forbidden');
    return;
  }
  fs.readFile(filePath, (err, data) => {
    if (err) {
      notFoundPage(res);
      return;
    }
    const ext = path.extname(filePath).toLowerCase();
    if (ext === '.html') securityHeaders(res);
    const headers = { 'Content-Type': MIME[ext] || 'application/octet-stream' };
    if (ext === '.html' || ext === '.xml') {
      headers['X-Robots-Tag'] = 'noindex, nofollow';
      headers['Cache-Control'] = 'no-cache';
    } else if (ext === '.css' || ext === '.svg' || ext === '.png' || ext === '.gif') {
      headers['Cache-Control'] = 'public, max-age=86400';
    }
    securityHeaders(res);
    res.writeHead(200, headers);
    res.end(data);
  });
}

async function relayToShop(fields, ip) {
  const name = clean_log(fields.name).slice(0, 120);
  const phoneRaw = stripTags(fields.phone || '').replace(/[^\d+]/g, '');
  const phoneDigits = phoneRaw.replace(/\D/g, '');
  const phone = phoneDigits.length >= 10 && phoneDigits.length <= 15 ? phoneRaw.slice(0, 25) : '';
  const emailRaw = stripTags(fields.email || '').slice(0, 120);
  const email = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(emailRaw) && isLocalEmail(emailRaw) ? emailRaw : '';
  const message = clean_log(fields.message).slice(0, 1000);
  if (!name || !message) {
    console.log(`MAILREJECT 400 ip=${ip}`);
    return { status: 400 };
  }
  if (!BREVO_KEY) {
    console.log('MAILERR no-key — BREVO_API_KEY unset; form fail-closed');
    return { status: 502, err: 'relay not configured' };
  }
  const subject = `LL Gift & Gab Co. website message from ${name}`;
  const text = [
    `Name: ${name}`,
    `Phone: ${phone || '(blank)'}`,
    `Reply-to email: ${email || '(blank)'}`,
    '',
    'Message:',
    message,
    '',
    `IP: ${ip || '(blank)'} | Form: ${SITE_HOST} | Time(UTC): ${new Date().toISOString()}`,
  ].join('\n');
  const html =
    `<h3>${escapeHtml(subject)}</h3><pre style="white-space:pre-wrap;font:14px/1.5 ui-monospace,Menlo,monospace">` +
    escapeHtml(text) + '</pre>';
  const resp = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': BREVO_KEY, 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({
      sender: { name: FROM_NAME, email: FROM_EMAIL },
      to: [{ email: 'jarvis+websites@onsmalltalk.com' }],
      replyTo: email ? { email, name } : undefined,
      subject,
      textContent: text,
      htmlContent: html,
      headers: { 'X-Site-Source': SITE_HOST },
    }),
    signal: AbortSignal.timeout(8000),
  });
  if (resp.status === 401 || resp.status === 403) {
    console.log(`MAILERR-401 ${resp.status} — auth/config fail, NOT a user error; 502 fallback`);
    return { status: 502, err: 'relay auth/config failure' };
  }
  if (!resp.ok) {
    const body = (await resp.text()).slice(0, 200);
    console.log(`MAILERR ${resp.status}: ${clean_log(body)}`);
    return { status: 502, err: 'relay delivery failure' };
  }
  const j = await resp.json().catch(() => ({}));
  console.log(`MAILSENT relay_id=${String(j.messageId || '').slice(0, 40)} to=${name} reply_to=${email || '(none)'} msg=${message.length}ch`);
  return { status: 303 };
}

const server = http.createServer(async (req, res) => {
  const u = new URL(req.url || '/', `http://${req.headers.host || 'localhost'}`);
  const p = u.pathname;

  if (p === '/healthz') {
    securityHeaders(res);
    res.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow' });
    res.end('ok');
    return;
  }

  if (p === '/open') {
    const t = clean_log(u.searchParams.get('t') || u.searchParams.get('token')).slice(0, 48);
    const ip = (req.headers['x-forwarded-for'] || '').split(',')[0].trim() || '(blank)';
    const r = clean_log(req.headers.referer).slice(0, 140) || '(none)';
    // canonical OPEN JSON line = funnel_aggregate format (t_cad1f16e 2026-11-28)
    console.log("OPEN " + SITE_HOST + " " + JSON.stringify({ t: t, ip: ip, ip: ip, ref: r, ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString() }));
    securityHeaders(res);
    res.writeHead(200, {
      'Content-Type': 'image/gif',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
      'Content-Length': pixel.length,
      'X-Robots-Tag': 'noindex, nofollow',
    });
    res.end(pixel);
    return;
  }

  if (p === '/thanks') {
    securityHeaders(res);
    res.writeHead(200, {
      'Content-Type': 'text/html; charset=utf-8',
      'Cache-Control': 'no-cache',
      'X-Robots-Tag': 'noindex, nofollow',
    });
    fs.readFile(path.join(PUBLIC_DIR, 'thanks.html'), (err, data) => {
      if (err) {
        res.end('200');
        return;
      }
      res.end(data);
    });
    return;
  }

  // canonical CLICK line: funnel_aggregate parses CLICK <label> {json}; c = utm_content (t_cad1f16e 2026-11-28)
  if ((req.url || "").indexOf("utm_") !== -1 && (req.method === "GET" || req.method === "HEAD")) {
    const cq = u.searchParams;
    console.log("CLICK " + SITE_HOST + " " + JSON.stringify({ c: (cq.get("utm_content") || "").slice(0, 120), path: p.slice(0, 100), ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString() }));
  }
  if (p === '/contact' && req.method === 'POST') {
    let fields = {};
    try {
      const ip = (req.headers['x-forwarded-for'] || '').split(',')[0].trim();
      fields = parseForm(await readBody(req));
      const out = await relayToShop(fields, ip);
      if (out.status === 303) {
        securityHeaders(res);
        res.writeHead(303, { Location: '/thanks', 'X-Robots-Tag': 'noindex, nofollow' });
        res.end();
        return;
      }
      securityHeaders(res);
      res.writeHead(out.status, { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow' });
      if (out.status === 400) {
        res.end(
          '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Please add a message</title></head>' +
          '<body style="font-family:system-ui,sans-serif;background:#f6efe1;color:#33271f;padding:40px"><p>Please add your name and a message.</p><p><a href="/contact">Back to the form</a></p></body></html>',
        );
      } else {
        res.end(
          '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Message not sent</title></head>' +
          '<body style="font-family:system-ui,sans-serif;background:#f6efe1;color:#33271f;padding:40px"><p>Your message could not be delivered just now — please try again or call <a href="tel:+17315144698">(731) 514-4698</a>.</p></body></html>',
        );
      }
      return;
    } catch (e) {
      console.log(`MAILERR ${clean_log(e.message)}`);
      securityHeaders(res);
      res.writeHead(502, { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow' });
      res.end('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><title>Message not sent</title></head><body style="font-family:system-ui,sans-serif;background:#f6efe1;color:#33271f;padding:40px"><p>Your message could not be delivered just now — please try again or call <a href="tel:+17315144698">(731) 514-4698</a>.</p></body></html>');
      return;
    }
  }

  if (req.method !== 'GET' && req.method !== 'HEAD') {
    securityHeaders(res);
    res.writeHead(405, { Allow: 'GET, HEAD, POST', 'X-Robots-Tag': 'noindex, nofollow' });
    res.end('method not allowed');
    return;
  }

  serveStatic(req, res, p);
});

server.listen(PORT, '0.0.0.0', () => console.log(`listening ${PORT} ${SITE_HOST}`));
