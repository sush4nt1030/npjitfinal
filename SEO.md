# NISC website SEO

These are the search-engine settings for https://www.nepalgunjitcommunity.com. The first section lists what is already done in the code. The second section lists the steps only you can take, which make the biggest difference to ranking.

## 1. Done in the code

| Area | What it does |
|---|---|
| `sitemap.xml` | Lists every page, plus every event, update, project, opportunity, milestone, team member and resource, with last-changed dates. |
| `robots.txt` | Lets search engines crawl the site, keeps them out of `/admin/`, and points them to the sitemap. |
| Titles | Pages use keyword titles such as "Tech Events, Hackathons & Sessions in Nepalgunj · NISC". Event, update and profile pages use the item's own name. |
| Descriptions | Every page has a meta description, and detail pages use the item's own summary. |
| Canonical URLs | Every page names one official address, so `index.html`, `/` and `?id=` versions are not treated as duplicates. |
| Social previews | Facebook, WhatsApp, LinkedIn and X (`og:` and `twitter:` tags) get absolute image URLs. Event pages share the event banner. |
| Structured data | Organization + WebSite (with site search) on the homepage. Event (date, venue, organiser, registration link) on event pages. NewsArticle on updates, Person on team profiles, FAQPage on the FAQ page and breadcrumbs on detail pages. |
| No-index | The 404, search and registration pages are kept out of results. |
| Location signals | Nepalgunj, Banke and Lumbini Province appear in titles, text and structured data. |
| Automatic updates | `.github/workflows/seo.yml` reruns `tools/seo.py` after every content change, including edits made in the admin panel, so the sitemap stays current. |

To rebuild by hand: `python3 tools/seo.py`

## 2. Your steps (in this order)

1. **Google Search Console** (https://search.google.com/search-console)
   1. Add the property `https://www.nepalgunjitcommunity.com`.
   2. Verify it with the DNS TXT record at your domain provider.
   3. Go to **Sitemaps** and submit `sitemap.xml`.
   4. Use **URL inspection** on the home page and the HackFest event page, then click **Request indexing**.
2. **Bing Webmaster Tools** (https://www.bing.com/webmasters): choose "Import from Google Search Console". This also covers DuckDuckGo and Yahoo.
3. **Google Business Profile**: create a profile for "Nepalgunj IT Students Community (NISC)", category Non-profit organization / Community group, in Nepalgunj. Add the website link and logo. This matters most for searches like "IT community Nepalgunj".
4. **Social links**: fill in Facebook, Instagram, LinkedIn and GitHub in the admin panel (**Site settings → Social**). They are empty now. Once filled, they appear on the site and help Google link your profiles to the website.
5. **Backlinks**: ask partners to link to `https://www.nepalgunjitcommunity.com`. Good candidates:
   - HackFest 2026 / Cyberium Technologies
   - INNEX 2026 / ICEC-FWU
   - WordCamp Nepal
   - the colleges your members study at
6. **Post regularly**: publish an update after every session, partnership or event (photos, what was learned, who took part). Fresh, local and specific pages rank best.
7. **Use the same name everywhere**: write "Nepalgunj IT Students Community (NISC)" on every profile, poster and post, and link to the website.

## 3. Search terms the site targets

- NISC
- NISC Nepalgunj
- Nepalgunj IT Students Community
- IT community Nepalgunj
- tech community Banke
- hackathon Nepalgunj
- HackFest 2026 Nepalgunj
- coding / programming classes Nepalgunj (free)
- IT students Lumbini Province

Ranking takes time. Expect brand searches ("NISC Nepalgunj") within days to a few weeks of Search Console indexing, and wider terms after months of regular updates and backlinks.
