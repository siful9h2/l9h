// Paperback checkout with shipping priced by destination (owner, 2026-12-11: "calculated at point of sale based on
// shipping address", own rate table, ships worldwide, ~1 lb per book).
// The shop's Buy button for a paperback asks for the destination country, then posts here:
//   /.netlify/functions/book-checkout?book=<slug>&country=<ISO code>&qty=<n>
// We create a Stripe Checkout Session that only accepts addresses in that country and offers the shipping options
// from shop-products.json "shipping" for that zone, then redirect the buyer to Stripe's hosted checkout.
// Needs STRIPE_SECRET_KEY with write access to Checkout Sessions.
import products from '../../shop-products.json' with { type: 'json' };

const SITE = 'https://l9hkungfu.com';

export function zoneFor(country, shipping) {
  const c = String(country || '').toUpperCase();
  return shipping.zones.find(z => z.countries.includes(c));
}

export function shippingOptions(zone, qty, currency = 'usd') {
  return zone.options.map(o => ({
    shipping_rate_data: {
      type: 'fixed_amount', display_name: o.name,
      fixed_amount: { amount: Math.round((o.first + o.additional * (qty - 1)) * 100), currency },
      delivery_estimate: { minimum: { unit: 'business_day', value: o.days[0] }, maximum: { unit: 'business_day', value: o.days[1] } },
    },
  }));
}

function form(obj, prefix = '', out = new URLSearchParams()) {
  for (const [k, v] of Object.entries(obj)) {
    const key = prefix ? `${prefix}[${k}]` : k;
    if (v && typeof v === 'object') form(v, key, out); else if (v !== undefined) out.append(key, String(v));
  }
  return out;
}

export default async (req) => {
  const q = new URL(req.url).searchParams;
  const book = products.items.find(p => p.slug === q.get('book') && p.kind === 'book');
  const country = (q.get('country') || '').toUpperCase();
  const qty = Math.min(Math.max(parseInt(q.get('qty') || '1', 10) || 1, 1), 10);
  if (!book || !/^[A-Z]{2}$/.test(country)) return new Response('Unknown book or country', { status: 400 });
  const zone = zoneFor(country, products.shipping);
  if (!zone) return new Response("Sorry, we can't ship paperbacks to that country. Please write to info@l9hkungfu.com.", { status: 400 });
  if (!zone) return new Response('Sorry, we can\'t ship paperbacks to that country. Please write to info@l9hkungfu.com.', { status: 400 });
  const session = form({
    mode: 'payment',
    line_items: [{ price_data: { currency: 'usd', unit_amount: Math.round(book.price_usd * 100),
      product_data: { name: book.title, description: `Paperback by ${book.author}` } }, quantity: qty }],
    shipping_address_collection: { allowed_countries: [country] },
    shipping_options: shippingOptions(zone, qty),
    phone_number_collection: { enabled: 'true' },
    success_url: `${SITE}/download?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${SITE}/shop`,
    metadata: { book: book.slug, zone: zone.name },
  });
  const r = await fetch('https://api.stripe.com/v1/checkout/sessions', {
    method: 'POST', body: session,
    headers: { Authorization: `Bearer ${process.env.STRIPE_SECRET_KEY}`, 'content-type': 'application/x-www-form-urlencoded' },
  });
  const s = await r.json();
  if (!r.ok) return new Response('Checkout is unavailable right now. Please write to info@l9hkungfu.com.', { status: 502 });
  return Response.redirect(s.url, 303);
};
