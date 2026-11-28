# eTravelsHUB V2.3

## Upgrade / deployment
1. Back up your current deployed site (including any photographs you already installed).
2. Extract this ZIP and upload its contents into your hosting document root, alongside your existing `assets/images/destinations/*.webp` files. Do not delete your photographs. Replace matching HTML, CSS and JS files. `index.html` is the home page.
3. For local testing, open a terminal in the extracted folder and run `python -m http.server 8000`, then open http://localhost:8000/ in a browser. For production, use HTTPS static hosting. No build process or external JS libraries needed.
4. Hard refresh (Ctrl+F5). About Us is linked explicitly to `about-us.html`; `about-us/index.html` is retained for older URLs. Policy pages are explicit `.html` paths.

## Search
54 sample itineraries (12 prior + 42 additional). Destination directory includes cities, countries, aliases and regions; autocomplete shows whether an itinerary is linked. Search returns relevant itinerary matches with region and travel-party filters. Unmatched destinations offer a custom quote with destination and party type prefilled. The itinerary button opens day-by-day details. All rates and availability are on request. No confirmed supplier inventory is implied. New itinerary content is indicative and should be checked against supplier offerings before publication.

## Images
Existing local WebP support and SVG fallbacks retained. New itinerary cards have text placeholders until matching WebP photos are added; no new real photos are included. See `assets/images/destinations/PHOTO_FILENAMES.txt`. The optional installer only downloads the original 12 photos and does not rewrite website code. Use only images you have rights to publish and verify attribution. Photo sources and licences should be checked before use.

## Policies
The supplied booking/cancellation and privacy PDFs are retained; the web pages preserve substantive wording with cleaned layout. Cancellation/refund and rescheduling anchors are provided. The terms page is an informational summary linking to those policies, not a newly approved contract. The 30-day cancellation overlap, rescheduling contradiction and privacy address should be reviewed before publication.

## Test scope
Browser-rendered HTML/CSS/JS tested for Agra results, itinerary dialog, custom quote prefill, About Us and policy page rendering and mobile About Us layout. Local navigation path checks and static source checks performed. Live deployment, WhatsApp sending, inventory, payments, live performance and photo downloads are not verified.
