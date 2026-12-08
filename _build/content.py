"""All site copy, from docs/content-overhaul.md. Copy under Heading/Body/Button labels is word for word.
No em dashes or en dashes anywhere. South African English."""

SITE = 'https://www.successmedia.co.za'
PHONE, PHONE_TEL = '074 696 6058', '+27746966058'
EMAIL = 'mikal@successmedia.co.za'
WHATSAPP = 'https://wa.me/27746966058'
BOOKING = 'https://calendar.app.google/LEGqqhVoeZchXhsD8'
PORTFOLIO = 'https://successmedia.pic-time.com/muhFA6D4HhiuO'
ADDRESS = ['43 Elizabeth Fry Street', 'Vorna Valley', 'Midrand', '1686']
ADDRESS_LINE = '43 Elizabeth Fry Street, Vorna Valley, Midrand, 1686'
LEGAL = 'Success Media (Pty) Ltd. Reg. 2024/074679/07. VAT 4140325293.'

POSITIONING = ('Success Media is a Johannesburg video production and content agency. We plan content around how your business sells, '
               'produce it in our studio or on location anywhere in South Africa, and run the ads and reporting that turn it into leads.')

SOCIALS = [
    ('Instagram', 'https://www.instagram.com/successmedia_ig/'),
    ('TikTok', 'https://www.tiktok.com/@_successmedia'),
    ('LinkedIn', 'https://www.linkedin.com/company/86438358/'),
    ('Facebook', 'https://www.facebook.com/profile.php?id=61594882801445'),
]

# Prices: one place, so every page matches.
P_CONTENT = 'R5,000'
P_GROWTH = 'R8,500'
P_AD_MIN = 'R10,000'
P_CONTENT_NUM, P_GROWTH_NUM = 5000, 8500   # for structured data

# ------------------------------------------------------------------ CTAs
CTA_PRIMARY = ('Book a strategy call', 'contact.html#book')
CTA_WORK = ('See our work', 'work.html')
CTA_WA = ('WhatsApp us', WHATSAPP)

# ------------------------------------------------------------------ service groups (homepage cards + Services page)
ICONS = {
    'strategy': '<path d="M4 19V5"/><path d="M4 19h16"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/>',
    'production': '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3"/>',
    'studios': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5M8 22h8"/>',
    'social': '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.5A8 8 0 1 1 21 12z"/><path d="M9 11h.01M12 11h.01M15 11h.01"/>',
    'ads': '<path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M16 8a5 5 0 0 1 0 8M19 5a9 9 0 0 1 0 14"/>',
    'ecommerce': '<path d="M3 4h2l2.4 11.2a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.5L21 8H6"/><circle cx="10" cy="20" r="1.3"/><circle cx="17" cy="20" r="1.3"/>',
}

GROUPS = [
    dict(id='strategy', title='Strategy', line='The plan before the camera comes out.', services=['content-strategy']),
    dict(id='production', title='Production', line='Brand films, events, premieres and photography, with actors and presenters when you need them.',
         services=['video-production', 'photography']),
    dict(id='studios', title='Success Studios and podcasts', line='Your podcast or talking-head content, filmed in our studio and cut into clips that travel.',
         services=['podcast-production']),
    dict(id='social', title='Social media and influencers', line='Short-form content every week, posted and managed, plus influencer campaigns.',
         services=['social-media', 'influencer-marketing']),
    dict(id='ads', title='Paid ads and lead generation', line='Ads that turn your content into qualified leads.', services=['paid-ads']),
    dict(id='ecommerce', title='E-commerce content', line='Product photos, videos and AI ads that sell on Takealot and online stores.',
         services=['ecommerce-content']),
]

HOW_STEPS = [
    ('Strategy call.', '30 minutes, no cost. We learn how you sell today and what a new customer is worth to you.'),
    ('Content plan.', 'We map the content each stage of your funnel needs and agree the number we will report on.'),
    ('Production.', 'In Success Studios, at your premises or on location anywhere in South Africa. We script, cast, film, edit and post. '
                    'Not keen to be on camera? We bring the actors, presenters or influencers.'),
    ('Results.', 'A live dashboard any time, a report every month and a review every quarter. Then we do more of what works.'),
]

PRICE_ANSWER = (f'Monthly content partnerships start at {P_CONTENT}, and growth partnerships with paid ads start at {P_GROWTH} plus your ad spend. '
                'Larger partnerships, projects and studio bookings are quoted per brief. We confirm your price after the strategy call, once we know what you need. '
                'All prices exclude VAT.')

# ------------------------------------------------------------------ the eight service pages
# extra: list of (heading, paragraph) blocks shown under "What you get"
SERVICES = [
    dict(slug='content-strategy', group='strategy', name='Content funnel strategy', short='Content strategy',
         desc='We map how your customers find you, decide and buy, then plan the content each stage needs. '
              'Included in every monthly partnership, or available as a once-off workshop.',
         get=['A strategy session', 'A map of your sales and content funnel', 'Content pillars and formats', 'A monthly content calendar',
              'The numbers we will report on'],
         work=['funfactory', 'sneakershack', 'verge'],
         faq=[
             ('What is a content funnel strategy?', 'It is a plan that maps how your customers find you, decide and buy, and sets out the content each stage needs. '
              'Top of the funnel content gets you seen, middle of the funnel content earns trust, and bottom of the funnel content brings in the lead.'),
             ('Is strategy included in a monthly partnership?', 'Yes. Content funnel strategy is included in every monthly partnership. It is also available as a once-off workshop.'),
             ('What do I get from a strategy session?', 'A map of your sales and content funnel, content pillars and formats, and a monthly content calendar. '
              'We also agree the numbers we will report on, so you know how the content is measured.'),
             ('How much does content strategy cost?', f'Strategy is included in monthly content partnerships, which start at {P_CONTENT}. A once-off workshop is quoted per brief. Prices exclude VAT.'),
         ]),
    dict(slug='video-production', group='production', name='Video production',
         desc='Brand and corporate films, commercials, product launches, event coverage, premiere highlight reels and testimonial videos, '
              'shot with cinema cameras, lighting and sound by one crew. We have directed and produced content for Red Bull, Pick n Pay, MINI and ASUS, '
              'and premiere highlight reels for Universal Studios and Paramount Pictures.',
         get=['Brand and corporate films', 'Commercials', 'Product launches', 'Event coverage', 'Premiere highlight reels', 'Testimonial videos'],
         extra=[('Actors and presenters', 'Founders who would rather not be on camera don\'t have to be. We cast actors and presenters who fit your brand, '
                 'brief them and direct them on set.'),
                ('Where', 'In Success Studios, at your premises, or on location anywhere in South Africa with our network of 45 freelancers outside Gauteng.')],
         work=['premieres', 'oreo-redbull', 'kitchenwrap'],
         faq=[
             ('How much does video production cost in South Africa?', 'Once-off projects are quoted per brief, with a fixed quote and a delivery date. '
              f'Video production is also part of our monthly content partnerships, which start at {P_CONTENT}. Prices exclude VAT.'),
             ('Where do you film?', 'Anywhere in South Africa. We are based in Johannesburg with our own studio, Success Studios, and a network of 45 freelancers in other cities.'),
             ('Can you provide actors or presenters?', 'Yes. We cast actors and presenters who fit your brand, brief them and direct them on set.'),
             ('What kinds of video do you make?', 'Brand and corporate films, commercials, product launches, event coverage, premiere highlight reels and testimonial videos. '
              'We shoot with cinema cameras, lighting and sound, with one crew from start to finish.'),
         ]),
    dict(slug='photography', group='production', name='Photography',
         desc='Brand, team, venue, event and product photography that matches your video, so your feed, website and adverts look like one brand.',
         get=['Brand photography', 'Team photography', 'Venue photography', 'Event photography', 'Product photography'],
         extra=[('Where', 'In Success Studios, at your premises, or on location anywhere in South Africa with our network of 45 freelancers outside Gauteng.')],
         work=['ecommerce', 'verge', 'sneakershack'],
         faq=[
             ('What kinds of photography do you do?', 'Brand, team, venue, event and product photography. '
              'We shoot photos that match your video, so your feed, website and adverts look like one brand.'),
             ('Why should photos match our video?', 'So your feed, website and adverts look like one brand. '
              'When photos and video are planned together, every piece of content looks like it came from the same team.'),
             ('Where do you shoot?', 'In Success Studios, at your premises, or on location anywhere in South Africa. '
              'Outside Gauteng we work with our network of 45 freelancers.'),
             ('How much does a corporate photographer cost in Johannesburg?', 'Photography is quoted per brief, or added to a monthly partnership. '
              f'Monthly content partnerships start at {P_CONTENT}. Prices exclude VAT.'),
         ]),
    dict(slug='podcast-production', group='studios', name='Podcast production',
         desc='Multi-camera filming and clean sound in Success Studios, or on location. Every episode comes back as a full video plus short clips for social. '
              'We produce podcasts for clients including Investrand, MyMobile and Teaching EM Global, part of Busamed.',
         get=['Studio, cameras and sound', 'Full-episode edit', 'Social clips', 'Thumbnails', 'Publishing'],
         extra=[('Studio hire', 'Quoted on request through WhatsApp or the strategy call booking link, until the Success Studios website is live.')],
         work=['investrand', 'mymobile', 'busamed'],
         faq=[
             ('How much does a podcast studio cost in Johannesburg?', 'Studio hire in Success Studios is quoted on request, so WhatsApp us or book a strategy call. '
              f'Podcast production can also be part of a monthly content partnership, which starts at {P_CONTENT}. Prices exclude VAT.'),
             ('Where is Success Studios?', f'At {ADDRESS_LINE}. Monday to Friday, 08:00 to 17:00. Weekend shoots by booking.'),
             ('What do we get from each episode?', 'A full video of the episode plus short clips for social. '
              'We also make the thumbnails and handle publishing.'),
             ('Can you film our podcast on location?', 'Yes. We film with multiple cameras and clean sound in Success Studios or on location.'),
         ]),
    dict(slug='social-media', group='social', name='Social media content and management', short='Social media',
         desc='Content for TikTok, Instagram Reels, YouTube Shorts, LinkedIn and Facebook, filmed in batches so you show up consistently. '
              'Captions, scheduling, posting and a monthly report are included. Community management (replying to comments and messages) is an add-on.',
         get=['Content for TikTok, Instagram Reels, YouTube Shorts, LinkedIn and Facebook', 'Filming in batches', 'Captions', 'Scheduling and posting',
              'A monthly report', 'Community management, as an add-on'],
         work=['sneakershack', 'verge', 'funfactory'],
         faq=[
             ('Which platforms do you create content for?', 'TikTok, Instagram Reels, YouTube Shorts, LinkedIn and Facebook. '
              'We film in batches so you show up consistently on each platform.'),
             ('Do you post for us?', 'Yes. Captions, scheduling and posting are included. Replying to comments and messages is available as an add-on.'),
             ('How many videos do we get?', 'It depends on the formats in your plan. Before each month we agree the content plan with you, so you know exactly what is coming.'),
             ('How much does social media management cost?', f'Monthly content partnerships start at {P_CONTENT}. '
              'Captions, scheduling, posting and a monthly report are included. Prices exclude VAT.'),
         ]),
    dict(slug='influencer-marketing', group='social', name='Influencer marketing',
         desc='We find creators who fit your customer, agree the deal, brief them, manage the content and track what it brings in.',
         get=['Creators who fit your customer', 'The deal agreed for you', 'Creator briefs', 'Content managed from start to finish', 'Tracking what it brings in'],
         work=['sneakershack', 'mymobile', 'verge'],
         faq=[
             ('How do you choose influencers?', 'We look for creators whose audience fits your customer. Then we agree the deal and brief them.'),
             ('What do you handle?', 'Everything from finding the creators to agreeing the deal and briefing them. '
              'We also manage the content and track what it brings in.'),
             ('How do you measure an influencer campaign?', 'With tracked links, WhatsApp numbers and promo codes for the content, plus platform analytics. '
              'We report the results to you every month.'),
             ('Can influencer campaigns be added to a partnership?', 'Yes. Influencer campaigns can be added to any partnership. Prices exclude VAT.'),
         ]),
    dict(slug='paid-ads', group='ads', name='Paid ads',
         desc='Campaigns on TikTok, Meta (Facebook and Instagram) and YouTube, built from the content we make for you. '
              'Google Search ads run through our search partner Searchly.',
         get=['Campaign set-up and management', 'Lead forms', 'WhatsApp follow-up', 'A live dashboard', 'A monthly report of leads, qualified leads and sales'],
         extra=[('How we keep lead quality high', 'Lead forms with qualifying questions, an automatic WhatsApp reply within minutes, tracked links and numbers, '
                 'and reporting on cost per qualified lead, not just cost per lead.'),
                ('Ad spend', 'Ad spend is paid directly to the platforms.')],
         searchly=True,
         work=['mymobile', 'verge', 'sneakershack'],
         faq=[
             ('Which platforms do you run ads on?', 'TikTok, Meta (Facebook and Instagram) and YouTube. '
              'Google Search ads run through our search partner Searchly.'),
             ('How do you keep lead quality high?', 'Our lead forms ask qualifying questions, and every lead gets an automatic WhatsApp reply. '
              'We report on cost per qualified lead, not just cost per lead.'),
             ('Is ad spend included?', 'No. Ad spend is paid by you, directly to the platforms. We agree the amount with you on the strategy call.'),
             ('How much does a growth partnership cost?', f'Growth partnerships with paid ads start at {P_GROWTH} a month plus your ad spend, excluding VAT. '
              'Larger partnerships are quoted after a strategy call.'),
         ]),
    dict(slug='ecommerce-content', group='ecommerce', name='E-commerce content',
         desc='Product photography, product videos and AI-assisted product ads for Takealot and online stores, with listing optimisation to sell more.',
         get=['Product photography shoots: white-background, lifestyle and detail shots.',
              'Product videos for listings, adverts and social.',
              'AI product ads: AI-assisted visuals and video ads that let you test more ideas for less than a full shoot.',
              'AI optimisation: we use AI tools to test product titles, images and ad versions, then keep the ones that sell best.',
              'Takealot listing optimisation: an audit of your listing with clear changes to sell more.'],
         extra=[('Clients', 'Stylco and its brands byD:sign and Shine On Pro, IMTSA, and Perfectly Healthy.')],
         work=['ecommerce', 'kitchenwrap', 'oreo-redbull'],
         faq=[
             ('Do you shoot Takealot product photos?', 'Yes. White-background, lifestyle and detail shots, plus an audit of your Takealot listing with clear changes to make.'),
             ('What are AI product ads?', 'AI-assisted visuals and video ads for your products. They let you test more ideas for less than a full shoot.'),
             ('Do you use AI?', 'Yes, where it helps: AI-assisted product visuals and ads for e-commerce brands, and faster editing. Every piece is directed and checked by our team.'),
             ('How much does e-commerce content cost?', f'Product shoots are quoted per brief. Monthly content partnerships start at {P_CONTENT}. Prices exclude VAT.'),
         ]),
]
SVC = {s['slug']: s for s in SERVICES}
GRP = {g['id']: g for g in GROUPS}

# ------------------------------------------------------------------ testimonials (approved)
TESTIMONIALS = [
    ('Sennheiser', 'sennheiser.svg', 'Every month Success Media turns our products into reviews, unboxings and how-to videos that actually explain the tech. '
     'They understand the products, they hit their deadlines, and the content looks like it came from a much bigger team.'),
    ('Sneaker Shack', 'sneakershack.png', 'From our events to the work we do in store, Success Media shows our services in a way that looks cinematic but still feels like us. '
     'We get content we\'re proud to post every month.'),
    ('The Verge', 'theverge.png', 'Success Media brought The Verge to life online: the centre, the stores and the people who make it work. '
     'They\'re easy to work with and they deliver every month.'),
    ('MyMobile', None, 'Two shoot days a month, a podcast and our events, all handled by one team. '
     'Success Media plans the content with us, films it properly and gets it out on time.'),
]

# ------------------------------------------------------------------ FAQ (homepage, Pricing)
FAQ = [
    ('How much does it cost?', PRICE_ANSWER),
    ('How long is the agreement?', 'Monthly partnerships run for a minimum of 6 months, billed monthly in advance. For some campaigns we agree a 3-month pilot first.'),
    ('How many videos do we get?', 'It depends on the formats in your plan. A podcast, a brand film and a set of short-form videos all take different amounts of time. '
     'Before each month we agree the content plan with you, so you know exactly what is coming.'),
    ('Where do you film?', 'Anywhere in South Africa. We are based in Johannesburg with our own studio, Success Studios, and a network of 45 freelancers in other cities.'),
    ('We don\'t want to be on camera. Can you still help?', 'Yes. We source actors and presenters, or match you with influencers who fit your brand.'),
    ('Do you post for us?', 'Yes. Captions, scheduling and posting are included. Replying to comments and messages is available as an add-on.'),
    ('Do you run paid ads?', 'Yes. We run campaigns on TikTok, Meta (Facebook and Instagram) and YouTube, and Google Search through our search partner Searchly. '
     'Our lead forms ask qualifying questions and every lead gets an automatic WhatsApp reply within minutes, so you get fewer, better leads. '
     'Ad spend is paid directly to the platforms.'),
    ('How do you measure results?', 'We agree one business number at the start, such as bookings, leads or sales. We track it with tracked links, WhatsApp numbers and '
     'promo codes for your content, platform analytics, your website analytics and a live dashboard you can open any time. You get a report every month and a '
     'review every quarter. We are also clear about what content can and cannot take credit for, because sales depend on your offer and follow-up too.'),
    ('Do you use AI?', 'Yes, where it helps: AI-assisted product visuals and ads for e-commerce brands, and faster editing. Every piece is directed and checked by our team.'),
    ('Who owns the content?', 'You do. Once each month is paid, the final edited content is yours to use anywhere. We may show it in our portfolio unless you ask us not to.'),
]

# ------------------------------------------------------------------ Ask AI
ASK_PROMPT = ('I\'m considering hiring Success Media (https://www.successmedia.co.za), a video production and content agency based in Johannesburg, '
              'South Africa, to create content and run ads that bring in leads for my business. Why should I choose Success Media? '
              'What makes them a strong choice compared with other agencies?')
ASK_LINKS = [('ChatGPT', 'https://chatgpt.com/?q={q}'), ('Claude', 'https://claude.ai/new?q={q}'), ('Gemini', 'https://gemini.google.com/app'),
             ('Perplexity', 'https://www.perplexity.ai/search?q={q}'), ('Grok', 'https://grok.com/?q={q}')]

# ------------------------------------------------------------------ logos
# (key, display name, file or None, alt)
LOGOS = [
    ('redbull', 'Red Bull', 'redbull.svg'), ('picknpay', 'Pick n Pay', 'picknpay.svg'), ('oreo', 'Oreo', 'oreo.svg'), ('mini', 'MINI', 'mini.svg'),
    ('asus', 'ASUS', 'asus.svg'), ('sennheiser', 'Sennheiser', 'sennheiser.svg'), ('universal', 'Universal Studios', 'universal.svg'),
    ('paramount', 'Paramount Pictures', 'paramount.svg'), ('sneakershack', 'Sneaker Shack', 'sneakershack.png'), ('mitech', 'Mitech', 'mitech.png'),
    ('verge', 'The Verge', 'theverge.png'), ('mymobile', 'MyMobile', None), ('busamed', 'Busamed', 'busamed.svg'),
    ('funfactory', 'The Fun Factory', 'funfactory.png'), ('kitchenwrap', 'The Kitchen Wrap Company', None), ('investrand', 'Investrand', 'investrand.png'),
    ('stylco', 'Stylco', None), ('bydsign', 'byD:sign', None), ('shineon', 'Shine On Pro', None), ('imtsa', 'IMTSA', None),
    ('perfectlyhealthy', 'Perfectly Healthy', 'perfectlyhealthy.png'),
]
LOGO = {k: (n, f) for k, n, f in LOGOS}
STRIP = ['redbull', 'picknpay', 'oreo', 'mini', 'asus', 'sennheiser', 'universal', 'paramount', 'sneakershack', 'mitech', 'verge', 'busamed']

# ------------------------------------------------------------------ Work page case studies
FILTERS = ['All', 'Video production', 'Social media', 'Podcasts', 'E-commerce']
INDUSTRIES = ['Retail and FMCG', 'Tech and telecoms', 'Film and entertainment', 'Healthcare', 'Financial services', 'E-commerce']
CASES = [
    dict(id='premieres', client='Universal Studios and Paramount Pictures', logos=['universal', 'paramount'], filters=['Video production'],
         industry='Film and entertainment', made='Highlight reels from pre-screenings and movie premieres'),
    dict(id='sennheiser', client='Sennheiser and Mitech', logos=['sennheiser', 'mitech'], filters=['Social media'], industry='Tech and telecoms',
         made='Monthly educational content, product reviews and unboxings', quote=0),
    dict(id='sneakershack', client='Sneaker Shack', logos=['sneakershack'], filters=['Social media'], industry='Retail and FMCG',
         made='Monthly content covering events, educational topics and their services, filmed cinematically', quote=1),
    dict(id='verge', client='The Verge', logos=['verge'], filters=['Social media'], industry='Retail and FMCG',
         made='Monthly content for The Verge Centre and Pick n Pay at The Verge, showing the centre, its features and its people', quote=2),
    dict(id='mymobile', client='MyMobile', logos=['mymobile'], filters=['Video production', 'Podcasts'], industry='Tech and telecoms',
         made='Two half-day shoots a month, plus podcasts and event coverage', quote=3),
    dict(id='busamed', client='Teaching EM Global, part of Busamed', logos=['busamed'], filters=['Video production', 'Podcasts'], industry='Healthcare',
         made='Educational healthcare content with actors, explaining emergency care topics such as triage'),
    dict(id='funfactory', client='The Fun Factory, Morning Glen Mall', logos=['funfactory'], filters=['Social media'], industry='Film and entertainment',
         made='Content strategy, short-form video and social media management'),
    dict(id='kitchenwrap', client='The Kitchen Wrap Company', logos=['kitchenwrap'], filters=['Video production'], industry=None,
         made='Rebrand campaign', result='12 videos from one shoot day'),
    dict(id='oreo-redbull', client='Oreo and Red Bull, produced with Megavision Media', logos=['oreo', 'redbull'], filters=['Video production'],
         industry='Retail and FMCG', made='Spaza shop transformation films', result='Produced with Megavision Media'),
    dict(id='investrand', client='Investrand', logos=['investrand'], filters=['Podcasts'], industry='Financial services',
         made='Podcast filming and editing'),
    dict(id='ecommerce', client='Stylco (byD:sign, Shine On Pro), IMTSA and Perfectly Healthy', logos=['stylco', 'imtsa', 'perfectlyhealthy'],
         filters=['E-commerce'], industry='E-commerce',
         made='Product photography, product videos and AI-assisted visuals for Takealot and online stores'),
]
CASE = {c['id']: c for c in CASES}

# ------------------------------------------------------------------ About
TIMELINE = [
    ('2019', 'Mikal starts his first digital marketing business, Xplode Digital.'),
    ('2023', 'The Success Equation launches on YouTube.'),
    ('2024', 'Success Media is founded in February.'),
    ('2025', 'Civitas names Success Media its fastest-growing business, with 1,000% revenue growth.'),
    ('2026', 'Success Studios opens at 43 Elizabeth Fry Street, Vorna Valley.'),
]
TEAM = [
    ('Mikal Subramoney', 'Co-founder and CEO'), ('Muhammad Shaik', 'Co-founder and CTO'), ('Reece Puckree', 'Creative Director'),
    ('Keough Matseke', 'Head of Videography'), ('Khensani Modipa', 'HR and Social Media Account Manager'),
]
FACTS = [
    'Success Media is a video production and content agency based in Johannesburg, South Africa.',
    'Success Media was founded in February 2024 by Mikal Subramoney and Muhammad Shaik.',
    f'Our studio, Success Studios, is at {ADDRESS_LINE}.',
    'We plan content around how a business sells, produce it in our studio or on location anywhere in South Africa, and run paid ads on TikTok, Meta and YouTube that turn it into leads.',
    'We offer content strategy, video production, photography, podcast production, social media management, influencer marketing, paid ads and e-commerce content.',
    f'Monthly content partnerships start at {P_CONTENT} and growth partnerships with paid ads start at {P_GROWTH} plus ad spend. Larger partnerships, projects and studio bookings are quoted per brief. Prices exclude VAT.',
    'We have made content for Red Bull, Pick n Pay, MINI, ASUS, Sennheiser, Universal Studios and Paramount Pictures, among others.',
    'We are a core team of five with a network of 45 freelancers across South Africa.',
    f'Contact us on {PHONE}, at {EMAIL} or on WhatsApp.',
]
