# Shop setup (owner, 2026-12-11)

Decisions (owner): Stripe Payment Links for payment; eBooks/videos stored privately in Cloudflare R2 and delivered by
netlify/functions/download.mjs (signed links, 30 days after purchase); printed books via Amazon KDP (cheapest:
no per-order cost or handling), linked from the shop; Master McNeil's eBooks/videos sold in this shop, credited to him.

## Status
- [x] Cloudflare account (siful9h2@gmail.com, account fa6b97b5d2be8f52446c70d8c2079ec9); R2 plan confirmed by owner
- [x] R2 bucket `l9h-shop` created 2026-12-11 (private, Western North America, Standard)
- [x] R2 API token "l9hkungfu.com shop downloads 2 (read only)" (Object Read only, l9h-shop only) in Netlify env vars 2026-12-11. An earlier unused token "l9hkungfu.com shop downloads (read only)" can be deleted.
- [x] Stripe account activated 2026-12-11 (acct_1UlYga2NfphhAj4u, LITTLE NINE HEAVEN LLC); branding set (Lo Shu icon, #14100c / #c9972b). Owner to confirm payout bank account.
- [x] Stripe key "l9hkungfu.com shop downloads" (Checkout Sessions: Read only) in Netlify STRIPE_SECRET_KEY 2026-12-11
- [ ] Product list from owner (title, type, price, file location, author)
- [ ] Upload files to R2, create Stripe products + Payment Links (success URL https://l9hkungfu.com/download?session_id={CHECKOUT_SESSION_ID})
- [ ] Shop page (proposal PR), test purchase in Stripe test mode
- [ ] Amazon KDP account and listings for printed books (owner)

Netlify env vars (all five saved 2026-12-11, marked secret; they apply from the next deploy): STRIPE_SECRET_KEY, R2_ACCOUNT_ID (fa6b97b5d2be8f52446c70d8c2079ec9), R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET (l9h-shop).

## Paperback shipping (owner, 2026-12-11)
Calculated at checkout from the destination: buyer picks the country on the shop page, netlify/functions/book-checkout.mjs creates a Stripe Checkout Session limited to that country with the zone's rates from shop-products.json "shipping" (own rate table, worldwide, ~1 lb/book). Stripe Payment Links can't vary shipping by address, and Stripe's dynamic shipping updates only work with embedded checkout, so this is the simple equivalent.
- [x] Owner approved 4 zones 2026-12-11: US $5.99 Media Mail / $12.99 Ground Advantage (+$1.50/+$2 per extra book); Canada & Mexico $27.99 (+$6); Zone A $34.99 (+$7); Zone B $42.99 (+$8). Buy labels online at USPS commercial prices.
- [ ] Stripe key needs Checkout Sessions: Write (currently Read) for book-checkout
