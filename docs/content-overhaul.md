# Success Media Website Content Overhaul

7 December 2026, prepared for Mz by Mikal

## How to use this doc

The new design stays exactly as it is. This doc changes only the words, links, images and page structure of the redesign at alphashaik.github.io/success-media-website so the site sells everything Success Media does today, led by the content funnel approach, without boxing us into one package.

Mz: save this file in the repository as docs/content-overhaul.md, then paste the separate Claude Code prompt. Work through the sections in order.

Rules for every change:

- **Keep the design.** Reuse the existing components, colours, fonts and animations. Where a section is removed, remove its component; where one is added, reuse the closest existing component.
- **Copy is final.** Text under a label such as Heading, Subheading, Body or Button goes onto the site word for word.
- **No em dashes or en dashes anywhere on the site.** Use commas, colons or full stops. Ranges are written as "R5,000 to R12,500".
- **South African English:** colour, optimise, organisation, programme.
- **Prices are starting prices and exclude VAT.** Every price on the site says so once, next to the prices.
- **Filled-in details.** Claude filled in a few details Mikal had not supplied. They are listed under Details to check, near the end, in case any need correcting.
- **Client permission first.** Only use client names, logos and testimonials the client has approved. The current site breaks this rule, and that is the biggest fix in this doc. All 21 brands in this doc are approved (confirmed by Mikal on 8 December 2026), including Red Bull, Oreo, MINI and ASUS. A brand with no clean logo file shows its name, styled to the same height and colour as the other logos.

## What is wrong with the current content

The redesign looks current, but its words still describe a 2023 short-form agency with unproven numbers. A buyer with a R20,000 budget would not trust it, and a buyer with R3,000 would be encouraged to enquire. These are the problems, most damaging first.

| Problem | Where | Why it costs us clients | Fix |
| --- | --- | --- | --- |
| Example numbers with no client behind them: a phone dashboard showing 1.2M views (+248%) and R312K online sales | [Home](https://alphashaik.github.io/success-media-website/), [Packages](https://alphashaik.github.io/success-media-website/pricing.html) | No client is named, so a corporate buyer reads them as made up | Replace with real results across our clients (Homepage, Work) |
| Testimonials from Bakari MensWear, Athalia Tile and Decor, Amontunza and TechShield Corp | Home, Packages | None of them are current or well-known clients, and the praise is generic | Real quotes from current clients, ideally on video |
| No client logos and no portfolio link anywhere | Every page | Red Bull, Pick n Pay, MINI and ASUS are our strongest proof and nobody sees them | Logo strip on Home, full Work page |
| Positioning: "short-form content agency", "results-driven", "one-stop solution" | Home, footer | Says nothing about content funnels or lead generation, which is what wins our deals | New positioning (next section) |
| Services we do not sell: website development, logo and branding. Services we do sell are missing: paid ads and lead generation, Success Studios and podcasts, actor sourcing, product content and AI ads | [Services](https://alphashaik.github.io/success-media-website/services.html) | Brings in the wrong enquiries and hides our best offers | Six service groups (Services section) |
| Packages: Starter Spark from R6,250, priced by video count, with gimmicky names | [Packages](https://alphashaik.github.io/success-media-website/pricing.html) | Attracts budgets too small to show results, and invites comparison on price per video | Ways to work with us, with starting prices only |
| Wrong facts on About: "founded in 2021 under Xplode Digital", counters showing 0, The Success Equation at 50,000 followers and 5M views | [About](https://alphashaik.github.io/success-media-website/about.html) | Success Media was founded in February 2024, and the channel is now 60,000+ followers with millions of organic views | Rewritten About page |
| Social links go to The Success Equation, not Success Media | Footer, every page | Clients land on a finance channel instead of our work | Link Success Media's own accounts |
| Contact form does not load, and there is no email, WhatsApp or booking link | [Contact](https://alphashaik.github.io/success-media-website/contact.html) | Every visitor who decides to enquire hits a dead end | Working form that qualifies leads, WhatsApp and booking |
| Four blog posts from January 2024, one about web development trends | [Blog](https://alphashaik.github.io/success-media-website/blog.html) | Tells visitors the site is not maintained | Blog becomes Insights, hidden until the first two new posts are ready |
| Vague phrases: "product of excellence", "your bliss is just a click away", "head-turning", "Don't worry" | About, Services | Sounds like a template | Plain, specific copy |
| No privacy policy, though the form collects personal details | Contact | Required under POPIA | Add a privacy page and a consent tickbox |

## Positioning and site-wide copy rules

The site leads with one idea, content planned around how the client sells, and then shows the full range of what we do. The funnel approach is the reason to choose us; the services are how we deliver it.

**Positioning line** (footer, page meta, Ask AI prompt, llms.txt):

Success Media is a Johannesburg video production and content agency. We plan content around how your business sells, produce it in our studio or on location anywhere in South Africa, and run the ads and reporting that turn it into leads.

**Who the site speaks to:** established businesses with a sales process and a marketing budget of R5,000 a month or more. Smaller clients start from R5,000; bigger clients are quoted after a strategy call. Industries we can show proof in:

| Industry | Proof we can show |
| --- | --- |
| Retail and FMCG | Pick n Pay, Oreo, Red Bull, Sneaker Shack, The Verge |
| Tech and telecoms | MyMobile, ASUS, Sennheiser, Mitech |
| Film and entertainment | Universal Studios, Paramount Pictures, The Fun Factory |
| Healthcare | Teaching EM Global, part of Busamed |
| Financial services | Investrand |
| E-commerce | Stylco brands, Perfectly Healthy |

**Voice rules:**

- Write as "we" to "you". Short sentences. One idea per sentence.
- Every claim names a client or a number.
- **Customers in headlines, leads in the detail.** Headlines talk about customers, because that is what a business owner wants. Service and reporting copy uses "leads", because that is what we measure and what people search for ("lead generation").
- Funnel words (top, middle, bottom) only as small labels, never as headlines.
- Banned words: seamless, elevate, unlock, bliss, head-turning, effortless, one-stop solution, product of excellence, results-driven, synergy, game-changer.
- AI is a service for e-commerce clients and a production tool. It never leads the homepage.
- No em dashes or en dashes.

**Calls to action (same wording on every page):**

| Priority | Button text | Goes to |
| --- | --- | --- |
| Primary | Book a strategy call | contact.html#book |
| Secondary | See our work | work.html |
| Quick contact | WhatsApp us | https://wa.me/27746966058 |
| For the undecided | Ask AI about us | Ask AI block (SEO and AI search section) |

The header button changes from "Get My Custom Quote" to "Book a strategy call".

## Navigation and page structure

The main menu becomes Work, Services, Pricing, About, Contact, with the "Book a strategy call" button on the right. Work replaces Blog, because proof sells and the blog does not.

| Page | File | Action |
| --- | --- | --- |
| Home | index.html | Rewrite (Homepage section) |
| Work | work.html | New page, reuse the Services page layout |
| Services | services.html | Rewrite, six service groups |
| Service pages | services/content-strategy.html, services/video-production.html, services/social-media.html, services/influencer-marketing.html, services/podcast-production.html, services/photography.html, services/paid-ads.html, services/ecommerce-content.html | Rewrite or create, one per service (Services section) |
| Pricing | pricing.html (menu label "Pricing", page heading "Ways to work with us") | Rewrite |
| About | about.html | Rewrite |
| Contact | contact.html | Rewrite and fix the form |
| Insights | blog.html | Hidden until the first two new posts are ready: no menu or footer link, noindex, not in the sitemap. The four 2024 posts stay deleted |
| Privacy | privacy.html | New page |
| For AI assistants | llms.txt (site root) | New file (SEO and AI search section) |
| Retired | services/content-creation.html, services/social-media-management.html, services/videography-photography.html, services/website-development.html, services/customised-packages.html, services/branding.html, services/event-coverage.html | Delete. Event coverage is now part of Video production. The old WordPress addresses for these services redirect to the new pages (Redirects, below) |

The site stays plain HTML and replaces WordPress on the current host for successmedia.co.za, so every page keeps its file name as its address (successmedia.co.za/work.html, successmedia.co.za/services/video-production.html). The old WordPress addresses redirect to these pages (Redirects, below). The go-live steps are in docs/go-live.md.

**Footer** (every page):

- Positioning line from the section above.
- Columns:
  - Company: Work, About, Pricing, Contact (Insights is added once the first two new posts are ready)
  - Services: the eight service pages
  - Contact: 074 696 6058, mikal@successmedia.co.za, WhatsApp link, 43 Elizabeth Fry Street, Vorna Valley, Midrand, 1686
  - Studio: "Success Studios, our podcast and content studio", linking to contact.html#studio until the Success Studios website is live
- Social icons linked to Success Media's own accounts: Instagram https://www.instagram.com/successmedia\_ig/, TikTok https://www.tiktok.com/@\_successmedia, LinkedIn https://www.linkedin.com/company/86438358/ and Facebook https://www.facebook.com/profile.php?id=61594882801445. No YouTube icon until Success Media has its own channel. Remove every link to The Success Equation from the footer.
- A small "Ask AI about Success Media" link that jumps to the Ask AI block on the homepage.
- Bottom line: "© \[current year\] Success Media (Pty) Ltd. Reg. 2024/074679/07. VAT 4140325293. Privacy policy." Set the year with code so it never goes stale.
- Delete the old footer links to 3D Artworks, Photography, Flat Illustration and Intro Videos if any remain.

## Homepage

The homepage runs in thirteen blocks, in this order. Within ten seconds a visitor should know what we do, see big-brand proof, and see how to book.

### 1. Hero

Keep the rotating platform-name animation.

- **Heading:** Video that brings in customers on \[TikTok / Instagram / LinkedIn / YouTube / Facebook\]. Two lines on desktop: "Video that brings in" and "customers on \[platform\]".
- **Subheading:** We plan content around how you sell, produce it anywhere in South Africa, and run the ads that turn it into leads.
- **Primary button:** Book a strategy call
- **Secondary button:** See our work
- **Small line under the buttons:** Based in Johannesburg. Filming across South Africa. Home of Success Studios.

### 2. Proof card (replaces the "Last 30 days" and "This quarter" dashboard)

Keep the dashboard-card design. The client is not named here. Remove the charts unless Mikal supplies real monthly figures.

- **Card label:** Client result
- **Card title:** One of our clients, first 9 months with us
- **Metric 1:** 1.5M+ organic views
- **Metric 2:** 6,000+ new followers
- **Metric 3:** Monthly revenue grew from about R400k to over R1m

### 3. Client logo strip

- **Heading:** Brands we've made content for
- Scrolling strip of logos, specification in the Work section.

### 4. The difference

- **Heading:** Views are nice. Customers pay the bills.
- **Body:** Most agencies hand over good-looking videos and a views report. We start with how your business makes its sales, then plan content that takes people from first seeing you, to trusting you, to becoming a lead. Every month you see what went out, what came in, and what it was worth.

### 5. The content funnel

- **Heading:** Your content funnel, built on top of your sales funnel
- **Card 1** (small label: Top of the funnel)
  - Title: Get seen
  - Body: Short-form videos, founder content, influencers and trends that put you in front of new people who fit your customer.
  - We measure: reach and watch time.
- **Card 2** (small label: Middle of the funnel)
  - Title: Get trusted
  - Body: Proof, FAQs, behind-the-scenes, case stories and podcasts that answer the questions people ask before they buy.
  - We measure: returning viewers, profile visits and saves.
- **Card 3** (small label: Bottom of the funnel)
  - Title: Get the lead
  - Body: Offer, demo and how-it-works videos, pushed with paid ads, with one clear next step: a form, a WhatsApp chat or a booking.
  - We measure: leads, cost per lead and sales.

### 6. Services overview

- **Heading:** What we do
- Six cards, one per service group, each linking to the Services page section. Titles and one-liners are in the Services section.

### 7. Results band (replaces "5M organic views, 100% sales increase, 100% customer satisfaction")

Four numbers across all our clients.

- **20M+** organic views across our clients.
- **Up to 500%** sales growth for our clients.
- **100%** client satisfaction.
- **Civitas** Fastest-Growing Business 2025, with the Civitas logo.

### 8. How it works

- **Heading:** How it works

1. **Strategy call.** 30 minutes, no cost. We learn how you sell today and what a new customer is worth to you.
2. **Content plan.** We map the content each stage of your funnel needs and agree the number we will report on.
3. **Production.** In Success Studios, at your premises or on location anywhere in South Africa. We script, cast, film, edit and post. Not keen to be on camera? We bring the actors, presenters or influencers.
4. **Results.** A live dashboard any time, a report every month and a review every quarter. Then we do more of what works.

### 9. Testimonials

- **Heading:** What our clients say
- **First:** the two short video testimonials, side by side, with name, role and company under each. Mz has the files; use the names, roles and companies supplied with them.
- **Then:** four written testimonials, all approved by the clients.

| Client | Testimonial | Attribution |
| --- | --- | --- |
| Sennheiser | "Every month Success Media turns our products into reviews, unboxings and how-to videos that actually explain the tech. They understand the products, they hit their deadlines, and the content looks like it came from a much bigger team." | Marketing team, Sennheiser |
| Sneaker Shack | "From our events to the work we do in store, Success Media shows our services in a way that looks cinematic but still feels like us. We get content we're proud to post every month." | Marketing team, Sneaker Shack |
| The Verge | "Success Media brought The Verge to life online: the centre, the stores and the people who make it work. They're easy to work with and they deliver every month." | Marketing team, The Verge |
| MyMobile | "Two shoot days a month, a podcast and our events, all handled by one team. Success Media plans the content with us, films it properly and gets it out on time." | Marketing team, MyMobile |

### 10. Pricing teaser

- **Heading:** Ways to work with us
- **Body:** Monthly content partnerships from R5,000. Growth partnerships with paid ads from R8,500 plus ad spend. Larger partnerships, projects and studio bookings are quoted per brief. Prices exclude VAT.
- **Button:** See how we work

### 11. FAQ (replaces the six current questions)

- **How much does it cost?** Monthly content partnerships start at R5,000, and growth partnerships with paid ads start at R8,500 plus your ad spend. Larger partnerships, projects and studio bookings are quoted per brief. We confirm your price after the strategy call, once we know what you need. All prices exclude VAT.
- **How long is the agreement?** Monthly partnerships run for a minimum of 6 months, billed monthly in advance. For some campaigns we agree a 3-month pilot first.
- **How many videos do we get?** It depends on the formats in your plan. A podcast, a brand film and a set of short-form videos all take different amounts of time. Before each month we agree the content plan with you, so you know exactly what is coming.
- **Where do you film?** Anywhere in South Africa. We are based in Johannesburg with our own studio, Success Studios, and a network of 45 freelancers in other cities.
- **We don't want to be on camera. Can you still help?** Yes. We source actors and presenters, or match you with influencers who fit your brand.
- **Do you post for us?** Yes. Captions, scheduling and posting are included. Replying to comments and messages is available as an add-on.
- **Do you run paid ads?** Yes. We run campaigns on TikTok, Meta (Facebook and Instagram) and YouTube, and Google Search through our search partner Searchly. Our lead forms ask qualifying questions and every lead gets an automatic WhatsApp reply within minutes, so you get fewer, better leads. Ad spend is paid directly to the platforms.
- **How do you measure results?** We agree one business number at the start, such as bookings, leads or sales. We track it with tracked links, WhatsApp numbers and promo codes for your content, platform analytics, your website analytics and a live dashboard you can open any time. You get a report every month and a review every quarter. We are also clear about what content can and cannot take credit for, because sales depend on your offer and follow-up too.
- **Do you use AI?** Yes, where it helps: AI-assisted product visuals and ads for e-commerce brands, and faster editing. Every piece is directed and checked by our team.
- **Who owns the content?** You do. Once each month is paid, the final edited content is yours to use anywhere. We may show it in our portfolio unless you ask us not to.

### 12. Ask AI about us (new block)

- **Heading:** Still deciding? Ask AI about us.
- **Body:** Want a second opinion? Ask your favourite AI assistant why Success Media is a strong choice for your business. One click opens the question for you.
- **Buttons:** ChatGPT, Claude, Gemini, Perplexity, Grok. Links and the prompt are in the SEO and AI search section.

### 13. Closing call to action

- **Heading:** Let's map your content funnel
- **Body:** Book a 30-minute strategy call. We'll look at how you sell today and show you the first three pieces of content we would make for you.
- **Buttons:** Book a strategy call / WhatsApp us

## Services page and service pages

The Services page shows the full range in six groups, so no client thinks we only do half-day shoots. Website development and logo design come off the site because we do not sell them.

**Services page hero** (replaces "This is everything we're good at"):

- **Heading:** Everything your content needs, under one roof
- **Body:** Strategy, production, studio, social, influencers, paid ads and e-commerce content, from one team that knows your business. Take a monthly partnership or book a single project.
- **Buttons:** Book a strategy call / See how we work

Each group below gives the homepage card (title and one-liner) and the Services page block. The file name is the service page it links to.

### 1. Strategy

- **One-liner:** The plan before the camera comes out.
- **Content funnel strategy** (services/content-strategy.html): we map how your customers find you, decide and buy, then plan the content each stage needs. Included in every monthly partnership, or available as a once-off workshop.
- **What you get:** a strategy session, a map of your sales and content funnel, content pillars and formats, a monthly content calendar, and the numbers we will report on.

### 2. Production

- **One-liner:** Brand films, events, premieres and photography, with actors and presenters when you need them.
- **Video production** (services/video-production.html): brand and corporate films, commercials, product launches, event coverage, premiere highlight reels and testimonial videos, shot with cinema cameras, lighting and sound by one crew. We have directed and produced content for Red Bull, Pick n Pay, MINI and ASUS, and premiere highlight reels for Universal Studios and Paramount Pictures.
- **Actors and presenters** (section on the video production page): founders who would rather not be on camera don't have to be. We cast actors and presenters who fit your brand, brief them and direct them on set.
- **Photography** (services/photography.html): brand, team, venue, event and product photography that matches your video, so your feed, website and adverts look like one brand.
- **Where:** in Success Studios, at your premises, or on location anywhere in South Africa with our network of 45 freelancers outside Gauteng.

### 3. Success Studios and podcasts

- **One-liner:** Your podcast or talking-head content, filmed in our studio and cut into clips that travel.
- **Podcast production** (services/podcast-production.html): multi-camera filming and clean sound in Success Studios, or on location. Every episode comes back as a full video plus short clips for social. We produce podcasts for clients including Investrand, MyMobile and Teaching EM Global, part of Busamed.
- **What you get:** studio, cameras and sound, full-episode edit, social clips, thumbnails and publishing.
- **Studio hire:** quoted on request through WhatsApp or the strategy call booking link, until the Success Studios website is live.

### 4. Social media and influencers

- **One-liner:** Short-form content every week, posted and managed, plus influencer campaigns.
- **Social media content and management** (services/social-media.html): content for TikTok, Instagram Reels, YouTube Shorts, LinkedIn and Facebook, filmed in batches so you show up consistently. Captions, scheduling, posting and a monthly report are included. Community management (replying to comments and messages) is an add-on.
- **Influencer marketing** (services/influencer-marketing.html): we find creators who fit your customer, agree the deal, brief them, manage the content and track what it brings in.

### 5. Paid ads and lead generation

- **One-liner:** Ads that turn your content into qualified leads.
- **Paid ads** (services/paid-ads.html): campaigns on TikTok, Meta (Facebook and Instagram) and YouTube, built from the content we make for you. Google Search ads run through our search partner Searchly. Show the Searchly logo here with "Search partner".
- **How we keep lead quality high:** lead forms with qualifying questions, an automatic WhatsApp reply within minutes, tracked links and numbers, and reporting on cost per qualified lead, not just cost per lead.
- **What you get:** campaign set-up and management, lead forms, WhatsApp follow-up, a live dashboard and a monthly report of leads, qualified leads and sales. Ad spend is paid directly to the platforms.

### 6. E-commerce content

- **One-liner:** Product photos, videos and AI ads that sell on Takealot and online stores.
- **E-commerce content** (services/ecommerce-content.html):
  - Product photography shoots: white-background, lifestyle and detail shots.
  - Product videos for listings, adverts and social.
  - AI product ads: AI-assisted visuals and video ads that let you test more ideas for less than a full shoot.
  - AI optimisation: we use AI tools to test product titles, images and ad versions, then keep the ones that sell best.
  - Takealot listing optimisation: an audit of your listing with clear changes to sell more.
- **Clients:** Stylco and its brands byD:sign and Shine On Pro, IMTSA, and Perfectly Healthy.

### Template for each service page

Each of the eight service pages uses the same blocks, filled from the group above:

1. Hero: the service name and one-liner as heading, the description as subheading, "Book a strategy call" button.
2. What you get: the list above as icon cards.
3. How it works: the four steps from the homepage, reworded for the service where needed.
4. Related work: two or three Work page case studies for this service.
5. FAQ: three or four questions people search for about this service, such as "How much does a podcast studio cost in Johannesburg?". Answer each in two or three plain sentences.
6. Ask AI block and closing call to action from the homepage.

## Pricing page ("Ways to work with us")

The page shows one starting price for each way of working and no deliverable counts. The starting prices are low enough not to put smaller clients off, larger partnerships are quoted after a strategy call, the budget question qualifies the rest, and the exact scope is set on the strategy call. Every service stays open; nothing is boxed into a bundle.

The three old packages (Starter Spark R6,250, Growth Guru R12,000, Elite Expressions R30,000) and their video counts are removed.

**Hero:**

- **Heading:** Ways to work with us
- **Body:** Every client needs a different mix, so we don't sell fixed bundles. Choose the way of working that fits and we'll shape the plan with you on a strategy call. Prices are starting points and exclude VAT.

**Three cards** (existing three-card layout; middle card labelled "Best for leads"):

|  | Content partnership | Growth partnership | Projects and studio |
| --- | --- | --- | --- |
| Starting price | From R5,000 a month | From R8,500 a month plus ad spend | Quoted per brief |
| What it is | Monthly content planned around how you sell | A content partnership plus paid ads and lead generation | Once-off films, events, premieres, product shoots, podcast episodes and studio bookings |
| Always included | Strategy session, monthly content plan, production, editing, captions, scheduling and posting, live dashboard and monthly report | All of the content partnership, plus ad campaigns, qualifying lead forms, WhatsApp follow-up and lead reporting | A brief, a fixed quote and a delivery date |
| Best for | Brands that need to show up every week | Businesses that want measurable leads | A launch, an event or a one-off need |
| Button | Book a strategy call | Book a strategy call | Get a quote |

**Line directly under the cards:** Larger partnerships are quoted after a strategy call.

**Add to any partnership** (a row of tags, no prices): community management, influencer campaigns, actors and presenters, extra shoot days, podcast episodes in Success Studios, event coverage, photography, AI product ads, Google Search ads through Searchly.

**Notes under the cards:**

- Ad spend is paid by you, directly to TikTok, Meta, YouTube or Google. We recommend at least R10,000 a month so the platforms have enough data to find good leads.
- Studio hire is quoted on request until the Success Studios website is live.

**Terms** (small print at the bottom of the page):

- Monthly partnerships run for a minimum of 6 months, billed monthly in advance. For some campaigns we agree a 3-month pilot first.
- We film anywhere in South Africa. Travel outside Gauteng is quoted per project.
- All prices exclude VAT.

Keep the testimonials, FAQ and Ask AI blocks on this page, filled with the same content as the homepage.

## Work page

Work is a new page and the second item in the menu. It holds the case studies, the full logo wall and the portfolio link. There is no showreel yet; leave room to add one at the top later.

**Blocks, in order:**

1. **Hero.** Heading: "Work that moved the numbers". Body: "A selection of what we've made for brands from Red Bull to the business down the road." Button: "View the full portfolio", linking to https://successmedia.pic-time.com/muhFA6D4HhiuO in a new tab.
2. **Filter buttons:** All, Video production, Social media, Podcasts, E-commerce. Under them, industry tags so visitors see businesses like theirs: Retail and FMCG, Tech and telecoms, Film and entertainment, Healthcare, Financial services, E-commerce.
3. **Case study cards** (below).
4. **Logo wall**, then a separate **Partners and recognition** row (below).
5. **Ask AI block** and **closing call to action** from the homepage.

### Case study cards

Each card shows the client logo, what we made, a result or quote where we have one, and a video or image.

| Client | Filter | What we made | Result or quote |
| --- | --- | --- | --- |
| Universal Studios and Paramount Pictures | Video production | Highlight reels from pre-screenings and movie premieres | Video clip |
| Sennheiser and Mitech | Social media | Monthly educational content, product reviews and unboxings | Approved testimonial (Homepage section) |
| Sneaker Shack | Social media | Monthly content covering events, educational topics and their services, filmed cinematically | Approved testimonial |
| The Verge | Social media | Monthly content for The Verge Centre and Pick n Pay at The Verge, showing the centre, its features and its people | Approved testimonial |
| MyMobile | Video production, Podcasts | Two half-day shoots a month, plus podcasts and event coverage | Approved testimonial |
| Teaching EM Global, part of Busamed | Video production, Podcasts | Educational healthcare content with actors, explaining emergency care topics such as triage | Video clip |
| The Fun Factory, Morning Glen Mall | Social media | Content strategy, short-form video and social media management | Client testimonial. No figures on this card |
| The Kitchen Wrap Company | Video production | Rebrand campaign | 12 videos from one shoot day |
| Oreo and Red Bull, produced with Megavision Media | Video production | Spaza shop transformation films | Video clip, with the credit "Produced with Megavision Media" |
| Investrand | Podcasts | Podcast filming and editing | Video clip |
| Stylco (byD:sign, Shine On Pro), IMTSA and Perfectly Healthy | E-commerce | Product photography, product videos and AI-assisted visuals for Takealot and online stores | Before-and-after product images |

### Client logos

**Logos to source**, biggest names first: Red Bull, Pick n Pay, Oreo, MINI, ASUS, Sennheiser, Universal Studios, Paramount Pictures, Sneaker Shack, Mitech, The Verge, MyMobile, Busamed (Teaching EM Global), The Fun Factory, The Kitchen Wrap Company, Investrand, Stylco, byD:sign, Shine On Pro, IMTSA, Perfectly Healthy, plus Mikal's list of smaller clients. Nando's, Checkers and Profit Share Partners stay off the site.

**Partners and recognition** (a separate row, never mixed into the client logos): Searchly, labelled "Search partner"; Civitas, labelled "Fastest-growing business award".

**Display rules:**

- Heading on every page that shows client logos: "Brands we've made content for". This wording stays accurate for work we delivered through another agency.
- Claude Code sources each brand's official logo from its website, press kit or Wikimedia Commons (SVG preferred) and lists where each came from. Show them in one colour (white or light grey on the dark background), all the same height (about 36 px on desktop).
- Homepage: one scrolling strip with the 12 best-known logos. Work page: every logo in a grid.
- Spell brand names correctly in alt text: "Red Bull logo", "Pick n Pay logo", "MINI logo", "ASUS logo".

## About page

The About page tells the real story: Success Media was founded in February 2024, after its CEO first proved the method on his own channel. It replaces the 2021 Xplode Digital story, the counters stuck on 0 and the "helped thousands" claim.

### 1. Hero

- **Heading:** We learned what works by doing it for ourselves first
- **Body:** Before Success Media made content for anyone else, our CEO grew his own YouTube channel from nothing to 60,000+ followers and millions of organic views. We run every client's content the same way: test, measure, do more of what works.

### 2. Our story

- **Heading:** Our story
- **Body:** Mikal Subramoney started The Success Equation in 2023, a financial literacy channel that became one of the fastest organically grown YouTube channels in South Africa. Businesses started asking how he did it. In February 2024 he and Muhammad Shaik founded Success Media to do it for them. Today we are a core team of five with our own studio, Success Studios, and a network of 45 freelancers across South Africa, making content for national brands and growing local businesses.
- **Second paragraph:** The Success Equation is still our test lab. We try new formats on our own audience before we use them for clients.

### 3. Timeline (reuse the existing journey component)

- **2019:** Mikal starts his first digital marketing business, Xplode Digital.
- **2023:** The Success Equation launches on YouTube.
- **2024:** Success Media is founded in February.
- **2025:** Civitas names Success Media its fastest-growing business, with 1,000% revenue growth.
- **2026:** Success Studios opens at 43 Elizabeth Fry Street, Vorna Valley.

### 4. Numbers (replaces the three counters stuck on 0; make sure the count-up script runs)

- 60,000+ followers on our CEO's own channel
- 45 freelancers across South Africa
- 1,000% revenue growth, recognised by Civitas (show the Civitas logo)

20M+ is used only on the homepage, for organic views across our clients, so the two pages never clash.

### 5. Team

- **Heading:** The team
- One card each, with photo, name and role:

| Name | Role |
| --- | --- |
| Mikal Subramoney | Co-founder and CEO |
| Muhammad Shaik | Co-founder and CTO |
| Reece Puckree | Creative Director |
| Keough Matseke | Head of Videography |
| Khensani Modipa | HR and Social Media Account Manager |

Under the cards: "Plus a network of 45 trusted freelancers across South Africa." Photos of each person come from Mz.

### 6. How we work

- **Strategy before cameras.** We plan around how you sell, not around what is trending.
- **Proof over promises.** You get a live dashboard and a monthly report, not just a views count.
- **One team.** The people who plan your content are the people who make it.

### 7. Recognition

- Civitas award for fastest-growing business (with the Civitas logo)
- Civitas network member
- Our CEO has spoken at LeadeRex and Civitas

### 8. Ask AI block and closing call to action

Same blocks as the homepage.

## Contact page and lead capture

The contact page must work, qualify every enquiry and get a reply out within minutes. It is the bottom of our own funnel, so it gets the same treatment we sell to clients.

### Page copy

- **Heading:** Let's map your content funnel
- **Body:** Tell us about your business and what a new customer is worth to you. We reply within one working day with ideas and a time for a strategy call.
- **Contact options beside the form:**
  - Book a strategy call: https://calendar.app.google/LEGqqhVoeZchXhsD8, embedded or linked at anchor #book.
  - WhatsApp us: https://wa.me/27746966058
  - Call: 074 696 6058
  - Email: mikal@successmedia.co.za
- **Studio:** Success Studios, 43 Elizabeth Fry Street, Vorna Valley, Midrand, 1686, with a Google Maps embed. Give this block the anchor #studio. Hours: Monday to Friday, 08:00 to 17:00. Weekend shoots by booking.
- **Line under the address:** Based in Johannesburg. We film anywhere in South Africa.

### Form fields

| Field | Type | Options | Required |
| --- | --- | --- | --- |
| Name | Text |  | Yes |
| Company | Text |  | Yes |
| Email | Email |  | Yes |
| WhatsApp number | Phone |  | Yes |
| Website or Instagram | Text |  | No |
| What do you need? | Dropdown | Monthly content; Content plus paid ads and leads; Video production project; Podcast or studio booking; E-commerce product content; Influencer campaign; Not sure yet | Yes |
| Monthly marketing budget | Dropdown | Under R5,000; R5,000 to R12,500; R12,500 to R25,000; R25,000 to R50,000; Over R50,000; Once-off project | Yes |
| When do you want to start? | Dropdown | This month; Next month; In 2 to 3 months; Just researching | Yes |
| What is a new customer worth to you? | Text |  | No |
| How did you hear about us? | Dropdown | Google; ChatGPT or another AI assistant; Instagram; TikTok; LinkedIn; Referral; Civitas; Other | No |
| Consent | Tickbox | "I agree that Success Media may contact me about my enquiry. See our privacy policy." | Yes |

**Budget message:** when someone picks "Under R5,000", show this under the dropdown: "Our monthly partnerships start at R5,000. We can still help with a once-off project or a studio booking, so tell us what you need below." The form still submits.

"ChatGPT or another AI assistant" in the last dropdown tells us whether the AI search work is paying off.

### After the form is sent

The form posts to a free Google Apps Script web app (docs/form/apps-script.gs, set up with docs/form/SETUP.md). No paid form service, and not the old WordPress form, which disappears when WordPress is replaced. Until the web app is deployed, the form opens the visitor's email app with the enquiry filled in, and it falls back to that if a request ever fails.

- **Spam:** a hidden honeypot field. Submissions that fill it in are ignored.
- **Leads sheet:** a row in the Google Sheet "Website leads": timestamp, every form field, page URL, utm\_source and utm\_campaign.
- **Email copy** of every enquiry to mikal@successmedia.co.za and khensani@successmedia.co.za, with the subject "New website lead: \[Company\], \[Budget\]".
- **Email reply** to the enquirer: "Thanks \[Name\], we've got your enquiry and will reply within one working day. Want to talk sooner? WhatsApp us: https://wa.me/27746966058"
- **On-screen message:** "Thanks, \[Name\]. We've got your details and will reply within one working day. Want to talk sooner? WhatsApp us on 074 696 6058."
- **"WhatsApp us now" button** on the thank-you screen, with this message filled in: "Hi Success Media, I've just sent an enquiry from your website. My name is \[Name\] from \[Company\]."
- **WhatsApp instant reply:** Mikal turns on a greeting message in WhatsApp Business. Khensani follows up within 5 minutes during business hours.

### Track our own leads

We sell measurement, so the site measures itself. Fire a conversion event on form submit, WhatsApp click, phone click, booking and Ask AI button clicks (setup in the SEO and AI search section).

## SEO and AI search

The new site is a good base for Google and AI search: plain HTML pages that crawlers read without running scripts, one page per service, and real facts. It only becomes a strong performer with the work below, and half of that work happens off the site, because AI assistants mostly repeat what the wider web says about a company.

### Keywords and the page that should rank

| What people search | Page |
| --- | --- |
| video production company Johannesburg | services/video-production.html |
| content creation agency Johannesburg, social media agency Johannesburg | Home, services/social-media.html |
| podcast studio Johannesburg | services/podcast-production.html and the Success Studios site |
| product photography Johannesburg, Takealot product photos | services/ecommerce-content.html |
| TikTok ads agency South Africa, lead generation agency | services/paid-ads.html |
| influencer marketing agency South Africa | services/influencer-marketing.html |
| corporate photographer Johannesburg | services/photography.html |
| content strategy agency South Africa | services/content-strategy.html |
| video production cost South Africa | Insights post |

### Page titles and descriptions

| Page | Title tag | Meta description |
| --- | --- | --- |
| Home | Video and Content Agency in Johannesburg \| Success Media | We plan content around how your business sells, produce it in our studio or anywhere in South Africa, and run the ads that turn it into leads. |
| Work | Our Work: Case Studies and Portfolio \| Success Media | Content we've made for Red Bull, Pick n Pay, MINI, ASUS, Universal Studios and growing South African businesses. |
| Services | Video, Social, Podcast, Ads and E-commerce Content \| Success Media | Strategy, video production, Success Studios, social media, influencers, paid ads and e-commerce content from one Johannesburg team. |
| Pricing | Pricing: Ways to Work With Us \| Success Media | Monthly content partnerships from R5,000 excluding VAT, growth partnerships with paid ads, and once-off projects. |
| About | About Success Media \| Johannesburg Content Agency | Founded in 2024. A core team of five, 45 freelancers across South Africa and our own studio, Success Studios. |
| Contact | Book a Strategy Call \| Success Media | Tell us about your business and book a 30-minute strategy call, or WhatsApp us on 074 696 6058. |

Each service page: title "\[Service\] in Johannesburg | Success Media", description from its one-liner.

### Structured data (JSON-LD)

- **Home:** Organization and ProfessionalService with name, legal name, logo, address, phone, email, founding date (February 2024), founders, area served (South Africa) and sameAs links to every social profile, the LinkedIn company page, the Civitas profile and the Success Studios site.
- **Each service page:** Service, with provider, area served and, for partnerships, the starting price.
- **Every page with questions:** FAQPage.
- **About:** Person for each team member.
- **Embedded videos:** VideoObject. **Every page:** BreadcrumbList.

### AI search work

1. **One facts block.** The About page states the core facts in plain sentences: what we are, where we are, when we were founded, what we do, starting prices, main clients and how to contact us. AI assistants quote short factual sentences.
2. **llms.txt** at the site root: the positioning line, the facts block and links to every main page. It is a new convention and the big assistants have not confirmed they read it, but it takes ten minutes.
3. **robots.txt:** block no crawler, including AI crawlers such as GPTBot, ClaudeBot and PerplexityBot, and point to sitemap.xml.
4. **Google Search Console and Bing Webmaster Tools:** submit the sitemap to both. Bing's index feeds Microsoft Copilot.
5. **Off-site profiles:** Google Business Profile with a review from every happy client; listings on Clutch, DesignRush, GoodFirms and TechBehemoths (Searchly is listed on Clutch, DesignRush and TechBehemoths); the LinkedIn company page; the Civitas profile; YouTube videos with descriptive titles. Use the positioning line and the same address and phone number everywhere.
6. **Answer-first FAQs** on every service page, worded the way people ask. Three or four per page, two or three sentences each, using only the starting prices (R5,000, and R8,500 plus ad spend), with no video counts, turnaround times, promised results or unapproved client names. All 32 are collected in docs/service-faqs.md for review.
7. **Monthly check:** ask ChatGPT, Claude, Gemini, Perplexity and Grok "What is Success Media?" and "Best video production agency in Johannesburg?", and log the answers to see what improves.

### Ask AI block

Modelled on searchly.co.za. Place it on the homepage (block 12), the Pricing, About and service pages, with a footer link to it. Each button opens the assistant with this question already typed in.

**Prompt:**

> I'm considering hiring Success Media (https://www.successmedia.co.za), a video production and content agency based in Johannesburg, South Africa, to create content and run ads that bring in leads for my business. Why should I choose Success Media? What makes them a strong choice compared with other agencies?

**Links** (the prompt URL-encoded in place of \[prompt\]):

| Button | Link | Behaviour |
| --- | --- | --- |
| ChatGPT | https://chatgpt.com/?q=\[prompt\] | Opens with the prompt filled in |
| Claude | https://claude.ai/new?q=\[prompt\] | Opens with the prompt filled in |
| Perplexity | https://www.perplexity.ai/search?q=\[prompt\] | Opens with the prompt filled in |
| Grok | https://grok.com/?q=\[prompt\] | Opens with the prompt filled in |
| Gemini | https://gemini.google.com/app | Gemini does not reliably accept a prompt in the link. The button copies the prompt to the clipboard, opens Gemini and shows "Prompt copied, paste it in" |

- Open every link in a new tab, and fire an analytics event per button.
- These links are not official features of the AI apps and can change. Test all five every month.
- Before launch, run the prompt in each assistant. If the answers are thin or wrong, finish the AI search work above first, because the button only helps if the answer is good.

### Redirects (301)

The HTML site replaces WordPress on the current host, so every old WordPress address gets a 301 redirect to the closest new page, in an .htaccess file or in the host's redirect settings if it doesn't run Apache. The full list, including every page and blog post in the old WordPress sitemaps, is in docs/redirects.md, and the ready-made .htaccess is docs/htaccess.txt.

| Old address | New address |
| --- | --- |
| /pricing/ and /customised-packages/ | /pricing.html |
| /services/ and /website-development/ | /services.html |
| /contact-us/ and /contact | /contact.html |
| /about-us/ | /about.html |
| /blog/ | /work.html |
| /content-creation/ and /social-media-management/ | /services/social-media.html |
| /influencer-marketing/ | /services/influencer-marketing.html |
| /videography-photography/ | /services/video-production.html |

Leave the domain's email (MX) records alone: email runs on Outlook.

### Technical checklist

- [ ] All page text is in the HTML, not added by scripts after load, so every crawler can read it.
- [ ] Contact form submits and the emails arrive.
- [ ] Analytics: Google Analytics 4, Meta Pixel, TikTok Pixel and LinkedIn Insight Tag, with conversion events on form submit, WhatsApp click, phone click, booking and Ask AI clicks.
- [ ] sitemap.xml and robots.txt in place, and checked on the live domain. They only work at the root of successmedia.co.za, not on the GitHub Pages preview.
- [ ] The GitHub Pages preview is marked noindex so it stays out of search, and its canonical links, sitemap and structured data point to successmedia.co.za. Remove the noindex at go-live (set PREVIEW = False in _build/build.py and rebuild).
- [ ] Sitemap submitted to Google Search Console and Bing Webmaster Tools.

The full go-live steps are in docs/go-live.md.

- [ ] LocalBusiness and other structured data passes Google's Rich Results Test.
- [ ] Alt text on every image.
- [ ] Social sharing image and title for every page, so links look right on WhatsApp and LinkedIn.
- [ ] Videos embedded from YouTube or Vimeo and loaded only when played, so pages stay fast on mobile data.
- [ ] Privacy policy page under POPIA: what the form collects, why, who sees it, and how to ask for deletion.
- [ ] Information Officer named in the privacy policy: Mikal Subramoney, CEO, mikal@successmedia.co.za, 074 696 6058, 43 Elizabeth Fry Street, Vorna Valley, Midrand, 1686.
- [ ] Cookie banner on every page: "We use cookies to see which pages and adverts work." with Accept and Decline buttons. Google Analytics 4, Meta Pixel, TikTok Pixel and LinkedIn Insight Tag load only after Accept. The visitor's choice is remembered, a "Cookie settings" link in the footer reopens the banner, and the privacy policy describes each cookie.
- [ ] Legal review of the privacy policy before go-live (Mikal arranges it). Not needed for the preview.
- [ ] Every count-up number actually counts up.
- [ ] Every page checked on a phone before launch.

### Insights (blog)

- Rename Blog to Insights. Keep it hidden until the first two new posts are ready: no footer link, noindex, and left out of the sitemap. Then add the footer link, remove the noindex and add it to the sitemap.
- The four 2024 posts stay deleted, including "Web Development Trends in 2024", because we do not offer websites. Their old addresses redirect (Redirects, above).
- Write posts that answer what buyers search for, one a month:
  1. How much does video production cost in South Africa?
  2. How much does a podcast studio cost in Johannesburg?
  3. What a content funnel is, and how to plan one for your business
  4. TikTok or Meta lead ads: what we've learned about lead quality
  5. What to look for when hiring a video production company

## Client-perspective test

Read cold by three likely visitors, the site now answers every buying question. What is left before launch is practical: logos, photos and the Ask AI check.

| Visitor | Question in their head | Where the site answers it | Verdict |
| --- | --- | --- | --- |
| Marketing manager, mid-size company, R20,000+ budget | Are they credible enough to put in front of my boss? | Logo strip, Work page, Civitas award, Searchly partnership, company and VAT numbers in the footer | Pass once logos are in |
| Same | Will I be able to show results? | Funnel section, live dashboard, monthly report, measurement FAQ | Pass |
| Same | Can they do more than social posts? | Six service groups, studio, influencers, paid ads, e-commerce | Pass |
| Owner of a high-ticket business | Will this bring me customers, or just views? | "Views are nice. Customers pay the bills.", paid ads service, anonymous client result | Pass |
| Same | What will it really cost, ads included? | Starting prices, the ad spend note and "Larger partnerships are quoted after a strategy call" on the Pricing page | Pass |
| Same | I don't want to be on camera | Actors, presenters and influencers in How it works and the FAQ | Pass |
| Small business, R3,000 budget | Can I afford this? | "From R5,000" on Pricing, budget message on the form, projects and studio option | Pass: filtered politely, still offered projects |
| Anyone | Who else says they're good? | Two video testimonials, four written ones | Pass |
| Anyone | Are these numbers real? | Results band | Pass, helped by the logos and testimonials around it |
| Anyone | Still unsure | Ask AI block | Pass once the AI answers have been checked |

**Checks on the copy itself:**

- Prices match everywhere: R5,000 for content partnerships, R8,500 plus ad spend for growth partnerships, larger partnerships, projects and studio bookings quoted, all excluding VAT. The budget dropdown ranges are the only other place a figure such as 12,500 appears.
- "Customers" in headlines, "leads" in service and reporting copy.
- No video counts anywhere, so we never promise output a shoot can't deliver.
- AI appears only in the e-commerce service, the production process and one FAQ answer.
- The hero subheading is 22 words, short enough for a phone screen.
- No em dashes, en dashes or banned words in the copy above.

**Watch-outs for Mikal before launch:**

- The closing promise ("show you the first three pieces of content we would make") must happen on every strategy call.
- Run the Ask AI prompt in all five assistants before the block goes live.

## Details to check

Every gap in the brief is now filled. Mikal supplied most details; the ones below were filled in by Claude and are the ones to correct if they are wrong.

| Detail | What the brief now says |
| --- | --- |
| Studio hours | Monday to Friday, 08:00 to 17:00. Weekend shoots by booking |
| Postal code | Vorna Valley, Midrand, 1686 |
| Success Studios link | Points to the studio section of the Contact page until the Success Studios website is live |
| Studio hire pricing | Quoted on request until the Success Studios website is live |
| AI optimisation | Using AI tools to test product titles, images and ad versions, keeping the ones that sell best |
| Recommended minimum ad spend | R10,000 a month |
| Content ownership | The client owns the final edited content once each month is paid; we may show it in our portfolio unless asked not to |
| Testimonial attribution | "Marketing team, \[company\]". Add a person's name and role only if that person agreed to be named |
| Case study results where none was given | "Video clip" or "Before-and-after product images" |
| LinkedIn link | The public page https://www.linkedin.com/company/86438358/, not the admin dashboard link |
| Team photos | Supplied by Mz |
| Logos | Sourced by Claude Code from each brand's official site, press kit or Wikimedia Commons |

Still to do after launch: ask every happy client for a Google review, list Success Media on Clutch, DesignRush, GoodFirms and TechBehemoths, and run the Ask AI prompt in all five assistants each month.

## Sources

- [Searchly homepage, Ask AI section](https://searchly.co.za), the model for the Ask AI block
- [How the Send to AI menu was built, MarTech Zone](https://martech.zone/send-to-ai-menu/): which assistants accept a prompt in the link, and why Gemini needs the clipboard
- [Redesign under review](https://alphashaik.github.io/success-media-website/)
