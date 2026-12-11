# Shop setup (owner, 2026-12-11)

Decisions (owner): Stripe Payment Links for payment; eBooks/videos stored privately in Cloudflare R2 and delivered by
netlify/functions/download.mjs (signed links, 30 days after purchase); printed books via Amazon KDP (cheapest:
no per-order cost or handling), linked from the shop; Master McNeil's eBooks/videos sold in this shop, credited to him.

## Status
- [x] Cloudflare account (siful9h2@gmail.com, account fa6b97b5d2be8f52446c70d8c2079ec9); R2 plan confirmed by owner
- [x] R2 bucket `l9h-shop` created 2026-12-11 (private, Western North America, Standard)
- [ ] R2 API token (Object Read & Write, this bucket only) -> owner pastes into Netlify env vars
- [ ] Stripe account activation (owner: business details, bank, EIN, phone) - account acct_1UlYga2NfphhAj4u
- [ ] Stripe restricted key (read Checkout Sessions) -> owner pastes into Netlify env var STRIPE_SECRET_KEY
- [ ] Product list from owner (title, type, price, file location, author)
- [ ] Upload files to R2, create Stripe products + Payment Links (success URL https://l9hkungfu.com/download?session_id={CHECKOUT_SESSION_ID})
- [ ] Shop page (proposal PR), test purchase in Stripe test mode
- [ ] Amazon KDP account and listings for printed books (owner)

Netlify env vars: STRIPE_SECRET_KEY, R2_ACCOUNT_ID (fa6b97b5d2be8f52446c70d8c2079ec9), R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET (l9h-shop).
