# OnePlusTwo website: notes for Claude

Read this before making any changes. It records decisions made while designing and building the site.

## The business

- OnePlusTwo sells cloud-based point of sale (EPOS) software and hardware across the whole UK.
- Main customers: hospitality (restaurants, cafes, takeaways, events and festivals). Retail is served too, but always shown second.
- Based at Business Innovation Centre, Binley, Coventry, CV3 2TX. Phone +44 24 7775 2650, email hello@oneplustwo.co.uk.
- Social: instagram.com/oneplustwoepos, facebook.com/oneplustwoepos, linkedin.com/company/oneplustwo, tiktok.com/@oneplustwoepos
- Reviews: Trustpilot https://uk.trustpilot.com/review/oneplustwo.co.uk (linked in the footer social links on every page) and Google Business Profile https://share.google/gIFvxppXJUL0D2ZJ3. /customers ends with a "Use OnePlusTwo? Tell us how we're doing" section (`#leave-a-review`) with buttons to both.
- History: first restaurant in Coventry in 1998; started building its own POS in 2005; limited company in 2013; OnePlusTwo founded as a sister company in 2023; self-service kiosk app launched in 2024. "Nearly 20 years" in POS software.

## How the site works

- Plain HTML, CSS and JavaScript. No framework and no build step. Hosted on Vercel, which deploys automatically from GitHub.
- `vercel.json` sets clean URLs (`pricing.html` is served at `/pricing`) and redirects old Squarespace addresses. Add a redirect whenever a page is renamed or removed.
- All styling is in `assets/css/styles.css`. Colours and fonts are CSS variables in `:root`. Reuse existing classes rather than adding inline styles.
- Pages load `styles.css?v=N` (currently 49) and `main.js?v=N` (currently 44). After changing either file, increase N in every HTML page so browsers pick up the new version.
- `assets/js/main.js` handles the mobile menu, the enquiry form, the blog filter, the option pickers and the Why us? timeline.
- The header and footer are copied into every HTML page. A change to either must be made in every page file.
- When adding a page: copy an existing page, update the `<title>`, meta description, `canonical` link and `og:` tags, add it to `sitemap.xml`, and link it from the header or footer if needed.
- Photo placeholders are `<div class="photo ...">Photo: ...</div>`. Replace them with `<img class="photo-img" ...>` with a descriptive `alt`, `width`, `height` and `loading="lazy"`.
- Anything in `[square brackets]` is placeholder text awaiting real content.

## Brand and design

- Colours: green `#04D98B` (buttons, highlights), dark green `#036B45` (links and text on light backgrounds, since the bright green is too pale for text), black `#161616`, off-white background `#FCFBF7`, mint section tint `#E4F8EE`.
- Buttons are pill-shaped: green with black text for primary actions, black outline for secondary.
- Fonts: Bricolage Grotesque for headings, Figtree for body text. Both are self-hosted in `assets/fonts/`.
- Logos: `assets/img/logo-dark.png` on light backgrounds, `logo-white.png` on dark ones.
- The design should stay warm, friendly and uncluttered.

## Tone of writing

- Warm, friendly, plain UK English. Short sentences, no jargon, no hype.
- Write for busy venue owners: lead with the benefit to them.
- Never copy text word for word from the old site or other sources; rewrite it in this tone.
- Sentence case for headings and buttons.

## Pricing (keep consistent everywhere)

- Plans, all per month + VAT: Starter £49, Essentials £79 (marked "Most popular"), Premium £109.
- Extra licences for existing customers: £19 a month + VAT each, for any additional till, kitchen display screen, collection screen or menu screen (digital signage). Self-service kiosks: £19 a month + VAT each from the second kiosk onwards.
- Self-service kiosk: £59 a month + VAT software. POS and kiosk bundle (one till + one kiosk licence) £99 a month + VAT, shown on /pricing (#kiosk-bundle); kiosks are £19 a month + VAT each from the second kiosk onwards. Hardware from £799 + VAT one-off (22-inch package £799, Sunmi or Zebra branded; 27-inch package £1,049, Sunmi branded).
- All prices, including hardware, are shown + VAT.
- Every plan includes 7-day support.
- Enquiries are answered within 2 hours.
- Short-term options are available for one-off events and festivals.
- Complete till kit, one-off (dropdown, Tablet POS first): Tablet POS (Honor X9a 11" Android tablet) £379, Sunmi D3 Mini £449, Sunmi D3 Pro £529, iMin Swan 2 Pro £499, Sunmi D3 80mm £749 (a separate model with built-in 80mm printer and customer display; also in the Hardware page Desktop POS dropdown), all + VAT. Desktop POS system only (no printer, drawer or card machine): Sunmi D3 Pro £409, iMin Swan 2 Pro £369, Sunmi D3 Mini £379. "Additional Handheld POS" listing: Sunmi P3 Mix £399 (chip & PIN) or Sunmi V3 Mix £379 (Tap to Pay via NFC; never say "SoftPOS"), with Tablet / With cradle photo views. Customer display screen: £119 (D3 Pro), £89 (Swan 2 Pro). The iMin Swan 3 Pro is no longer sold. The Hardware page shows no prices; its buttons say "Order Now".
- Warranty: all hardware 12 months manufacturer's warranty; iMin devices 36 months.
- Sunmi P2SE card machine: £189 + VAT.
- Kitchen display screens are NOT in any plan: £19 a month + VAT extra licence per screen. Delivery app integrations (Uber Eats, Deliveroo, Just Eat) may cost extra (asterisk on Essentials "3rd Party Integrations").
- Enterprise band (over £1m a year or multi-site) on Home and Pricing links to `/book-a-demo?enquiry=multi-site#enquiry-form`, which preselects the business type and changes the email subject.
- Online ordering website: included in Essentials and Premium (branded site, collection, delivery, online payments, QR code table ordering, orders straight to till and kitchen).
- Collection display screens: £19 a month + VAT per screen. Customers supply their own TV or monitor.
- Driver collection screens (`/driver-collection-screens`, added November 2026): show delivery drivers and couriers which orders are being prepared and which are ready to collect. £19 a month + VAT per screen; customer supplies the TV or monitor. Products tile, footer Products column, glossary.

## Do not put on the site

- Anything about contracts or contract length (there is a 12-month rolling contract, deliberately not mentioned).
- Set-up fees (one exists, deliberately not mentioned).
- Specific card processing rates. Say rates vary by payment provider.
- "No contracts", "free trial" or "commission-free" claims.
- The old site's "3 steps" hardware layout.

## Hardware shop (/shop)

- Products (shop.html, one card each with an option dropdown; option `data-img` swaps the photo, `data-desc` and `data-includes` (pipe-separated) swap the description and included items; deep links `/shop?product=<id>&option=<value>#product-<id>`): complete till kit (tablet/desktop models above), customer display screen, additional handheld POS, kitchen display screen £399 + VAT (entry level, recommended for up to 150 orders a day) or £549 + VAT (premium), self-service kiosk package with stand and printer (22-inch £799 + VAT or 27-inch £1,049 + VAT, one dropdown), Sunmi P2SE (£189 + VAT), Artech VR1 caller ID (caller ID box for the venue's VoIP line, photo assets/img/products/artech-vr1.webp) £69 + VAT, 80mm x 80mm thermal printer £129 + VAT, 24V steel cash drawer £69 + VAT. Prices live in `SHOP_ITEMS` in the shop page (in pence); options can carry their own prices.
- Delivery: next day delivery via courier, a flat £9.95, or £19.95 when the basket contains a self-service kiosk (`DELIVERY` / `DELIVERY_KIOSK` in main.js; no VAT added on top). VAT at 20% is added to product prices only.
- Terms of sale are at `/terms-of-sale`, linked in the footer and in the checkout agreement box.
- V1 checkout: the order is sent through Formspree (form ID `xrpbvovl`, set in `OPT_CONFIG.orderFormId` in `main.js`) to accounts@oneplustwo.co.uk, with an order reference like OPT-YYMMDD-XXXX. The confirmation screen shows the total and the Viva payment link (https://pay.vivawallet.com/epos-anytime), and Formspree's autoresponse emails the link to the customer.
- V2 (planned): take payment directly with the Viva payment gateway.
- Hardware prices never include software. The till kit, kitchen display screen and kiosk cards carry "Software not included" small print (the `shop-note` line on each card), the checkout agreement mentions it, and section 4 of the terms of sale explains it. Keep this wording in place whenever products or prices change.
- The basket is stored in localStorage under `opt-basket`.
- Voucher codes: managed by staff in the back office (/admin) and saved to `assets/data/vouchers.json`, which `main.js` fetches (`OPT_CONFIG.vouchersUrl`). Each entry is keyed by the SHA-256 hash of `opt-voucher:` + the code in capitals and has `type` ('percent' or 'fixed'), `value` (percent, or pence for fixed), `label`, `active`, `start`/`end` (YYYY-MM-DD, UK dates) and `min` (minimum product spend in pence before VAT), plus `c`, the code and staff note encrypted with `VOUCHER_SECRET`. Never write plain codes into the repo. Discounts apply to products before VAT; delivery is unaffected. Orders include `voucher_code`, `discount` and a full `order_summary` receipt.

## Seasonal content

- The homepage has a "Get ready for the busy season" section (kiosks, events and festivals, kitchen display screens). Elements with `data-season="halloween"` show January to October and `data-season="christmas"` in November and December, switched automatically in `main.js`. Remove or replace the section after Christmas.

## Hidden for now

- The team names, roles and photos on Why us? are hidden until content is ready.

## Products and partners

- Products: self-service kiosks, point of sale, integrated payments, kitchen display screens, collection display screens, online ordering website. Each has its own page, linked from `/products`.
- Hardware brands stocked: Sunmi, iMin (tills), PAX (card terminals) and Zebra (logo in the Hardware page brand row). Specific models now appear on /hardware and /shop (D3 Pro, D3 Mini, D3 80mm kit, P3 Mix, V3 Mix, P2SE, Swan 2 Pro).
- Payment providers: Dojo, Viva.com, DNA Payments, Paynt.
- Delivery apps: Uber Eats, Deliveroo, Just Eat, Uber Direct, Otter. Accounting: Xero.
- Partner logos are in `assets/img/partners/`.

## Cookies and consent

- A cookie banner (built in `main.js`) asks visitors to accept, reject or choose. Choices are stored in localStorage under `opt-cookie-consent`, and the footer "Cookie settings" button reopens it.
- tawk.to is set up (`tawkSrc` in `OPT_CONFIG`). Google Analytics is not yet (`gaId` is empty).
- Google Analytics, tawk.to live chat and the Calendly booking calendar only load after consent. Their IDs go in `OPT_CONFIG` at the top of `main.js` (`gaId` and `tawkSrc`). Never add their scripts directly to pages.
- If a new third-party service is added, add it to the banner's categories and to the privacy policy.

## Connected services

- Enquiry form: Formspree, form ID `xrpbkykb`, on `/book-a-demo`. It includes an optional, unticked marketing consent checkbox (`marketing_consent`).
- CRM: HubSpot (enquiries and marketing emails).
- Company: ONE PLUS TWO EPOS LIMITED, company number 15177821, registered in England and Wales. Registered office: Business Innovation Centre, Binley Business Park, Harry Weston Road, Coventry, CV3 2TX. These details appear in the privacy policy only, not the footer.
- Demo bookings: Calendly, `https://calendly.com/hello-oneplustwo/oneplustwo-website-inquiry-demo`, embedded on `/book-a-demo`. Demos are 30 minutes.
- Analytics: Vercel Web Analytics.

## Before finishing any change

- Check the page on a narrow (phone) screen as well as desktop, with no sideways scrolling.
- Keep headings in order (one `h1` per page), links working, and images with `alt` text.
- Keep prices and claims consistent with the lists above.

## Homepage

- "Trusted By" venue logos run as a sliding carousel (two copies of the list in `.logo-marquee`; the second is `aria-hidden`). Add a new logo to both lists, greyscale like the others. Reduced-motion users get a static, centred row.
- Plans: Loyalty Scheme is in Essentials (and so Premium), not Starter.

## System status page

- `/status` (status.html) reads `assets/data/status.json` (services, incidents, planned maintenance; no-cache header in vercel.json). `main.js` renders it and shows a dismissible alert bar above the header on every other page when something is wrong or maintenance is due within 24 hours. How to edit it: STATUS-GUIDE.md. Linked as "System status" in the footer Company column.

## Back office (/admin)

- Staff-only CMS at `/admin`, explained in ADMIN-GUIDE.md (setup steps, roles, limits). Sign-in is with a work Microsoft 365 or Google Workspace account (`AUTH_PROVIDER`); the staff list and roles are in the `ADMIN_USERS` environment variable in Vercel.
- `middleware.js` protects `/admin`, `/api/admin` and `/api/auth/login`. If `ADMIN_BASIC_USER` and `ADMIN_BASIC_PASS` are set in Vercel, it first asks for that shared browser username and password (HTTP Basic authentication), then checks the staff session. `/api/auth/callback` stays outside it so the return from Microsoft or Google always works. Server code is in `api/` (Node, no dependencies, two functions: `api/auth/[action].js` and `api/admin/[action].js`; shared code in `api/_lib/`). The interface is `admin/` (plain HTML, CSS and JS, reusing the brand colours and fonts).
- Publishing commits to GitHub through the API (`GITHUB_TOKEN`, `GITHUB_REPO`, `GITHUB_BRANCH`), so Vercel redeploys. The back office may only write root `*.html` pages, `assets/data/status.json`, `assets/data/vouchers.json` (through the vouchers route) and images under `assets/img/`.
- The page editor only rewrites what is inside `<main>` plus the `<title>`, meta description and `og:` title/description. Sections are the direct `<section>` children of `<main>`; hiding one adds the `hidden` attribute. Keep that structure on new pages so they stay editable, and keep the header and footer outside `<main>`.
- Section templates for "Add a section" are in `TEMPLATES` in `admin/admin.js` and use the site's existing classes.
- `/admin` and `/api` are blocked in robots.txt and sent with `noindex` and `no-store` headers (vercel.json).


## Added October 2026

- Never name Bombay Bites on the site (it is an internal test store).
- Online reservations and table bookings are included in Essentials (and so Premium). The £99 POS and kiosk bundle box on /pricing is headed "The ultimate bundle" and must say it covers software licences only, not hardware.
- Products: Table bookings (`/table-bookings`, written from the live reservation form: guest details, number of guests, date and time within opening hours, special occasion, allergies, note, "Table area" dropdown with live table status; small demo script in main.js) and Menu screens and digital signage (`/digital-signage`, £19 a month + VAT licence per screen). Both on /products and in the footer Products column.
- Who we serve: Food halls (`/food-halls`, the whole hall and every vendor on one centralised system), on /who-we-serve and in the footer.
- EuroCIS 2027 (16 to 18 February 2027, Messe Düsseldorf): subtle strip on the homepage linking to `/eurocis-2027`. No separate Calendly event (free plan): visitors book on the existing demo link for 16 to 18 February 2027, then email hello@oneplustwo.co.uk with the subject "EuroCIS show appointment" (the Calendly form has no notes box). Stand: Hall 5, Booth 5A10.
- Retail wording: avoid "shop"/"shops" for retail businesses (it suggests small businesses). Use retailers, grocers or stores. The header "Shop" button is the hardware shop and stays.
- Retail page recommended hardware shows Weighing scales instead of Till terminals.
- Changes go to a branch and a pull request first, so Vercel builds a preview; merge to the production branch only after the preview is approved.

## AI search (AEO) and structured data

- Pages carry JSON-LD in `<head>`: Organization on the homepage, FAQPage on every page with an FAQ list, the plans and the POS and kiosk bundle on /pricing, and the shop products on /shop. All of it except Organization is generated by `python3 tools/build-structured-data.py`, which reads the visible page. Run it after changing any FAQ, plan price or shop product, including after edits made in the back office, so the structured data never disagrees with the page.
- The Who we serve pages (restaurants, cafes, takeaways, events and festivals, food halls, retail) each have an FAQ section before the closing call to action. Answers open with a direct reply and only state facts already on the site.
- `llms.txt` at the site root is a plain summary of the business, products and prices for AI tools. Update it whenever prices or products change.

## Blog

- Live at `/blog` since November 2026, linked in the header menu (after "Why us?") and the footer Company column. Articles are at `/blog/<slug>`.
- Articles are written as Markdown in `content/blog/<slug>.md` (header block explained at the top of `tools/build-blog.py`), then `python3 tools/build-blog.py` builds `blog/<slug>.html`, the listing inside `<main>` of blog.html, and the blog entries in sitemap.xml and llms.txt. Don't edit `blog/*.html` or the blog.html listing by hand, and don't edit them in the back office: the next build overwrites them. `content/` and `tools/` are kept off the live site by `.vercelignore`.
- Author: Faris A., Admin & Digital Media (LinkedIn https://www.linkedin.com/in/faris-afghan-94362a39b/), set in `AUTHOR` in build-blog.py. Each article shows a linked byline and an "About the author" box; build-blog.py also writes the author page `/authors/faris-a` (ProfilePage + Person structured data, in sitemap.xml). Every article opens with a "Quick answer" box (40 to 60 words) for AI search, and only states facts and prices already on the site. Use the site's illustrations unless the user supplies photos; ask the user for images and, for customer stories, real facts and quotes before writing.
- Publishing for now: the user sends a topic, Claude drafts it and opens a pull request with a preview. A "Blog posts" section in the back office is planned for later.

## Caller ID & Pay by Link

- Product renamed "Caller ID & Pay by Link" (Products tile, footer, page title) in November 2026; the URL stays `/caller-id` (`/pay-by-link` redirects to `/caller-id#pay-by-link`). Pay by link, confirmed by the user: staff send the customer a secure payment link by text message during a phone order, and the customer pays on their own phone. Included in Essentials (and so Premium). Don't name payment providers for it, and don't describe when the order reaches the kitchen. It's on the caller ID page (`#pay-by-link`), the Takeaways features list and FAQ, and the glossary.

- `/caller-id` (Products card, footer Products column, Takeaways recommended hardware and features). Confirmed by the user in November 2026: the Artech VR1 connects to the venue's VoIP phone line; the caller's number fills in on the EPOS, and for repeat customers their name and address show too. Included in Essentials (and so Premium). VoIP only, not ordinary landlines. The VR1 (£69 + VAT, in the shop) is required.

## SEO build steps (November 2026)

- Hardware model pages at `/hardware/<slug>` are built from `content/hardware.json` by `python3 tools/build-hardware-pages.py` (no prices, like the Hardware page; "Order now" deep-links to the shop; each page writes its own Product, FAQ and breadcrumb structured data). Linked from the Hardware page till cards.
- `/glossary` (glossary.html, root page) lists plain-English definitions; its DefinedTermSet structured data is generated by build-structured-data.py from the `glossary-item` entries. Linked in the footer Company column.
- Blog articles can list `related:` root pages; build-blog.py then adds a "From the blog" section (`data-blog-links`) before the closing call to action on those pages, and refreshes it on every build. `seo_title:` gives a shorter browser/Google title.
- build-structured-data.py also writes BreadcrumbList for root pages with a breadcrumb link, and WebSite on the homepage.
- `tools/optimise-images.py` adds image width/height and lazy loading below the first section. `node tools/build-og-images.js` makes a 1200x630 sharing image per page in `assets/img/og/` and sets og:image.
- After any content change, run in this order: `python3 tools/build-blog.py`, `python3 tools/build-hardware-pages.py`, `python3 tools/build-structured-data.py`, `python3 tools/optimise-images.py`, `python3 tools/update-sitemap-lastmod.py`, `node tools/build-og-images.js`.

## Zempler Bank partner offer (November 2026)

- Customers who open a Zempler Bank business account through https://www.zemplerbank.com/landing/business/go/generic/?PC=BAS480 get £100 off their EPOS kit. Shown as a subtle "Partner offer" strip (`.partner-strip`) on /shop (under the intro) and /pricing (under the ultimate bundle); links use `rel="sponsored noopener"`.
- The strip shows the Zempler Bank logo (`assets/img/partners/zempler-bank.png`). There is no checkout tickbox (removed at the user's request) and no automatic discount; staff apply the £100 themselves.

## Google structured data fixes (November 2026)

- Search Console flagged non-critical Product snippet and Merchant listing warnings. The shop markup now lists one Product per option (each model with its own price, image and brand where the option names a single manufacturer: Sunmi, iMin, Honor, Artech), each with availability InStock, new condition and UK shipping details (£9.95, or £19.95 for kiosk packages; next day courier). Products whose brand isn't stated on the site (kitchen screens, printer, cash drawer, 22-inch kiosk that can be Sunmi or Zebra) have no brand.
- The pricing page plans are marked up as a Service (subscription software), not a Product. Hardware model pages carry no Product markup because they show no price.
- Not added on purpose: review and aggregateRating (there are no genuine product reviews; never invent them) and hasMerchantReturnPolicy (waiting for the user to decide, since business buyers have no automatic right to return).

## OnePlusTwo Manager app privacy policy (December 2026)

- `/ai-app-privacy` (ai-app-privacy.html) is the privacy policy for the OnePlusTwo Manager phone app (called OnePlusTwo Assistant in earlier versions), supplied by Abdullah. Version 3 (last updated 8 December 2026) added staff records, costs entered in Finances and a "Delete your data" section (`#delete-your-data`), which app stores may link to directly. Version 4 (last updated 17 December 2026; supplied with a "[publishing date]" placeholder that was filled with the publishing date) added encrypted sessions, menu changes, the Customers page, text campaigns through ClickSend, Google ML Kit and the camera for till linking. A 17 December revision changed the marketing landing page host from Netlify to Vercel. Version 5 (last updated 22 December 2026) added table bookings, notifications (Google Firebase Cloud Messaging and Apple) and the record of what a login has already seen. Version 6 (the same day) added OpenAI, which turns voice recordings into text. The address is built into the app and given to Google Play and the App Store: never rename, move, redirect, delete or put it behind a login or cookie wall.
- Don't change its wording or "Last updated" date; the answers given to Google and Apple must match it word for word. Changes come from Abdullah as a new version. Header and footer may be updated like any other page.
- Linked as "App privacy policy" in the footer (next to "Privacy policy") on every page, and listed in sitemap.xml. The website privacy policy (/privacy-policy) is separate.

## SEO and AEO audit fixes (December 2026)

- From the audit PDF the user supplied on 3 December 2026. Prices now agree everywhere: complete till kits from £379 + VAT (Tablet POS) or £449 + VAT (desktop, Sunmi D3 Mini); kiosk software on its own £59 a month + VAT is on /pricing (bundle box) and in llms.txt.
- Keyword H1s on sector, software, hardware and main product pages (e.g. "Cafe POS system that keeps the morning queue moving"); longer titles (about 55 to 64 characters) on the short ones.
- Sector pages (restaurants, cafes, takeaways, events and festivals, food halls, retail) open with a "Quick answer" box (`.quick-answer--page`, 40 to 60 words, facts already on the site) in its own section after the hero. /pricing has a "Key facts" table (`.key-facts`) before the blog links; keep it in step with the pricing list above. It deliberately has no contract row.
- /integrations has more detail per group and an FAQ. At the user's request (December 2026) it has no quick answer box: that text is the first FAQ question ("What does OnePlusTwo integrate with?"), and its page head uses `page-head--compact` so the Payments logos show without scrolling. Don't add a quick answer box back there. Product pages carry a small "New to the jargon?" link to their glossary term (`.glossary-hint`); quotes link to /customers (`.quote-more`); /software links to /why-us.
- Organization schema on the homepage has `@id` https://www.oneplustwo.co.uk/#organization, alternate names, legal name, founding date, slogan, knowsAbout, the Companies House number, and in sameAs its Companies House page and the Google Business Profile (https://share.google/gIFvxppXJUL0D2ZJ3) and Trustpilot (https://uk.trustpilot.com/review/oneplustwo.co.uk). WebSite, BlogPosting publisher, pricing provider and shop sellers point to that `@id`.
- build-structured-data.py also writes: BreadcrumbList on every root page except the homepage and 404; Service with an AggregateOffer (from the plan prices) on the sector pages; AboutPage (why-us), ContactPage (book-a-demo), CollectionPage (blog) and Event (eurocis-2027); a £59 kiosk software offer on /pricing.
- build-blog.py writes an RSS feed at /blog/feed.xml (linked from blog pages) and shows "Updated <date>" when an article has a later `updated:` date. `tools/update-sitemap-lastmod.py` sets sitemap lastmod to when each page's content (title, description, <main>) last changed in git; it needs full git history.
- `/.well-known/security.txt` (contact hello@oneplustwo.co.uk, expires end of 2027: renew it before then).
- Not done on purpose: contract terms (never on the site), Review markup on /customers (self-serving reviews), prices in hardware model page schema (those pages show no prices), returns policy markup (awaiting the user), comparison pages and new articles (need research and sign-off), IndexNow (needs a deploy hook), off-site work.
