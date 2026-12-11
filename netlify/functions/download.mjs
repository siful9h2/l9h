// Digital delivery for the shop (owner, 2026-12-11).
// A Stripe Payment Link redirects the buyer to /.netlify/functions/download?session_id={CHECKOUT_SESSION_ID}.
// This function checks with Stripe that the session was paid, looks up what was bought in shop-products.json,
// and returns a page with private, short-lived links to the files in the private Cloudflare R2 bucket.
// Links are re-made on every visit, for ACCESS_DAYS after the purchase.
//
// Netlify environment variables (set by the owner in Netlify > Site configuration > Environment variables):
//   STRIPE_SECRET_KEY  - a Stripe restricted key with read access to Checkout Sessions
//   R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET
import crypto from 'node:crypto';
import products from '../../shop-products.json' with { type: 'json' };

const ACCESS_DAYS = 30;
const LINK_SECONDS = 6 * 3600;

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const hmac = (key, s) => crypto.createHmac('sha256', key).update(s).digest();
const sha256 = s => crypto.createHash('sha256').update(s).digest('hex');
const enc = s => encodeURIComponent(s).replace(/[!'()*]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase());

// AWS Signature V4 presigned GET (R2 is S3-compatible, region "auto")
export function presign({ host, bucket, key, accessKey, secretKey, region = 'auto', expires = LINK_SECONDS, now = new Date(), filename }) {
  const amz = now.toISOString().replace(/[-:]|\.\d{3}/g, '');
  const date = amz.slice(0, 8);
  const scope = `${date}/${region}/s3/aws4_request`;
  const path = (bucket ? '/' + bucket : '') + '/' + key.split('/').map(enc).join('/');
  const q = { 'X-Amz-Algorithm': 'AWS4-HMAC-SHA256', 'X-Amz-Credential': `${accessKey}/${scope}`, 'X-Amz-Date': amz,
              'X-Amz-Expires': String(expires), 'X-Amz-SignedHeaders': 'host' };
  if (filename) q['response-content-disposition'] = `attachment; filename="${filename}"`;
  const qs = Object.keys(q).sort().map(k => `${enc(k)}=${enc(q[k])}`).join('&');
  const canonical = ['GET', path, qs, `host:${host}\n`, 'host', 'UNSIGNED-PAYLOAD'].join('\n');
  const toSign = ['AWS4-HMAC-SHA256', amz, scope, sha256(canonical)].join('\n');
  const kSig = hmac(hmac(hmac(hmac('AWS4' + secretKey, date), region), 's3'), 'aws4_request');
  return `https://${host}${path}?${qs}&X-Amz-Signature=${hmac(kSig, toSign).toString('hex')}`;
}

async function stripe(path) {
  const r = await fetch('https://api.stripe.com/v1/' + path, { headers: { Authorization: `Bearer ${process.env.STRIPE_SECRET_KEY}` } });
  if (!r.ok) throw new Error(`Stripe ${r.status}`);
  return r.json();
}

function page(title, body, status = 200) {
  return new Response(`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>${esc(title)} | Little Nine Heaven SoCal</title>
<style>body{margin:0;background:#0a0705;color:#f5efe4;font:18px/1.6 'EB Garamond',Georgia,serif}main{max-width:760px;margin:0 auto;padding:3rem 1.5rem}
h1{font-family:Cinzel,Georgia,serif;color:#d9a83f;font-weight:600;letter-spacing:.04em}.item{border:1px solid rgba(201,151,43,.3);padding:1.2rem 1.4rem;margin:1.2rem 0}
.item h2{font-family:Cinzel,Georgia,serif;font-size:1.05rem;color:#d9a83f;margin:0 0 .6rem}a{color:#d9a83f}video{width:100%;margin-top:.6rem;background:#000}
.btn{display:inline-block;border:1px solid #c9972b;padding:.5em 1.2em;text-decoration:none;font-family:Cinzel,Georgia,serif;font-size:.8rem;letter-spacing:.15em;text-transform:uppercase;margin:.3rem .5rem .3rem 0}
.note{opacity:.75;font-size:.95rem}</style></head><body><main>${body}
<p class="note">Questions? Write to <a href="mailto:info@l9hkungfu.com">info@l9hkungfu.com</a>. <a href="/">Back to l9hkungfu.com</a></p></main></body></html>`,
    { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'private, no-store', 'x-robots-tag': 'noindex' } });
}

export default async (req) => {
  const id = new URL(req.url).searchParams.get('session_id') || '';
  if (!/^cs_(test|live)_[A-Za-z0-9]+$/.test(id)) return page('Link not valid', '<h1>Link not valid</h1><p>This download link is incomplete. Please use the link from the page you saw after paying, or write to us.</p>', 400);
  let s, items;
  try {
    s = await stripe(`checkout/sessions/${id}`);
    items = (await stripe(`checkout/sessions/${id}/line_items?limit=100`)).data;
  } catch (e) {
    return page('Order not found', '<h1>Order not found</h1><p>We could not find this order. Please write to us with your receipt and we will sort it out.</p>', 404);
  }
  if (s.payment_status !== 'paid') return page('Payment pending', '<h1>Payment not complete yet</h1><p>Your payment has not gone through yet. Please refresh this page in a minute.</p>', 402);
  const ageDays = (Date.now() / 1000 - s.created) / 86400;
  if (ageDays > ACCESS_DAYS) return page('Link expired', `<h1>This download link has expired</h1><p>Downloads stay open for ${ACCESS_DAYS} days after purchase. Write to us with your receipt and we will send a new link.</p>`, 410);
  const host = `${process.env.R2_ACCOUNT_ID}.r2.cloudflarestorage.com`;
  const sign = (key, filename) => presign({ host, bucket: process.env.R2_BUCKET, key, filename,
    accessKey: process.env.R2_ACCESS_KEY_ID, secretKey: process.env.R2_SECRET_ACCESS_KEY });
  const byPrice = Object.fromEntries(products.items.flatMap(p => (p.stripe_prices || []).map(pr => [pr, p])));
  const blocks = [];
  for (const li of items) {
    const p = byPrice[li.price?.id];
    if (!p || !p.files?.length) continue;  // physical books and unknown items have nothing to download
    const parts = p.files.map(f => {
      const name = f.key.split('/').pop();
      const dl = `<a class="btn" href="${esc(sign(f.key, name))}">Download ${esc(f.label || name)}</a>`;
      return f.type === 'video' ? `<video controls preload="metadata" src="${esc(sign(f.key))}"></video>${dl}` : dl;
    });
    blocks.push(`<div class="item"><h2>${esc(p.title)}</h2>${parts.join('')}</div>`);
  }
  if (!blocks.length) return page('Thank you', '<h1>Thank you for your order</h1><p>Your order has no downloads. If you ordered a printed book, it ships separately.</p>');
  const until = new Date((s.created + ACCESS_DAYS * 86400) * 1000).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
  return page('Your downloads', `<h1>Thank you. Your downloads</h1>
<p>Bookmark this page: you can come back to it until <strong>${until}</strong>. Download the files to keep them.</p>${blocks.join('')}`);
};
