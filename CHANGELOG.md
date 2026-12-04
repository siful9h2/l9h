# Website changelog

## 2026-12-04
- PR #16 (photos batch 4) approved by the owner in chat and merged into staging; goes live with the Sat 2026-12-05 publish. Naver Search Advisor ownership verified by the owner.
- Extra publish at owner request (main@ae09d8a), confirmed live: Naver file returns 200, homepage shows the Meetup line.
- Naver Search Advisor (South Korea): ownership file navera3a37584b5b10fb85ddb36b7721463b7.html added to the site root (owner downloaded it from Naver). Site tools now skip naver*/google*/seznam* verification files.
- Meetup group (owner approved, done in his signed-in browser): renamed to 'San Diego Internal Kung Fu, Tai Chi & Qigong'; About text rewritten (spelling fixes: Haumea Lefiti, Chin Cheng-Yen; Santee; free first martial arts class; link to https://l9hkungfu.com); topics: MMA removed, Tai Chi, Qi Gong, Baguazhang, Moving Meditation added. No events yet (owner to give day/time/place).
- Meetup (owner request): homepage school schema sameAs now includes https://www.meetup.com/san-diego-martial-arts-meetup-group; contact section adds 'Also on Meetup: San Diego Martial Arts Meetup Group' (translated into 12 languages). Owner to add l9hkungfu.com to the Meetup group page.

## 2026-12-03
- Google Search Console: requested indexing for the Kung Fu Etiquette post and the 10 Korean/Czech pages (country pages en+ko/cs, Shih Shui, Taoist Lovemaking, worldwide); quota reached at /blog.
- Proposal (photos batch 4): Chiao page portrait replaced with #7 (owner); Shih Shui drawing (#12) above 'Who Can Learn It'; McNeil with steel balls (#14) on Iron Hand; McNeil Ba Kua (#30) also on the Ba Kua page; Ajay with McNeil on the instructor page near the bottom (#2, owner). Ba Kua header already shows #6. #24 (Hsu Tin Ming) on hold. Captions translated.
- Contact form: Netlify notification emails came with Arabic field labels, because Netlify registered the 'inquiry' form from a translated copy of the homepage. The language copies no longer carry data-netlify (build_lang_pages.py strips it), so only the English form defines the labels; translated pages still submit to the same form.

## 2026-12-02
- Page speed (owner request, PageSpeed report): photos resized and recompressed, WebP copies served via <picture>, below-the-fold photos lazy-load, hero photo loads first; Google Fonts and i18n.js no longer block rendering; photos cached for a week (_headers). Looks identical. Local Lighthouse on the homepage: mobile 79 -> 99, mobile LCP 5.6 s -> 1.7 s; desktop 98 -> 100. New tool: tools/optimize_images.py.
- Google Search Console: requested indexing for the 10 new country pages (UK, Canada, Australia, Netherlands, France en/fr, Germany en/de, Brazil en/pt) and a re-crawl of /worldwide; daily quota reached at the 11th. Marked in tools/indexing-queue.md.

## 2026-10-03
- Canonical, og:url and schema URLs now use the live address (https://l9hkungfu.com/page) instead of www + .html, so Google gets one consistent address per page.
- Fixed Sifu Chin Cheng-Yen's name on the homepage lineage section and the instructor page (was "Chin Chen-Yen" / "Ching Chen-Yen").
- Added sitemap.xml listing all 22 public pages and robots.txt pointing to it.
- Added CLAUDE.md with the rules the weekly website agent follows.

## 2026-10-03 (later)
- Homepage now says where and how classes happen: private instruction in Santee, CA (San Diego County), by appointment, with a free first class. Added in all 11 languages.
- Homepage title, description, social preview text and search markup updated to name Santee and the free intro class.
- Agent rules: history and lineage content now needs the owner's approval; added confirmed school facts.

## 2026-10-03 (blog launch)
- Launched the blog (/blog) with post #1: "The Devastating Style of Hsing-I, Part 1: Origins and the Eight Fundamentals" by Sifu James W. McNeil (from his September 2015 newsletter).
- Corrected the Yue Fei dates in that post to Yue Fei (1103-1142), Sung dynasty (960-1279), as the owner asked.
- "Blog" added to the menu on every page (translated on the homepage); the Hsing-I page links to the series.
- Added blog-calendar.json (release schedule) and tools/blog.py (release + QA checks). Remaining posts are scheduled weekly on Thursdays.

## 2026-10-03 (mobile)
- Owner approved the mobile proposal: phones now get a tap-to-open menu and a light parchment reading theme (desktop unchanged). Files: mobile.css, mobile-menu.js, linked from every page.

## 2026-10-03 (SEO run)
- No blog post due (next: Hsing-I Part 3 on Thu Oct 8).
- All 11 system pages and the instructor page now name Santee, CA (San Diego County) in their titles, search descriptions and social previews, using the spellings people search for (Tai Chi, Xing Yi Quan, Baguazhang, Qigong). Why: these pages only said "Southern California", and local searches use the town/county.
- Added search markup (Course for each system page, Person for the instructor page) linking them to the Santee school.
- Each system page's closing "Begin Your Path" box now says classes are in Santee, by appointment, with a free first class; instructor page labels say Santee instead of Southern California.
- Question for owner: Hsing-I, Ba Kua and instructor pages mention "small classes/small groups"; confirmed facts say classes are private. Left as is pending an answer.
- Owner answers: classes are one-on-one or small groups (so the "small classes/groups" wording stays; recorded in CLAUDE.md). Hsing-I Part 2 is on hold until the owner finds it (noted in CLAUDE.md).
- Added Google Search Console verification tag to the homepage.

## 2026-10-04
- Owner asked to hold the Hsing-I series until Part 2 is found: Parts 3 and 4 (were Oct 8 and Oct 15) are now on hold in blog-calendar.json. Taiwan & Thailand trip post stays on Oct 22.
- Owner moved the Taiwan & Thailand trip post from Oct 22 to Thu Oct 8 to fill the gap.
- Set up IndexNow (key file in site root) so new and changed pages can be submitted to Bing and other engines; added the ping step to the release procedure.
- Owner request: "Sifu Chin Cheng-Yen" is now "Master Chin Cheng-Yen" everywhere (his page, the Tzu Men Chuan page, all menus and teacher lists, and all 10 homepage translations), matching the other masters.
- Proposed a new blog post for the owner to read: "Why the Internal Arts Must Be Taught in Person" (PR #4 against drafts/blog). It is not scheduled until he approves it and picks a date.
- Fixed: "Send Inquiry" and red "Begin Your Path" buttons had dark text on phones; now white.
- Owner approved post #4, "Why the Internal Arts Must Be Taught in Person"; merged into drafts and scheduled for Thu Oct 15.
- Owner approved: light parchment reading theme now applies on desktop too (same as phones).
- Speed: added preconnect hints for Google Fonts on every page (PageSpeed mobile score was 88; first paint 3.1s).
- PageSpeed fixes: missing photos no longer requested (no more 404 console errors), higher contrast on the homepage quote credit, security headers added (_headers), new tools/blog.py photos command.
- Netlify production deploys appear paused (Free plan credit limit, about 20 deploys a month; ~23 pushed since Oct 3). The preconnect and PageSpeed fixes are on GitHub but not live yet. Added netlify.toml so pushes that only touch notes or tools are not deployed, plus a one-push-per-run rule.
- Owner chose to wait for the Netlify reset (Oct 25) and publish once a week from now on. New staging branch holds all changes; weekly publish on Thursdays starting Oct 29. Blog posts moved: Taiwan & Thailand trip to Oct 29, "Why the Internal Arts Must Be Taught in Person" to Nov 5.
- Owner request: removed the Taiwan & Thailand trip post from the calendar (draft kept unpublished on drafts/blog); "Why the Internal Arts Must Be Taught in Person" moved up to Thu Oct 29.
- Started the owner's running update log (tools/update-log.csv, plus an Excel export script) with every update since Oct 3.
- Owner approved homepage banner (Lo Shu grid, option C): images/hero.jpg added, shown at 60% opacity in full colour; alt text updated. Goes live with the Oct 29 publish.
- Owner-provided candid photo of Ajay training with Master McNeil: cropped, black-and-white with warm tone, added with caption under "Study Under Master McNeil" on the instructor page. Goes live Oct 29.

## 2026-10-05 (Monday SEO run, on staging)
- Homepage: shorter Google title and description (were 73 and 207 characters, so Google cut them off); now name kung-fu and tai chi classes in Santee within the visible length. Title/description only; page text and translations unchanged.
- Six teacher pages: each had the same generic Google description; now each has its own title and description built only from facts already on that page (systems taught, years, who they taught), plus social-sharing preview tags. Lineage page title now says "Little Nine Heaven Kung-Fu Lineage". No historical claims changed.
- No blog post due (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29). Site not yet showing in web search results for site:l9hkungfu.com.
- Questions for owner: shop page shows placeholder products; Hsu page dates (trained 1977-1984 vs. died 1983).

## 2026-10-07 (whole-site translation)
- Every page can now be read in all 10 languages, not just the homepage: Chinese, Spanish, French, German, Portuguese, Russian, Japanese, Thai, Arabic (right-to-left) and Hindi. The owner asked for this.
- The language picker is on every page's menu. The chosen language is remembered and carried on every link (?lang=xx), so a visitor who picks a language stays in it as they browse.
- Moved the homepage translations out of index.html into shared files (i18n.js + lang/*.json). index.html is about 130KB lighter, which helps load speed.
- Language picker and per-language font styles moved from the homepage into mobile.css so every page shares them.
- tools/blog.py now adds the translation script to released posts and checks every page has it; new tools/i18n_missing.py lists text that still needs translating.

## 2026-10-08 (Thursday SEO run, on staging; no publish until Oct 29)
- Added breadcrumb search markup (Home > page, Home > Lineage > teacher, Home > Blog > post) to 22 pages, so Google can show a clean page trail in results and understand how pages fit together. Markup only; nothing visible changes.
- Homepage contact section label now says "Santee, California" instead of "Southern California" (local search signal); added the translation in all 10 languages. The lineage and McNeil pages keep "Southern California" (history content).
- Proposal PR #6 (against staging): homepage FAQ section with FAQ search markup, built only from confirmed facts, in all 11 languages.
- Search check: site:l9hkungfu.com still returns no results in web search. Local searches for "tai chi Santee" are dominated by the City of Santee's senior tai chi listings.
- No blog post due (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29). The live-site check couldn't be done this run (page fetch permission timed out); no main push was needed.

## 2026-10-12 (Monday SEO run, on staging; no publish until Oct 29)
- Every public page now has a social-share preview image (og:image + twitter:image), so shared links show a picture. Uses images already on the site: the homepage banner by default; Hsing-I, Chen Tai-Chi, blog and instructor pages use their own photos. tools/blog.py now adds these tags to released posts and QA flags pages without one.
- Homepage school markup: added an @id, image and founder (Sifu Ajay Kumra), linked each course to its page, and added the three systems that were missing (Chi-Kung, Shih Shui, Tzu Men Chuan). System pages and the instructor page now point to the same school/person @ids so Google ties them together. Markup only.
- Shop page set to noindex and removed from sitemap.xml while it still shows placeholder products ("Product Name", "$00"); thin placeholder pages can drag down how Google rates a small site. Page and menu link unchanged. Switch back once real products are listed.
- Index check: site:l9hkungfu.com searches still return nothing, including Hsing-I Part 1 (released Oct 3, 9 days ago). Page has index,follow, a correct canonical and is in the sitemap; owner asked to check Search Console's Pages report and request indexing.
- No blog post due (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29). Live-site fetch not possible this run (fetch permission timed out); no main push needed.

## 2026-10-15 (Thursday SEO run, on staging; no publish until Oct 29)
- Five system pages now link the teacher they name to that teacher's page, inside the existing sentence (Chen Tai-Chi → Master Pan Wing-Chow, Hsing-I → Master Hsu Hong-Chi, Little Nine Heaven and Shih Shui → Grandmaster Chiao Chang-Hung, Tzu Men Chuan → Master Chin Cheng-Yen). Wording unchanged; links help Google connect each art to its lineage and help visitors explore. Linked versions of the five paragraphs added to all 10 language files.
- sitemap.xml "last modified" dates updated to when each page actually last changed (were all Oct 3), so Google knows which pages to re-crawl after the Oct 29 publish.
- Search check: site:l9hkungfu.com still returns nothing in web search. Live-site fetch not possible this run (network permission); no main push needed.
- No blog post due (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29).

## 2026-10-16 (owner request, on staging)
- Master Hsu Hong-Chi's page: year of death changed from 1983 to 1984, as the owner confirmed (matches McNeil studying with him 1977-1984). Updated in all 10 language files.
- Noted for owner: the same sentence says Grandmaster Chiao accepted McNeil "after" Master Hsu's death, while other pages say McNeil trained with Chiao from 1983. Left unchanged pending his answer.
- Owner then decided to keep 1983 for Master Hsu's death (and 1983 for McNeil starting with Grandmaster Chiao, "after which" wording kept). Hsu page and translations restored to 1983; nothing about this goes out on Oct 29.
- Owner request: Master Hsu's page now says McNeil studied with him 1977-1983 (was 1977-1984), matching Master Hsu's death in 1983. Fact box and paragraph, all 10 language files.
- Owner approved PR #6: homepage FAQ section (6 questions, FAQ search markup, all 11 languages) merged into staging. Goes live with the Oct 29 publish.
- Owner request: added a 7th FAQ question, "Can I learn Shih Shui Gong (Bone Marrow Washing)?", noting it is taught only privately (plus FAQ search markup and all 10 translations). Other details come from the Shih Shui page.

## 2026-10-16 (owner request: earlier publish)
- Owner approved publishing on Sunday Oct 25, the day Netlify deploys resume, instead of waiting until Thursday Oct 29. The live site still has the Oct 4 version, whose sitemap is missing /blog and the Hsing-I Part 1 post. A one-time scheduled run will do this publish. The regular Thursday Oct 29 publish still goes ahead with that day's blog post.

## 2026-10-19 (Monday SEO run, on staging; next publish Sun Oct 25)
- Found that the Chi-Kung (Qigong) page is orphaned: no page links to it (it is missing from the Systems menu, the systems list at the bottom of each system page and the homepage cards), so Google and visitors can barely reach it, even though "qigong" is one of the main local searches.
- Text/SEO fix on staging: the Shih Shui page's existing word "chi-kung" now links to the Chi-Kung page, and the Chi-Kung page's mention of Hsing-I links to the Hsing-I page. Wording unchanged; linked versions added to all 10 language files. Added the missing "Chi-Kung" label translation (ja, zh, ru, ar, hi, th). Sitemap dates for both pages updated.
- Proposal PR #7 (against staging): add Chi-Kung to the Systems menu on every page, to the systems list on system pages, as an 11th homepage card, and link it from the homepage FAQ answer.
- update-log.csv: rows waiting for publish now say they go live Sun Oct 25 (the approved early publish), not Thu Oct 29.
- Index check (Monday): site:l9hkungfu.com still returns nothing in web search, including Hsing-I Part 1 (released Oct 3, 16 days ago). Checked the post: index,follow, correct canonical, in the sitemap on main. Most likely cause: the live site is still the Oct 4 version and its sitemap/links reach Google only after the Oct 25 publish. Owner told.
- No blog post due (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29). Live-site fetch not possible this run (fetch permission timed out); no main push.

## 2026-10-22 (Thursday SEO run, on staging; next publish Sun Oct 25)
- All 11 system pages: the main section heading (an H2 that repeated the page's H1 word for word) now names the art plus "in Santee", e.g. "Ba Kua Chang in Santee", "Chen Tai-Chi in Santee"; the Chi-Kung page's says "Chi-Kung (Qigong) in Santee", the spelling most people search. Why: duplicate headings carried no extra signal, and local searches pair the art with the town. Translations added for all 10 languages; sitemap dates for the 11 pages updated.
- Dry-ran next Thursday's release ("Why the Internal Arts Must Be Taught in Person", Oct 29) in a scratch copy: it releases cleanly and QA passes. Nothing committed for it.
- To do at the Oct 29 release: the blog page's description, social preview and "Writings · Sifu James W. McNeil" eyebrow say all posts are by Sifu McNeil, but the Oct 29 post is by Sifu Ajay Kumra. Update that wording (and its translations) in the same publish, without changing what it says about Sifu McNeil.
- Search check: site:l9hkungfu.com still returns nothing; the Oct 25 publish (sitemap with /blog and the Hsing-I post) is the next step for indexing. Live-site fetch blocked from this run's network; no main push (not a publish day).

## 2026-10-25 (one-time owner-approved Sunday publish)
- QA passed on staging; merged staging into main (fast-forward to f032a33) and pushed main once at 17:08 UTC. This publishes everything saved up since Oct 4: full site in 10 languages, homepage FAQ (7 questions), sitemap with /blog and the Hsing-I Part 1 post, social preview images, better Google titles/descriptions, breadcrumb and school markup, Chi-Kung links, "in Santee" headings, Master Hsu date fix, banner and instructor photos, speed and security fixes.
- No blog post released (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29).
- Live-site check NOT possible: this run's page fetches (sitemap.xml, homepage) were blocked by an unanswered fetch permission, so the deploy could not be confirmed and IndexNow pings could not be sent. update-log.csv rows left as "Waiting for weekly publish" until a run confirms the live site; owner asked to check. Main was not pushed again.

## 2026-10-26 (Monday SEO run, on staging; next publish Thu Oct 29)
- Blog page prepared for Thursday's post by Sifu Ajay Kumra (the first post not by Sifu McNeil): eyebrow now "Writings · Sifu James W. McNeil & Sifu Ajay Kumra", subtitle "Hsing-I, Tai-Chi, Ba Kua and the Internal Arts" (was "From the Little Nine Heaven Newsletter"), intro says many posts are adapted from Sifu McNeil's newsletters and others are by Sifu Ajay Kumra (the sentence about Sifu McNeil unchanged). Meta/og description, Blog JSON-LD description and title ("Internal Kung-Fu & Tai Chi Blog | Little Nine Heaven SoCal") updated. All 10 translations added. Dry-ran Thursday's release in a scratch copy: QA passes. If the Oct 29 post has to be skipped, revert this wording before publishing.
- Homepage meta description: adds the searched spellings "Xing Yi" and "Qigong" (152 chars). Sitemap dates for / and /blog updated.
- Live-site check of the Oct 25 publish still not possible (page fetches blocked from this run's network). Must be confirmed before Thursday's main push.
- Index check (Monday): site:l9hkungfu.com still returns no results in web search, including Hsing-I Part 1 (released Oct 3, 23 days ago; reached the live sitemap only with the Oct 25 publish). Owner asked to check Search Console.
- No blog post due today (next: "Why the Internal Arts Must Be Taught in Person", Thu Oct 29). PR #7 (Chi-Kung in menu/homepage) still open.

## 2026-10-29 (Thursday weekly publish)
- Released the scheduled blog post "Why the Internal Arts Must Be Taught in Person" (Sifu Ajay Kumra) on staging with tools/blog.py (blog list, "From the Blog" boxes, sitemap rebuilt; QA passed). Post body was already translated; added the blog-card label and summary in all 10 languages.
- Live-site check of the Oct 25 publish still not possible from this run (page fetches blocked: curl gets a proxy 403, WebFetch permission timed out).
- QA passed; merged staging into main (fast-forward to 4c4fe93) and pushed main once at 16:13 UTC. This publishes the Oct 29 blog post plus the Oct 26 changes (blog page wording for both authors, homepage description with Xing Yi/Qigong).
- After waiting, the live check again could not be done (page fetch and IndexNow blocked from this run's network), so the deploy is unconfirmed and IndexNow was not pinged. update-log.csv rows left as "Waiting for weekly publish" until the live site is confirmed; owner asked to check. Main not pushed again.
- No extra SEO changes this run (publish day; kept the release clean). PR #7 still open.

## 2026-10-30 (owner asked for a status update)
- Live check (homepage fetched from outside): the live site is still the Oct 3-4 version. Old title "Internal Kung-Fu & Tai Chi Classes in Santee, CA", old meta description, no homepage FAQ, no "From the Blog" box. So neither the Oct 25 push (f032a33) nor the Oct 29 push (4c4fe93) has gone live, although both are on main.
- GitHub shows no deploy status for these commits (Netlify doesn't report back to this repo), so the cause can't be seen from here. Most likely Netlify deploys are still paused or a deploy failed. Owner asked to check the Netlify Deploys tab. Per the rules, main is not pushed again; update-log rows stay "Waiting for weekly publish".
- Owner approved PR #7 ("Yes to chi gong"): merged into staging. Chi-Kung (Qigong) is now in the Systems menu on every page, in each system page's systems list, as an 11th homepage card, and linked from the homepage FAQ, in all 11 languages. The merge only conflicted in the translation files; resolved by keeping all keys from both sides (no key changed on both).
- The Oct 29 blog post was released after PR #7 was written, so its menu lacked Chi-Kung; added. tools/blog.py release now adds Chi-Kung to the menu of older drafts, and check flags any page whose Systems menu is missing it.
- Goes live with the next publish, once Netlify deploys are working again.

## 2026-10-30 (evening: why nothing went live)
- Owner's Netlify screenshot: the Oct 25 (f032a33) and Oct 29 (4c4fe93) deploys both show "Canceled". Credits were fine; the Oct 4 deploys had been "Skipped due to account credit usage exceeded". "Canceled" is what Netlify shows when the netlify.toml ignore command says there's nothing new to build, so that rule stopped both publishes.
- Removed the ignore rule from netlify.toml (on staging) and updated CLAUDE.md: no ignore rule, and after each publish confirm the live site or ask the owner to check the Deploys tab.
- Owner said "do it now": merged staging into main and pushed main once (baed48e, Fri Oct 30, ~19:45 PT). Confirmed live in a browser: new homepage title, FAQ (7 questions), Chi-Kung card and menu item, sitemap with 23 URLs including both blog posts. Everything saved since Oct 4 is now live.
- IndexNow pinged (empty replies = accepted): /, /blog, both blog posts, /system-chi-kung.
- update-log.csv: all "Waiting for weekly publish" rows set to Live, Date live 2026-10-30. Next publish: Thursday Nov 5.

- Search Console (via the owner's signed-in browser): resubmitted sitemap.xml (read Oct 30, 23 pages found, Success). Google shows 12 pages indexed, 12 not. Requested indexing for /, the new blog post, /lineage and /system-little-nine-heaven. Already indexed: Hsing-I Part 1 and /system-chi-kung. Still to request on later days (about 10 a day allowed): Taoist Meditation, Taoist Lovemaking, Splashing Hands, Tzu Men Chuan, Master Chiao and the other pages in the "Discovered - currently not indexed" list.
- Owner asked for a Netlify credits count after every credit-using task: added the rule to CLAUDE.md and a running log in tools/netlify-credits.md (about 285 left this cycle after tonight's one deploy).

## 2026-10-31
- Hsing-I Parts 3 and 4: owner asked for the full versions, credited to Sifu McNeil alone. Rebuilt both drafts from the November and December 2015 newsletters in original wording (typos fixed; dated plugs for the upcoming Hsing-I book removed). Proposal PR #8 against drafts/blog; full text in the review doc. Not on the calendar until the owner approves. Part 2 approval recorded (Nov 5).
- Owner approved Hsing-I Parts 3 and 4 (full versions). PR #8 merged into drafts/blog; calendar: Part 3 on 2026-11-12, Part 4 on 2026-11-19 (approval recorded in each entry). Part 3's inline "continues in Part 4" link made plain text, because Part 4 isn't live until a week later (it is still linked from the "From the Blog" box once released). Dry-run releases of Parts 2, 3 and 4 all passed QA.
- Consolidated the five newsletter triage files into one 49-post weekly plan (Nov 26, 2026 to Oct 28, 2027) with duplicates merged and the lineage questions listed; sent to the owner in a review doc. Drafted batch 2 (Tao Cycle of Life, Kung Fu Etiquette, What Makes a Master) on proposal/blog-batch-2, PR #9 against drafts/blog; test releases on their planned dates passed QA. Nothing new is on the calendar until the owner approves each post.
- SEO: added Person JSON-LD to the six teacher pages (name, dates and places already shown on each page; no new claims).

## 2026-11-01
- Instructor page (owner request): replaced the Taekwondo/Bajiquan background with "He began learning Hsing-I, Tai-Chi and Splashing Hands when he was 16." (fact box and paragraph); old translations removed and new ones added in all 10 languages.
- SEO (owner request): "Questions About <system>" sections on all 11 system pages, 4 Q&As each, with FAQPage JSON-LD. Plain h3/p markup using existing styles (no CSS change). Content drawn only from each page's existing text and the confirmed school facts (private, by appointment, one-on-one or small groups, Santee, free first class). English only so far; translations still to add before the Nov 5 publish.
- Instructor page (owner request): added that Ajay teaches privately around the world at students' locations, with translations; recorded as a confirmed school fact in CLAUDE.md.
- Owner OK: homepage FAQ answer (and its FAQ markup, translations) and the system-page Q&A class answers now mention worldwide private teaching at students' locations.
- Owner correction: Little Nine Heaven is not the parent of the other systems; they are separate systems taught in addition to it. Reworded the L9H page intro, subtitle ("A Taoist Martial System"), label ("The Systems · Taoist") and the Q&A answer + FAQ markup; translations updated.
- Owner: Jackson, Babcock, Doty and Chou gave permission for their newsletter writings. Rule added to CLAUDE.md; 8 guest posts slotted into the plan (now 57 weeks, to Dec 23, 2027) in the review doc.
- Owner OK: the four optional newsletter pieces are in the plan too (now 61 weeks, to Jan 20, 2028).
- Owner answered the lineage questions (recorded in CLAUDE.md). Proposal PR #10: 1984 start with Chiao/Pan, Chin died 2000, on the lineage and teacher pages with translations.
- Owner approved blog batch 2 and the lineage corrections: PR #9 merged into drafts/blog (calendar: Nov 26, Dec 3, Dec 10, approvals recorded) and PR #10 merged into staging (live Nov 5).
- Owner: removed "so no street address is published" from the homepage FAQ; worldwide-lessons wording made more inviting ("Not near San Diego? ... travels worldwide to teach private lessons wherever you are") on homepage, instructor page and system Q&As; translations updated.
- Translated all system-page Q&As into the 10 languages (89 strings each); made system-name spellings in earlier instructor translations consistent (zh 泼手, ja 潑手, ru Плещущие руки; th/ar/hi keep Latin names).
- 2026-11-01: owner asked to publish now (Sunday) instead of Thursday Nov 5; Hsing-I Part 2 released early with it. Thursday Nov 5 publish skipped.
- Lineage photo caption "Thirty-four generations and counting" changed to "Thirty-three generations and counting" to match McNeil = 33rd (the old wording implied a 34th generation after McNeil, close to the owner's private title). Waiting for next publish.
- Published 2026-11-01 (main@f6247ce) at owner request instead of Nov 5; confirmed live (Hsing-I Part 2, lineage 32nd/33rd, instructor page, system Q&As). IndexNow pinged (empty replies = accepted): Part 2, /blog, /instructor, /lineage, /system-hsing-i, /system-little-nine-heaven. Credits ~270 left this cycle.
- Owner photo (uniform, straight sword) saved as images/sifu-ajay.jpg (157 KB); photos tool switched instructor + homepage tags to src; alt text written and translated. Owner asked for it directly, previewed on desktop and mobile.
- Search Console (owner's browser): 10 indexing requests on 2026-11-01: Hsing-I Part 2, Taoist Meditation, Taoist Lovemaking, Splashing Hands, Tzu Men Chuan, teacher-chiao, teacher-mcneil, teacher-pan (were "Discovered - not indexed"), plus re-crawls of /instructor and /blog. Already indexed: system-hsing-i, ba-kua, chen-tai-chi, iron-hand, shih-shui.

## 2026-11-02 (Monday SEO run, on staging; next publish Thu Nov 12)
- Translated Hsing-I Part 2 (live since Nov 1 in English only) into all 10 languages: title, headings, all 13 body paragraphs, the closing line, blog card label/summary and newsletter credit, following Part 1's terminology. i18n_missing now shows only names that read the same (social links, system names) and the unused shop placeholders.
- Hsing-I Part 2 meta/og/JSON-LD description reworded to include "Xing Yi Quan" (156 chars; no new claims).
- Audit: QA passes (26 pages); no open proposal PRs; no posts due. Titles/descriptions within limits. Live-site fetch blocked from this run's network (curl 000), so nothing checked live; no publish today anyway.
- Index check: web search for site:l9hkungfu.com returns nothing (this search engine doesn't reflect Google's index); Search Console on Oct 30 showed Hsing-I Part 1 indexed. "Taught in Person" (Oct 29) isn't 7 days old yet; check Thursday.
- 2026-11-02 indexing: teacher-hsu already indexed; teacher-lefiti re-crawl requested; teacher-chin hit "Quota Exceeded" (24h since the Nov 1 batch not yet passed). 10 left in the queue.

## 2026-11-02
- SEO (owner OK): titles on homepage, instructor, blog and the 11 system pages changed to "... in San Diego | Santee, CA"; meta/og descriptions say "in San Diego (Santee, CA)"; homepage areaServed adds San Diego, El Cajon, La Mesa, Lakeside. Body text unchanged. Title translations added for all 10 languages.
- Semrush review (owner's account): keyword volumes saved in tools/keyword-research.md. Fixed site-audit error "23 structured data items are invalid" (Course -> Service with serviceType/areaServed on homepage offer catalog and system pages); added llms.txt.
- Owner OK: titles "Tai Chi Classes in San Diego: Chen Style | Santee, CA", "Qigong (Chi-Kung) Classes in San Diego | Santee, CA"; Hsing-I series titles start "Xing Yi (Hsing-I)" (Parts 1-2 on staging, 3-4 on drafts/blog); translations added.

## 2026-11-03 (daily Semrush run, on staging; next publish Thu Nov 12)
- Semrush: US top 100 still 0 keywords (BE 2, ES 1, NL 1); 344 backlinks. New keyword data: bagua zhang 590/mo KD 13%, iron palm training 210/mo KD 25%.
- SEO: Ba Kua page title "Ba Kua (Bagua Zhang) Classes in San Diego | Santee, CA" (54 chars); meta/og/JSON-LD description adds "Bagua Zhang". Title translations updated (es/fr/pt/de use the new spelling; others unchanged). QA passes.

## 2026-11-04 (afternoon Semrush run)
- Semrush: US top 100 still 0 keywords. New keyword data saved: tai chi classes san diego 110/mo KD 25%, taoist meditation 480/mo KD 28%; both already targeted by existing titles. No site changes.

## 2026-11-05 (daily Semrush run, on staging; no publish today, next publish Thu Nov 12)
- Semrush: US top 100 still 0 keywords; 348 backlinks (+1.75%); site health 95%. New keyword data: chen style tai chi 720/mo KD 8%, bone marrow washing 20/mo.
- SEO headings: "Chen Tai-Chi in Santee", "Hsing-I Chuan in Santee", "Chi-Kung (Qigong) in Santee" h2s changed to "Chen Style Tai Chi in San Diego (Santee)", "Hsing-I (Xing Yi Quan) in San Diego (Santee)", "Qigong (Chi-Kung) in San Diego (Santee)" to match searched wording. Translations replaced in all 10 languages. QA passes.

## 2026-11-09 (Monday SEO run, on staging; next publish Thu Nov 12)
- Internal links: Chen Tai-Chi and Ba Kua pages now link to the blog post "Why the Internal Arts Must Be Taught in Person" (one line each before the Q&A; it was linked only from the blog and the "From the Blog" boxes). Translated (10 languages).
- Hsing-I Q&A "What is Hsing-I?" answer (and FAQPage JSON-LD) now lists the spellings Xing Yi Quan, Xingyiquan, Hsing Yi; old translations replaced in all 10 languages.
- "Taught in Person" post: meta/og description adds Xing Yi, Bagua and San Diego (146 chars). Meta descriptions aren't translated.
- Audit: QA passes (26 pages); no open proposal PRs; no posts due (Hsing-I Part 3 due Thu Nov 12). Titles/descriptions within limits; no missing alt text outside the noindex shop placeholders. Live-site fetch blocked from this run's network, so nothing checked live. Index check by web search inconclusive again (search engine doesn't reflect Google's index; Search Console is the reliable check).

## 2026-11-12 (Thursday weekly publish)
- Released Hsing-I Part 3 "The Body, Seven Stars and Touch-Go-Kiss" (owner-approved 2026-10-31, credited to Sifu McNeil) with tools/blog.py; blog list, "From the Blog" boxes and sitemap rebuilt (27 pages). Translated the full post into all 10 languages.
- French: "touch-go-kiss" now "toucher-aller-embrasser" (the earlier "baiser" usually reads as vulgar in modern French), in Parts 1 and 3.
- Merged staging into main and pushed main once (weekly publish). Live site can't be reached from this run's network (proxy refuses l9hkungfu.com, WebFetch needs approval nobody was there to give), so the owner was asked to confirm in Netlify's Deploys tab.
- After the push: still couldn't reach the live site or IndexNow from this run (no approval available for those URLs). update-log rows marked "Published to main, live check pending"; indexing queue filled with the 10 pages for Search Console; IndexNow pings for Part 3, /blog and the changed pages still to do. Credits ~255 left if the deploy ran.

## 2026-11-13
- Confirmed the Nov 12 publish (main@dbcff87) is live: Hsing-I Part 3 is on /blog, homepage and Chen Tai Chi pages show the new San Diego titles and headings. update-log rows set Live (2026-11-12). Credits ~255 left this cycle. IndexNow still blocked from this session's network; Search Console queue (10 pages) waits for the owner's computer to be online.

## 2026-11-14 (daily Semrush run, on staging; next publish Thu Nov 19)
- Semrush: US top 100 still 0 keywords (BE 2, ES 1); 348 backlinks; Position Tracking (Santee) shows none of the 10 tracked keywords in the top 100 yet. Site Audit re-run started (last crawl Nov 3, before the structured-data fix went live). New keyword data: internal martial arts 170/mo KD 17%, kung fu classes near me 2.4K/mo KD 35%.
- SEO headings (same pattern as the Nov 5 Chen/Hsing-I/Qigong changes): Ba Kua "Ba Kua (Bagua Zhang) in San Diego (Santee)", Little Nine Heaven "Little Nine Heaven Kung Fu in San Diego (Santee)", instructor "Kung Fu and Tai Chi Lessons in San Diego (Santee)". Translated into all 10 languages. QA passes.

## 2026-11-16 (Monday SEO run, on staging; next publish Thu Nov 19)
- SEO headings: the last six "<system> in Santee" h2s now follow the San Diego pattern: "Iron Hand Training", "Shih Shui (Bone Marrow Washing)", "Splashing Hands Kung Fu", "Taoist Lovemaking", "Taoist Meditation" (480/mo) and "Tzu Men Chuan (Zimenquan)", each "in San Diego (Santee)". Old translations replaced in all 10 languages. QA passes.
- Update log: rows 60-61 were numbered twice (Nov 2); renumbered the log sequentially (later rows shift by 2, new last row 75).
- Audit: QA passes (27 pages); no open proposal PRs; no posts due (Hsing-I Part 4 due Thu Nov 19). Index check by web search inconclusive again (Taught in Person, Part 2); Search Console is the reliable check. Live site and IndexNow still not reachable from this run's network (Part 3 IndexNow pings still pending).

## 2026-11-19 (daily Semrush run, on staging; goes live with today's Thursday publish)
- Semrush: US top 100 still 0 keywords (BE 2, ES 1, IT 1); Position Tracking (Santee) visibility 0 for all 10 tracked keywords. Site Audit still shows the Nov 3 crawl (the Nov 14 re-run didn't complete); not re-run today (weekly limit). New keyword data: qigong classes 2.9K/mo KD 29% (qigong classes near me 1.6K KD 13), tai chi el cajon 10.
- SEO Q&A wording: "How can I learn Chen Tai-Chi / Chi-Kung / Hsing-I in San Diego County?" now "Where can I take tai chi classes in San Diego?", "Where can I take qigong classes in San Diego?", "Where can I learn Xing Yi Quan (Hsing-I) in San Diego?" on the page and in FAQPage JSON-LD. Answers unchanged. Old translations replaced in all 10 languages. QA passes.

## 2026-11-19
- Built static language pages for all 10 languages (267 pages) with hreflang tags and sitemap entries, so the site can rank in non-English searches (owner request). Translated all 29 meta descriptions. Fixed zh/ja teacher names (Hsu = 许鸿基; Pan/Chin romanized until confirmed). i18n.js now sends visitors to language pages.
- Google Business Profile (older profile): new description (classes outdoors, removed wrong '34th generation'), website https://l9hkungfu.com/, added 'Tai chi school' category, hours changed from 24 hours to no main hours. Owner chose to keep the address shown. Duplicate profile not removed yet (needs Google support).
- Requested Google indexing for 10 pages; first Position Tracking data logged.

## 2026-11-19 (Thursday weekly publish)
- Released Hsing-I Part 4 "The Five Elements and the Horse Form" (owner-approved 2026-10-31, credited to Sifu McNeil, December 2015 newsletter) with tools/blog.py; blog list, "From the Blog" boxes and sitemap rebuilt (28 pages). Translated the full post into all 10 languages (Part 1-3 terminology; zh/ja element terms 劈/钻/崩/炮/横).
- Part 3's closing "The series continues in Part 4" is a link again now that Part 4 is live; translations updated with the link in all 10 languages.
- Rebuilt the language pages (277 pages + lang QA passed; es/fr/de shop pages skipped as under-translated). QA passes.
- Live site still not reachable from this run's network (proxy 403; WebFetch needs approval), so the pre-publish check relies on the Nov 13 confirmation of the Nov 12 publish.
- Merged staging into main and pushed main once (main@9c3367e, fast-forward). Live site and IndexNow still unreachable from this run, so the live check and IndexNow pings (Part 4, /blog, Part 3) are pending; owner asked to confirm in Netlify's Deploys tab. update-log rows 72-81 marked Live 2026-11-19 with 'live check pending'. Credits ~240 left if the deploy ran (resets Nov 25). Search Console queue: Part 4, /blog, L9H page and two language pages.

## 2026-11-20 (Pacific 11-19)
- Owner: contact by form or email only, no phone. Added 'Prefer email? Write to info@l9hkungfu.com' under the homepage form (10 languages) and email in MartialArtsSchool JSON-LD. Language pages rebuilt.
- 2026-11-19 evening PT: extra publish at the owner's request ("publish now").

## 2026-11-19 (evening Semrush run, fired Nov 20 UTC)
- Semrush: 362 backlinks (+5.85%), 4 keywords, visibility 0%; Site Audit still shows the Nov 3 crawl (re-run next on Monday Nov 23). New keyword data: tai chi lessons 390/mo KD 47%, martial arts el cajon 30/mo. No site changes (today's SEO changes just went live).

## 2026-11-20
- Added Italian and Greek (owner request: rank in Italy and Greece). Every non-blog page is translated (lang/it.json, lang/el.json); i18n.js picker now has 12 languages; static pages built at /it/ and /el/ (22 each, listed in sitemap.xml with hreflang on every version). Blog posts and the shop stay English-only in it/el for now (not built until translated).
- Agent rules: owner travels to students anywhere; marketing focuses mostly on Shih Shui (marrow washing) and Taoist lovemaking; in-person teaching only, no video.
- Proposal (PR to staging): travel pages for the owner's main focus, Shih Shui (marrow washing, Xi Sui Gong) and Taoist lovemaking, taught in person anywhere. worldwide.html plus country pages for Thailand (Thai), China (Chinese), Greece (Greek), Italy (Italian), Spain and Mexico (Spanish), each in English and its own language; generated by tools/build_country_pages.py. Names the lineage with Chinese names (McNeil 麥克傑模, Chiao 喬長虹, Hsu 許鴻基), approved by the owner 2026-11-20. Shih Shui and Taoist Lovemaking pages now link to worldwide.html.
- Owner merged PR #11 (travel pages) into staging.
- build_lang_pages.py now translates JSON-LD text (FAQ questions/answers, names, descriptions) and points page URLs in it to the language URL, so structured data matches each language page. Rebuilt all language pages.
- Extra publish at owner request ("Update it now"): main@1f5f8be with the Italian/Greek site, travel pages and translated structured data. Confirmed live (system-shih-shui shows the worldwide link). Credits ~210 until the Nov 25 reset.

## 2026-11-23 (Monday SEO run, on staging; next publish Thu Nov 26)
- Translation gap fixed: the worldwide travel page (Marrow Washing & Taoist Lovemaking Worldwide) was live in Arabic, German, French, Hindi, Japanese, Portuguese and Russian with almost all its text still in English (only zh/th/el/it/es had been translated). Translated all 45 text units plus its meta description into those 7 languages; also the "Outside San Diego? ... anywhere in the world" line on the Shih Shui and Taoist Lovemaking pages.
- SEO (owner's two focus arts): Shih Shui Q&A answer, FAQ JSON-LD and meta/og description now give the searched names "Xi Sui Gong (洗髓功)", "bone marrow washing" and "marrow washing qigong"; Taoist Lovemaking Q&A, JSON-LD and meta/og description now include "fangzhong shu", "Taoist sexual practices" and "Taoist sexual cultivation" (the common search wording). No new claims. Old translations replaced in all 12 languages.
- Housekeeping: stopped tracking a Python cache file (tools/__pycache__); added .gitignore.
- Rebuilt language pages (339 pages; lang QA passed). QA passes (35 pages).
- Audit: no open proposal PRs; no posts due (Tao: Cycle of Life due Thu Nov 26). Live site still not reachable from this run's network. Index check by web search inconclusive again (this search engine doesn't reflect Google's index; Search Console is the reliable check).

## 2026-11-24 (extra publish, owner chose "Publish now")
- Merged staging into main and pushed main once (main@665cb42, fast-forward) with the Nov 23 work. Confirmed live: /system-shih-shui shows the Xi Sui Gong answer, /de/worldwide is in German. IndexNow accepted (200) for system-shih-shui, system-taoist-lovemaking, worldwide. Search Console queue: 3 URLs added. Credits ~195 until the Nov 25 reset. Thu Nov 26 publish still happens (Tao post).
## 2026-11-24
- IndexNow pinged for the travel pages, the new Italian/Greek pages, the focus pages and the sitemap (all returned 200 live). Google "Request indexing" done for 9 URLs (all 7 travel pages, zh and th Shih Shui) until the daily quota ran out; the rest stay queued.

## 2026-11-24 (daily Semrush run, fired Nov 25 UTC; on staging, live Thu Nov 26)
- Semrush: first Google US ranking: 'hsing i' #48 / 'hsing-i' #46 (Hsing-I page); visibility 0.15% (was 0); 375 backlinks. Site Audit rerun refused (free plan monthly crawl limit).
- SEO: Hsing-I h1 now 'Hsing-I Chuan (Xing Yi Quan)'; Taoist Lovemaking title/og:title now 'Taoist Lovemaking & Sexual Practices | San Diego, CA' (taoist sexual practices: 320/mo US, KD 32). Translated into 12 languages; language pages rebuilt (339; lang QA passed). QA passes.

## 2026-11-25
- Google indexing quota still used up (resets ~5:30 pm PT; reminder set for 6 pm). Resubmitted sitemap.xml in Search Console instead: read successfully, 353 pages discovered (was 286 on Nov 19), so Google now knows about the travel, Italian and Greek pages.
- Search Console, last 3 months: 10 clicks, 179 impressions, CTR 5.6%, avg position 9.9; top query "shih shui" 14 impressions at position 10.9.
- Owner clarified marketing focus (2026-11-25): international students matter more; international = Shih Shui and Taoist lovemaking, domestic (San Diego) = the martial systems. Rules in CLAUDE.md and the daily keyword task updated.
- Infrastructure for more countries (owner request 2026-11-25): countries now live in tools/countries.json and their page sentences in tools/country_templates.json, with templates for all 12 site languages (fr, de, pt, ru, ja, ar, hi added). Adding a country is one data entry plus two commands; English-only countries (UK, Australia...) are supported. The generator validates the data, writes the translations and adds sitemap entries. The worldwide page now lists the country pages as a translated list (stable translation keys as countries are added). Regenerating reproduced all existing country translations unchanged; dry run with Germany and the UK built correctly. Fixed the Italian "Questions" heading ("frequenti" -> "Domande").

## 2026-11-26 (Thursday weekly publish)
- Released "The Tao: Cycle of Life and the Five Elements" (owner-approved 2026-11-01, credited to Sifu McNeil, February 2012 newsletter) with tools/blog.py; blog list, "From the Blog" boxes and sitemap rebuilt (36 pages, 6 posts). Translated the full post, its titles and meta description into the 10 blog languages (zh, es, fr, de, pt, ru, ja, th, ar, hi; Hsu Hong-Chi = 许鸿基/許鴻基). it/el stay English and noindex like the other posts.
- Rebuilt the language pages (349 pages; lang QA passed). QA passes.
- Live site still not reachable from this run (proxy 403; WebFetch needs approval); pre-publish check relied on the Nov 24 confirmation. Merged staging into main and pushed main once (main@12f5473, fast-forward). Live check and IndexNow pings (Tao post, /blog) pending; owner asked to confirm in Netlify's Deploys tab. update-log rows 89-92 marked Live 2026-11-26 with 'live check pending'. Credits ~285 of the new cycle if the deploy ran. Search Console queue: Tao post and /blog added.

## 2026-11-27
- Google indexing: requested 10 (en Shih Shui + Taoist Lovemaking re-crawl, zh lovemaking, it/el Shih Shui + lovemaking, el home, new Tao post, /blog); th lovemaking, es Shih Shui, es lovemaking and the Italian home are already indexed.
- Search Console countries (3 months): US 129 impressions/8 clicks; then Spain 8/1, Vietnam 5, UK 5, France 4/1, Italy 4, Netherlands 4, Canada 3, Denmark, Malaysia, Australia, Taiwan, Mexico, Belgium, Philippines 2 each; Colombia, Argentina, Finland, Switzerland 1.

## 2026-11-27 (daily Semrush run for Thu Nov 26, fired Nov 27 UTC; on staging, live Thu Dec 3)
- Semrush: 382 backlinks (+11.7%), 5 keywords, visibility 0.14%; Position Tracking (Santee) 'hsing i' #51 (was #48), the other 9 tracked keywords still outside the top 100. New keyword data: xi sui gong 20/mo US (50 global, Italy 20), taoist sexual cultivation 0, xing yi 390/mo KD 13%.
- SEO h1s: Shih Shui -> 'Shih Shui (Xi Sui Gong): Bone Marrow Washing'; Taoist Lovemaking -> 'Taoist Lovemaking (Fang Chung Shu)'; Chen Tai-Chi -> 'Chen Tai-Chi (Chen Style Tai Chi)'. No new claims. Translated into all 12 languages; language pages rebuilt (349; lang QA passed). QA passes.
- Owner request 2026-11-27: publish 3x weekly (Mon, Thu, Sat) instead of once a week; rules and scheduled tasks updated.

## 2026-11-27 (daily Semrush run, Fri; on staging, live with the Sat Nov 28 publish)
- Semrush: unchanged card (5 keywords, 382 backlinks, visibility 0.14%); Position Tracking 'hsing i' #50 (was #51). 'shih shui' ranks #14 in Spain (12.1K/mo) and #10 in Italy; 57K searches/mo worldwide. Keyword data: taoist sex 320/mo US (1.8K global, KD 25), taoist lovemaking 90 (KD 15).
- SEO (international): Shih Shui title -> 'Shih Shui Bone Marrow Washing | Private Lessons Worldwide' and description now says it is taught in person in San Diego or anywhere in the world (fact from the page/CLAUDE.md). Taoist Lovemaking description and 'What is it?' answer add 'Taoist sex' and the worldwide teaching.
- SEO (domestic): Ba Kua h1 -> 'Ba Kua Chang (Pa Kua Chang, Bagua Zhang)' (tracked keyword 'pakua chan', 720/mo).
- Translated into all 12 languages; language pages rebuilt (349; lang QA passed). QA passes.

## 2026-11-28 (Saturday run; publish day)
- SEO (domestic): Chi-Kung h1 'Chi & Chi-Kung' -> 'Chi-Kung (Qigong)' and photo alt text 'Qigong (Chi-Kung) practice' (priority keyword 'qigong san diego'; h1 text was already translated).
- SEO (international): Taoist Lovemaking meta/og/JSON-LD description trimmed from 167 to 158 characters (was over the 160 limit), same keywords and facts. Both translated into all 12 languages.
- Audit: QA passes; all other titles/descriptions within limits. Open proposals: PR #12 (seven more country pages), PR #13 (photos). Next blog post: Kung Fu Etiquette, Thu Dec 3.
- Publish: rebuilt language pages (349; lang QA passed), merged staging into main and pushed main once (main@7147eac, fast-forward). Live site not reachable from this run (proxy 403; WebFetch permission not answered), so the live check and IndexNow pings (system-shih-shui, system-taoist-lovemaking, system-ba-kua, system-chen-tai-chi, system-chi-kung) are pending; owner asked to confirm in Netlify's Deploys tab. update-log rows 93-100 marked Live 2026-11-28 (live check pending). Credits ~270 left until Dec 24.

## 2026-11-28 (daily Semrush run, Sat; on staging, live with the Mon Nov 30 publish)
- Semrush: Position Tracking 'hsing i' #50 (unchanged), other 9 tracked keywords outside the top 100; 'shih shui' #4 in Belgium (2.4K/mo). Keyword data: fang zhong shu 10/mo, sexualité taoïste 0 (France), tai chi classes near me 18.1K/mo KD 16.
- SEO (international): Shih Shui h2 'Shih Shui (Bone Marrow Washing) in San Diego (Santee)' -> '... in San Diego and Worldwide' (fact already on the page and in CLAUDE.md). Translated into all 12 languages; language pages rebuilt (349; lang QA passed). QA passes.

## 2026-11-28 (owner request: go after sacred sexuality, mantra and tantra searches)
- Keyword analysis (Semrush US): sacred sexuality 590/mo KD 6; taoist sexuality group 1,010; taoist mantras ~20 each; sexual qigong 10; tantric sex 22.2K (KD 59), 'tantra and tantric sex' 22.2K (KD 18). Saved in tools/keyword-research.md.
- Taoist Lovemaking page: new Q&A (visible + FAQPage JSON-LD) 'Is Taoist lovemaking a form of sacred sexuality?' and 'Does Taoist lovemaking use mantras?' (owner confirmed he doesn't teach mantras). Translated into 12 languages; language pages rebuilt. QA passes.
- Proposal PR #14 (to drafts/blog): new post 'Taoist Lovemaking vs Tantra: Older and Deeper' (Mawangdui 168 BC vs tantric texts from mid-1st millennium AD; mantra vs breath/energy). Waiting for the owner's approval and a date.

## 2026-11-30 (Monday run; publish day)
- Internal links (international focus): the worldwide travel page was linked only from the Shih Shui, Taoist Lovemaking and country pages. The homepage FAQ answer 'Where are classes held?' and the instructor page now link 'travels worldwide' to worldwide.html (visible text unchanged). Translations moved to lang "html" entries with the link, all 12 languages; the plain-text versions stay for the homepage FAQ JSON-LD.
- Worldwide page title/og:title: 'Marrow Washing & Taoist Lovemaking Worldwide' -> '... Lessons Worldwide' (edited HUB title in tools/build_country_pages.py and regenerated). Translated into all 12 languages.
- Audit: QA passes; titles/descriptions within limits. Open proposals: PR #12 (country pages), #13 (photos), #14 (Tantra post). Index check by web search inconclusive again (search engine here doesn't reflect Google; Search Console is the reliable check). Live site not reachable from this run (proxy 403; WebFetch permission not answered).
- Publish: rebuilt language pages (349; lang QA passed), merged staging into main and pushed main once (main@5f9cf11, fast-forward). Live check and IndexNow pings (worldwide, home, instructor, system-shih-shui, system-taoist-lovemaking) pending: live site and IndexNow not reachable from this run; owner asked to confirm in Netlify's Deploys tab. update-log rows 101, 102, 104, 105 marked Live 2026-11-30. Credits ~255 until Dec 24. Search Console queue: worldwide, home, instructor added.

## 2026-12-01 (daily Semrush run, fired Dec 2 UTC; on staging, live with the Thu Dec 3 publish)
- Semrush: 401 backlinks (was 382), est. traffic 345, 7 keywords. Italy 'shih shui' #4 (was #10) with the Italian language page; Spain #20 (was #14) with the Spanish page; Position Tracking 'hsing i' #53 (was #50). Keyword data: xi sui jing 480/mo global, hsing i chuan 210/mo US (KD 24).
- SEO structured data: Service JSON-LD on Shih Shui, Taoist Lovemaking and Hsing-I now has alternateName with the other names already used on each page (Xi Sui Gong/洗髓功/marrow washing qigong; fang chung shu/fangzhong shu/Taoist sex/Taoist sexual practices; Hsing-I Chuan/Xing Yi Quan/Xingyiquan/Hsing Yi). No new claims.
- SEO title: Hsing-I 'Hsing-I (Xing Yi Quan) Classes in San Diego | Santee, CA' -> 'Hsing-I Chuan (Xing Yi Quan) Classes in San Diego | Santee'. Translated into all 12 languages; language pages rebuilt (349; lang QA passed). QA passes.
- Owner confirmed (2026-12-01) Shih Shui may also be called Xi Sui Jing. Shih Shui 'What is it?' answer (visible + FAQ JSON-LD) now reads 'Shih Shui (Xi Sui Gong / Xi Sui Jing, 洗髓功 / 洗髓經)'; Service alternateName adds Xi Sui Jing and 洗髓經. Translated into all 12 languages; language pages rebuilt; QA passes. Fact recorded in CLAUDE.md.
- Proposal: 6 more country pages (UK, Canada, Australia, Netherlands in English; France in French; Germany in German), picked from Search Console countries (UK, France, Netherlands, Canada, Australia show impressions) and market demand (Germany).
- Country-pages proposal (PR #12): merged in the latest staging (fixes the conflict that hid the merge button) and added Brazil (Portuguese): Semrush shows ~22K monthly searches for "shih shui" in Brazil.
## 2026-11-28
- Proposal (photos batch 1): owner-supplied photos on Iron Hand (McNeil with Ralph Shun, letterboxed to 3:4), Tzu Men Chuan (Grandmaster Hsiung Chien-Hsun 1895-1977, owner confirmed), Little Nine Heaven (Huang Ti painting, owner owns it, from a Huang Ti temple in Taiwan; "Haung Di" label cropped off), Taoist Lovemaking (McNeil, confirmed by owner, at the 2024 China International Seminar on Female Sexual Dysfunction; cropped to the seated row). Alt text and captions in 12 languages; all images under 100KB.
- Photos batches 2-3 (same PR #13), owner identifications: Chiao portrait (18), Chiao Ba Kua (6/28) on Ba Kua, Chiao standing meditation (10) on Taoist Meditation, Chiao+McNeil 1987 (19) on lineage, Chiao presenting sword to McNeil (25) and McNeil Ba Kua (30) on McNeil page, McNeil cat form (11) as McNeil portrait, Chiao+McNeil meditating (27) on Chiao page, Pan (20) + Pan with McNeil (23), Chin (21), Chiao's Shih Shui book (22) on Shih Shui and travel pages, class at the L9H temple in China (17, video still) and Jim Doty with Ajay (15) on Little Nine Heaven, Philadelphia class (13) and Bangkok (9) in the homepage gallery. Not used: 16 (owner: wrong temple), 26 (explicit; filtered preview sent for decision), 24/14/7/12 pending placement.

## 2026-12-01
- Owner merged PR #12 (7 more country pages: UK, Canada, Australia, Netherlands, France, Germany, Brazil) and PR #13 (photos across the site) into staging; both go live with the Thu 2026-12-03 publish. New country URLs queued for Google indexing.
- Extra publish at owner request: main@19b0653 (7 new country pages, photos). Confirmed live (country pages and teacher photos return 200 / show). IndexNow pinged for 19 URLs incl. sitemap. Credits ~240 left until Dec 24 (estimate).

## 2026-12-01 (owner request: free first class is for the martial arts only)
- New rule (CLAUDE.md, School facts): the free first class applies only to the martial arts. Never for Shih Shui or Taoist lovemaking; owner also chose to remove it from Chi-Kung (qigong) and Taoist Meditation.
- Removed the free-first-class sentence from the Q&A answers (visible + FAQ JSON-LD) and bottom boxes of system-shih-shui, system-taoist-lovemaking, system-chi-kung and system-taoist-meditation; Chi-Kung and Taoist Meditation meta/og/JSON-LD descriptions now end 'Private lessons by appointment.' (no new claims).
- Homepage: 'Is the first class free?' answer now 'Yes, for the martial arts (...). Qigong, meditation, Shih Shui and Taoist lovemaking are not included.' (visible + JSON-LD); meta description and contact box say 'first martial arts class'. Instructor page, blog footers (all posts + blog.html, and the drafts on drafts/blog) and llms.txt likewise. Country/worldwide pages never mentioned it.
- All changed text translated into the 12 languages; language pages rebuilt. Owner chose to wait for the Thu Dec 3 publish (no extra deploy).
- Bing Webmaster Tools set up by the owner (import from Google Search Console); sitemap imported with 374 URLs discovered. Data appears within ~48 hours.
- Proposal: Korean (ko) and Czech (cs) added at owner request. Translated the three international focus pages (worldwide, Shih Shui, Taoist Lovemaking) plus nav/footer and country templates; new country pages South Korea (Korean) and Czech Republic (Czech). Other ko/cs pages are built as noindex until translated. Also: country-page eyebrow/"at your location" now use the plain country name (fixes "the United Kingdom, at your location").
- Owner merged PR #15 (Korean + Czech); goes live Thu Dec 3. Korean/Czech pages queued for Google indexing. Fixed a garbled sentence in CLAUDE.md language rules.

## 2026-12-02 (daily Semrush run)
- SEO (international): Spanish and Portuguese titles of system-taoist-lovemaking now use the searched term: es 'Amor y sexo taoísta: prácticas sexuales | San Diego, CA', pt 'Arte taoista do amor e sexo taoista | San Diego, CA' ('sexo taoista' 1.1K global: Argentina 260, Mexico 110). Both terms were already in the translated description/body.
- Structured data: Ba Kua Service JSON-LD gains alternateName (Ba Kua Chang, Pa Kua Chang, Bagua Zhang, Baguazhang), names already on the page.
- Language pages rebuilt (360; lang QA passed); QA passes.

## 2026-12-03 (Thursday run; publish day)
- Released blog post 'Kung Fu Etiquette: Loyalty, Respect and the Bow' (calendar date 2026-12-03; owner approved 2026-11-01). Post text, blog cards (incl. the Tao Cycle card description that had no translation) and blog chrome missing in el/it translated into all 12 languages.
- SEO: instructor.html title/og:title 61 -> 58 chars ('... | Santee'); translations re-keyed.
- Names: zh.json used 詹姆斯·麦克尼尔 in 8 places; now the owner-confirmed 麦克杰模 (CLAUDE.md). teacher-pan.html meta/og/JSON-LD description said McNeil trained with Pan from 1983; now 1984, per the owner's 2026-11-01 ruling and the page body (row 56). Translations updated in all languages.
- Publish: rebuilt language pages (372; lang QA passed), merged staging into main and pushed main once (main@c6b733f). Confirmed live: the new post and /blog show 'Kung Fu Etiquette: Loyalty, Respect and the Bow'. Also live now: free-first-class wording (martial arts only), Korean/Czech pages, page-speed work, contact-form fix. IndexNow pinged (empty replies = accepted): the new post, blog, ko/cs system-shih-shui, marrow-washing-south-korea, marrow-washing-czech-republic. update-log rows marked Live 2026-12-03. Credits ~225 until Dec 24 (estimate). Search Console queue: new post and /blog added.

## 2026-12-03 (daily Semrush run, fired Dec 4 UTC; on staging, live with the Sat Dec 5 publish)
- Semrush: 402 backlinks, 8 keywords, est. traffic 345; Position Tracking 'hsing i' #52 (was #53). Keyword data: lavado de medula (ES) 0, taoist sexual energy 20 US / 240 global, kung fu classes san diego 20.
- SEO (international): country travel pages' title/og:title/h1 now lead with 'Shih Shui' ('Shih Shui Marrow Washing & Taoist Lovemaking in {country}'; own-language templates updated in all 14 languages, e.g. es 'Shih Shui (lavado de médula) y amor taoísta en España', pt '... e Sexo Taoista no Brasil'). Pages regenerated with tools/build_country_pages.py.
- SEO (international): Taoist Lovemaking title/og:title '... | San Diego, CA' -> '... | Lessons Worldwide' (translated, 14 languages).
- SEO (domestic): homepage title 'Internal Kung-Fu & Tai Chi in San Diego | Santee, CA' -> 'Internal Kung Fu & Tai Chi Classes in San Diego | Santee' (translated).
- Language pages rebuilt (372; lang QA passed); QA passes.
- Follow-up (owner said go ahead, 2026-12-04): country-page Google titles over 60 characters shortened. English titles that would pass 60 now use 'Shih Shui & Taoist Lovemaking in {country}' (UK, Netherlands, Czech Republic; headings keep the full wording; rule built into tools/build_country_pages.py, with the short title's translation taken from the local heading). Greek 'Shih Shui (πλύση μυελού) και ταοϊστικός έρωτας στην Ελλάδα', Czech 'Shih Shui a taoistické milování v České republice', Italian 'Shih Shui, lavaggio del midollo e amore taoista in Italia'. All country titles now 60 characters or less. Language pages rebuilt; QA passes.
