"""Builds the inner pages of the Success Media site (About, Services + 9 service pages, Pricing, Blog + 4 posts, 404).

Run from the site folder:   python3 _build/build.py
Content comes from the original successmedia.co.za pages. Packages, testimonials and FAQ are copied from index.html
so they always match the home page. GitHub Pages ignores this _build folder.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
e = html.escape

# ----------------------------------------------------------------------------------------------- helpers
def block(src, start_marker):
    """Return the element that starts at start_marker, up to its matching closing </div>."""
    i = src.index(start_marker); depth = 0; j = i
    for m in re.finditer(r'<(/?)div\b[^>]*>', src[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: j = i + m.end(); break
    return src[i:j]

def clean_home_block(s):
    s = s.replace(' ink-panel', '').replace('class="ink-panel"', '')
    s = re.sub(r'\s+id="(tTrack|tView|faq)"', '', s)
    return s

PKG_GRID = clean_home_block(block(INDEX, '<div class="pkg-grid">'))
FAQ_ITEMS = clean_home_block(block(INDEX, '<div class="reveal ink-panel" id="faq">'))
T_TRACK = clean_home_block(block(INDEX, '<div class="t-track" id="tTrack">'))

SOCIALS = [('TikTok', 'https://www.tiktok.com/@the_successequation'), ('YouTube', 'https://www.youtube.com/@The_SuccessEquation'),
           ('Instagram', 'https://www.instagram.com/the_successequation'), ('Facebook', 'https://www.facebook.com/thesuccessequationza')]

def head(title, desc, p):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Sora:wght@300;400;500;600;700;800&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{p}assets/site.css" />
</head>
<body>
<div class="aurora" aria-hidden="true"></div>'''

def nav(p, current):
    items = [('services', 'Services', 'services.html'), ('pricing', 'Packages', 'pricing.html'), ('about', 'About', 'about.html'),
             ('blog', 'Blog', 'blog.html'), ('contact', 'Contact', 'contact.html')]
    links = '\n'.join(f'    <a class="lnk{" is-current" if k == current else ""}" href="{p}{href}"{" aria-current=\"page\"" if k == current else ""}>{label}</a>' for k, label, href in items)
    drawer = '\n'.join(f'  <a href="{p}{href}">{label}</a>' for k, label, href in [('home', 'Home', 'index.html')] + items)
    return f'''<header class="site" id="header">
  <a href="{p}index.html" class="brand"><img src="{p}assets/logo.png" alt="Success Media home" /></a>
  <nav class="menu" aria-label="Main">
{links}
    <span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}contact.html">Get My Custom Quote <span class="arr" aria-hidden="true">↗</span></a></span>
    <button class="burger" id="burger" aria-label="Open menu"><i></i></button>
  </nav>
</header>
<div class="drawer" id="drawer">
  <button class="close" id="drawerClose">Close ✕</button>
{drawer}
</div>'''

def footer(p):
    svc_links = '\n'.join(f'          <li><a href="{p}services/{s["slug"]}.html">{e(s["title"])}</a></li>' for s in SERVICES[:6])
    soc = '\n'.join(f'          <li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in SOCIALS)
    return f'''<footer class="site">
  <div class="wrap">
    <div class="f-grid f-grid4">
      <div>
        <img src="{p}assets/logo.png" alt="Success Media" />
        <p>We provide one-stop solutions for all marketing needs; your bliss is just a click away.</p>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="{p}index.html">Home</a></li>
          <li><a href="{p}about.html">About us</a></li>
          <li><a href="{p}pricing.html">Packages</a></li>
          <li><a href="{p}blog.html">Blog</a></li>
          <li><a href="{p}contact.html">Contact us</a></li>
        </ul>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
{svc_links}
          <li><a href="{p}services.html">All services →</a></li>
        </ul>
      </div>
      <div>
        <h4>Follow</h4>
        <ul>
{soc}
        </ul>
      </div>
    </div>
    <div class="f-bottom"><span>© 2026 Success Media. All rights reserved.</span><a href="tel:+27746966058">074 696 6058</a></div>
  </div>
</footer>
<script src="{p}assets/site.js"></script>
<script type="module" src="{p}assets/fx.js"></script>
</body>
</html>
'''

def cta_band(p, title='Don\'t worry, we make marketing <span class="grad-text">easier for you!</span>',
             lead='We use creativity and video quality to help your business increase its following, engagement, ROI and sales!'):
    return f'''  <section class="cta band">
    <div class="wrap">
      <div class="eyebrow reveal" style="justify-content:center">Let's talk</div>
      <h2 class="reveal">{title}</h2>
      <p class="lead reveal">{lead}</p>
      <div class="cta-row reveal">
        <span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}contact.html" style="padding:18px 32px;font-size:16px">Get My Custom Quote <span class="arr" aria-hidden="true">↗</span></a></span>
        <a class="phone" href="tel:+27746966058"><small>Call us anytime</small><b>074 696 6058</b></a>
      </div>
    </div>
  </section>'''

def crumbs(p, trail):
    parts = [f'<a href="{p}index.html">Home</a>']
    for label, href in trail:
        parts.append('<span>/</span>')
        parts.append(f'<a href="{p}{href}">{e(label)}</a>' if href else f'<b>{e(label)}</b>')
    return '<nav class="crumbs reveal" aria-label="Breadcrumb">' + ''.join(parts) + '</nav>'

def write(rel, content):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(content); print('wrote', rel)

# ----------------------------------------------------------------------------------------------- content
# Each service: card text (Services page), headline + tagline, intro, feature blocks (title | subtitle | body), closing lines.
SERVICES = [
  dict(slug='content-creation', title='Content Creation', art='svc-camera.png',
    card="Whether it's a new product that needs a head-turning launch, an event to sell out or simply to grow your following and brand awareness...",
    h1='Content Creation and development', tag='We Want To Make Your Business Famous!',
    intro='Embark on a creative journey with our Concept Development services, where we not only bring your ideas to life but craft compelling visual stories that captivate your audience. From scriptwriting to innovative short-form videos, we are your partners in creating content that stands out.',
    features=[
      ('Scriptwriting', 'Crafting Narratives with Impact', 'The heart of any great video lies in its script. Our expert scriptwriters work closely with you to understand your message, objectives, and target audience. We craft scripts that not only convey your story effectively but also resonate emotionally with your viewers, ensuring a lasting impact.'),
      ('Storyboarding', 'Visualizing the Narrative', 'Before the camera starts rolling, we visualize your story through detailed storyboards. This essential step ensures that every shot is meticulously planned, aligning with the script and overall concept. Our storyboard artists bring your vision to life, providing a blueprint for seamless video production.'),
      ('Video Shooting', 'Capturing the Essence', 'Our experienced videographers bring professionalism and creativity to every shoot. Whether it’s a corporate video, promotional content, or social media clips, we use state-of-the-art equipment to capture visuals that align with your brand. From on-location shoots to studio setups, we ensure your story is visually compelling.'),
      ('Video Editing', 'Crafting Seamless Narratives', 'The magic happens in the editing room, where we transform raw footage into a polished masterpiece. Our video editing team pays attention to every detail, ensuring smooth transitions, impactful pacing, and a final product that aligns with your vision. We strive for perfection in every frame.'),
      ('Motion Graphics and Animation', 'Adding Visual Flair', 'Elevate your videos with dynamic motion graphics and animations. Our skilled designers integrate visually stunning elements that enhance engagement and convey complex information in an engaging manner. From subtle animations to eye-catching graphics, we add that extra layer of creativity to your visual content.'),
      ('Specialization in Short-Form Videos', 'Pioneering Social Media Growth', 'As the first in South Africa to specialize in short-form videos, we understand the power of concise and impactful content. Our team crafts videos tailored for social media platforms, leveraging trends and algorithms to ensure maximum reach and engagement. Stay ahead in the digital landscape with our expertise in creating short, attention-grabbing videos.'),
    ],
    cta='Ready to make your mark? Contact us today to explore how our Concept Development services can elevate your visual storytelling.',
    outro='Choose our Concept Development services to turn your ideas into visually compelling narratives. From script to screen, we are committed to delivering content that not only meets but exceeds your expectations.',
    related=['social-media-management', 'videography-photography', 'influencer-marketing']),
  dict(slug='influencer-marketing', title='Influencer Marketing', art='svc-influencer.png',
    card='Boost brand visibility effortlessly. Identify influencers, negotiate collaborations, manage relationships, and track campaigns seamlessly.',
    h1='Influencer Marketing', tag='Why Not Let The Leading Influencers In Your Niche Promote Your Brand?',
    intro='Join the influencer marketing revolution with our Influencer Collaborations services. We navigate the dynamic world of social media by not only connecting you with influencers but by also managing relationships, ensuring seamless collaborations, and providing detailed campaign tracking and reporting.',
    features=[
      ('Identifying and Reaching Out to Influencers', 'Strategic Partnerships', 'Unlock the potential of influencer marketing by partnering with the right individuals. Our team excels in identifying influencers whose audience aligns with your brand. We go beyond follower counts, focusing on relevance, engagement, and authenticity. By carefully curating influencers, we lay the foundation for impactful collaborations.'),
      ('Negotiating Collaborations', 'Maximizing Value', 'Effective collaboration begins with fair and strategic negotiations. Our experienced team engages in transparent discussions, ensuring that both parties derive value from the collaboration. From defining deliverables to establishing timelines, we negotiate terms that set the stage for successful partnerships.'),
      ('Managing Influencer Relationships', 'Nurturing Authentic Connections', 'Building lasting relationships with influencers is crucial for sustained success. We take a proactive approach to manage these relationships, ensuring clear communication, providing necessary support, and fostering an environment where influencers feel valued. Our goal is to cultivate authentic connections that extend beyond individual campaigns.'),
      ('Campaign Tracking and Reporting', 'Measuring Impact', 'Every collaboration should be backed by measurable results. Our comprehensive tracking and reporting system provide insights into the performance of each influencer campaign. From reach and engagement metrics to conversion data, we offer detailed reports that not only showcase the success of the collaboration but also inform future strategies.'),
    ],
    cta='Ready to amplify your brand through influencers? Contact us today to explore how our Influencer Collaborations services can strategically position your brand in the online sphere.',
    outro='Choose our Influencer Collaborations services to harness the power of authentic connections and elevate your brand in the digital landscape. We understand that successful influencer marketing goes beyond transactions; it’s about building relationships that resonate with your target audience.',
    related=['branding', 'podcast-production', 'event-coverage']),
  dict(slug='social-media-management', title='Social Media', art='svc-social.png',
    card="Benefit from consistent posting, strategic content planning, and active community engagement. Optimize your brand's online impact.",
    h1='Social Media Management', tag='You Have Better Things To Worry About Than Posting On Your Social Media… Let Us Handle That While You Take Care Of Other Things…',
    intro='Welcome to our Social Media Management services, where we don’t just manage your social presence – we curate an online narrative that resonates with your audience. From strategic planning to community engagement, we are your partners in creating a dynamic and impactful social media presence.',
    features=[
      ('Regular Posting Schedules', 'Consistency That Counts', 'Stay top-of-mind with our Regular Posting Schedules. We understand the importance of consistency in the ever-evolving world of social media. Our team ensures that your content reaches your audience regularly, maintaining a steady flow of engaging posts that reflect your brand’s personality and values.'),
      ('Content Calendar Creation', 'Planning for Success', 'Every great social media strategy starts with a well-crafted Content Calendar. We meticulously plan and organize your content, aligning it with your marketing goals, seasonal trends, and relevant events. Our content calendars are your roadmap to a cohesive and purposeful social media presence.'),
      ('Social Media Strategy Development', 'Charting Your Success', 'Leverage the power of a robust Social Media Strategy tailored to your brand. We begin by understanding your business objectives, target audience, and industry landscape. Our strategy development encompasses content themes, posting schedules, and engagement tactics, ensuring a comprehensive approach that aligns with your overall marketing goals.'),
      ('Community Engagement', 'Fostering Meaningful Connections', 'Social media is not just about broadcasting – it’s about building a community. Our Community Engagement services focus on creating meaningful connections with your audience. From responding to comments and messages to actively participating in relevant conversations, we foster a sense of community around your brand.'),
    ],
    cta='Ready to transform your social media presence? Contact us today to explore how our Social Media Management services can amplify your brand in the digital landscape.',
    outro='Choose our Social Media Management services to turn your social channels into dynamic hubs of engagement and growth. We understand that each platform has its nuances, and our team is equipped to navigate them to maximize your online impact.',
    related=['videography-photography', 'website-development', 'customised-packages']),
  dict(slug='branding', title='Branding', art='svc-social.png',
    card='Take your brand to another level with our services: logo design, brand identity development, strategic consulting, and creation of brand guidelines.',
    h1='Branding services', tag='A Complete Overhaul For The Look and Feel Of Your Company!',
    intro='Welcome to our comprehensive Branding Services, where we craft not just logos but powerful brand identities that resonate with your audience. Our expert team is committed to enhancing your brand’s presence through strategic consulting and precise guidelines.',
    features=[
      ('Logo Design', 'Crafting Your Visual Identity', 'In the vast digital landscape, a compelling logo is your brand’s visual ambassador. Our designers blend creativity with strategy, ensuring your logo is not just visually appealing but also communicates your brand’s essence. We create timeless logos that leave a lasting impression on your audience.'),
      ('Brand Identity Development', 'Beyond the Logo', 'Building a brand is more than just designing a logo; it’s about creating a cohesive identity. Our Brand Identity Development services delve deep into understanding your values, mission, and target audience. We curate a consistent and memorable identity that extends across all touchpoints, establishing a strong and recognizable brand.'),
      ('Brand Strategy Consulting', 'Navigating Your Market', 'Crafting a successful brand involves a strategic approach. Our consultants collaborate with you to understand your business objectives, competition, and market trends. Through in-depth analysis, we develop a customized brand strategy that positions your brand uniquely, ensuring a competitive edge in your industry.'),
      ('Brand Guidelines Creation', 'Ensuring Consistency', 'Consistency is key to a strong brand presence. Our Brand Guidelines Creation service provides you with a comprehensive document that outlines the rules for using your brand elements cohesively. From color codes to typography, these guidelines ensure that every interaction with your brand maintains a unified and professional appearance.'),
    ],
    cta='Unlock the potential of your brand with our holistic Branding Services. Contact us today to embark on a journey of visual distinction and strategic impact.',
    outro='By choosing our Branding Services, you’re not just investing in design; you’re investing in a strategic process that elevates your brand, captivates your audience, and sets you apart in the market.',
    related=['content-creation', 'influencer-marketing', 'social-media-management']),
  dict(slug='podcast-production', title='Podcast Production', art='svc-podcast.png',
    card='From conceptualization to distribution, we offer podcast production services, including recording, editing, and custom cover design.',
    h1='Podcast Production', tag='Let’s Take Your Discussions To The World…',
    intro='Embark on a seamless podcasting journey with our comprehensive Podcast Production services. From conceptualization to distribution, we handle every aspect, ensuring your message is not just heard but resonates with your audience.',
    features=[
      ('Conceptualization and Planning', 'Shaping Your Narrative', 'Crafting a captivating podcast starts with a strong concept. Our team collaborates with you to understand your objectives, target audience, and key messages. We then develop a strategic plan, outlining episode topics, formats, and the overall narrative structure. This ensures that your podcast remains engaging and aligns with your brand or content goals.'),
      ('Recording and Editing', 'Polishing Your Story', 'Quality matters in the world of podcasts. Our professional recording and editing services guarantee a polished and professional sound. From eliminating background noise to enhancing audio quality, we meticulously edit each episode, ensuring that your content is not only informative but also enjoyable for your listeners.'),
      ('Distribution to Podcast Platforms', 'Amplifying Your Reach', 'We don’t just stop at recording – we ensure your podcast reaches a global audience. Our team handles the distribution process, submitting your episodes to popular podcast platforms such as Apple Podcasts, Spotify, and Google Podcasts. This broadens your reach and ensures that your message reaches listeners wherever they prefer to tune in.'),
      ('Podcast Cover Design', 'Making a Visual Impact', 'An eye-catching podcast cover is your first impression on potential listeners. Our design team creates visually appealing and brand-aligned podcast covers that stand out in crowded directories. We understand the importance of visual impact in attracting new subscribers and ensure that your podcast cover reflects the essence of your content.'),
    ],
    cta='Ready to amplify your voice? Contact us today to start your podcasting adventure with confidence and professionalism.',
    outro='Choose our Podcast Production services to turn your ideas into high-quality, engaging content. From planning to distribution, we’ve got your podcasting journey covered, ensuring you make a lasting impact in the auditory landscape.',
    related=['videography-photography', 'website-development', 'customised-packages']),
  dict(slug='event-coverage', title='Event Coverage', art='svc-camera.png',
    card='Capture corporate events, product launches, interviews, and behind-the-scenes moments with our comprehensive event coverage services.',
    h1='Event Coverage', tag='We Take Your Event To New Levels…',
    intro='Step into the spotlight with our Event Coverage services that go beyond traditional photography and videography. We transform your events into unforgettable experiences, offering a range of services designed to capture every moment and highlight the essence of your occasion.',
    features=[
      ('Corporate Events', 'Visual Excellence in Every Frame', 'Elevate your corporate events with our expert photography and videography services. We seamlessly blend into your corporate environment, capturing the atmosphere, key moments, and the essence of your brand. Additionally, our live streaming services ensure that your event reaches a wider audience, breaking geographical barriers and fostering engagement.'),
      ('Product Launches', 'Unveiling Your Success', 'Make a grand entrance into the market with our specialized coverage for product launches. We focus on creating visually compelling content that showcases your product from every angle. Our team ensures that the excitement of your launch is not only felt in the room but also resonates with your online audience through strategic coverage and storytelling.'),
      ('Interviews and Panel Discussions', 'Conversations That Matter', 'Capture the insights, discussions, and thought leadership of your interviews and panel discussions. Our team is skilled at capturing the essence of these moments, ensuring that the valuable content generated during these sessions is preserved in high-quality videos. Whether it’s a one-on-one interview or a dynamic panel discussion, we bring your conversations to life.'),
      ('Behind-the-Scenes Coverage', 'Unveiling the Magic', 'Let your audience peek behind the curtain with our behind-the-scenes coverage. From the meticulous preparation to the candid moments backstage, we ensure that the unseen aspects of your event are brought to light. This not only adds a personal touch to your brand but also creates a connection with your audience.'),
    ],
    cta='Ready to immortalize your moments? Contact us today to discuss how our Event Coverage services can add value to your next event.',
    outro='Choose our Event Coverage services to transform your occasions into lasting memories. We understand the importance of visual storytelling, and our team is dedicated to capturing the spirit of your event with precision and creativity.',
    related=['videography-photography', 'website-development', 'customised-packages']),
  dict(slug='videography-photography', title='Videography / Photography', art='svc-camera.png',
    card='Our expert product capture, event coverage, and service videography ensure a dynamic, quality representation of your brand and its moments.',
    h1='Videography / Photography', tag='Our Cameras Are Better Than Yours… So Let Us Take The Pics!',
    intro='Experience the art of visual storytelling with our comprehensive Videography/Photography Services. From capturing the essence of your products to documenting the journey of your business, we specialize in creating stunning visuals that leave a lasting impression.',
    features=[
      ('Product Photography / Videography', 'Showcasing Your Excellence', 'Elevate your product presentation with our expert product photography and videography services. We meticulously capture the details, features, and uniqueness of your products, ensuring that they shine in every frame. Our visuals not only showcase your offerings but also create a compelling narrative that resonates with your audience.'),
      ('Ad Creation', 'Compelling Visual Campaigns', 'Make a statement in the digital landscape with our Ad Creation services. We conceptualize and produce visually striking advertisements that captivate your audience. From engaging storytelling to dynamic visuals, our ads are designed to leave a lasting impact and drive meaningful engagement with your brand.'),
      ('Short-Video Creation', 'Impactful Moments in Seconds', 'Harness the power of short-form content with our Short-Video Creation services. We specialize in crafting concise yet impactful videos tailored for social media platforms. Whether it’s showcasing a product, sharing a quick message, or participating in trending challenges, our short videos are designed for maximum engagement.'),
      ('A Documentary about the Story of the Business', 'Your Journey Unveiled', 'Bring your brand story to life with a captivating documentary. We delve into the heart of your business, capturing the milestones, challenges, and unique aspects that define your journey. Our documentary services go beyond the surface, creating a narrative that connects with your audience on a personal level.'),
      ('Corporate Event Coverage', 'Memorable Moments, Professional Execution', 'Entrust us with capturing the essence of your corporate events. From conferences to product launches, our skilled team ensures seamless coverage. We document key moments, interactions, and the overall atmosphere, delivering visuals that reflect the professionalism and vibrancy of your corporate gatherings.'),
      ('Headshots and Portraits', 'Personalized Professionalism', 'Showcase the human side of your business with our Headshots and Portraits services. We specialize in capturing professional and approachable images that reflect the personality and ethos of individuals within your organization. These images are perfect for websites, social media profiles, and promotional materials.'),
      ('Location Shoots', 'Bringing Your Vision to Life', 'Whether it’s a scenic outdoor setting or an iconic indoor location, our team excels in capturing the essence of any environment. Our Location Shoots service is tailored to your vision, ensuring that the backdrop complements and enhances the story you want to tell.'),
    ],
    cta='Visual excellence awaits — discover the power of our services to elevate your brand’s presence.',
    outro='Choose our Videography/Photography Services for a visual journey that transcends expectations. Contact us today, and let’s bring your brand to life through captivating visuals.',
    related=['branding', 'podcast-production', 'event-coverage']),
  dict(slug='website-development', title='Website Development', art='svc-web.png',
    card='From strategic planning and responsive design to e-commerce functionality, we create tailored solutions that optimise your footprint.',
    h1='Website Development', tag='Best Websites In Town!',
    intro='Step into the online realm with our comprehensive Website Development services. We take pride in crafting visually appealing, functional, and SEO-optimized websites tailored to meet your specific needs.',
    features=[
      ('Full Design, Development, and Publication', 'From Concept to Clicks', 'Our end-to-end approach ensures a seamless journey from conceptualization to a live, fully functional website. We begin with a thorough understanding of your brand and objectives, creating a design that not only captures your essence but also provides an intuitive user experience. Our development team brings the design to life, and once approved, we handle the publication process, ensuring your website is ready to make an impact.'),
      ('Hosting', 'Reliable Spaces for Your Digital Home', 'Trust us to provide reliable hosting services that keep your website accessible and responsive. Our hosting solutions are tailored to the specific requirements of your website, ensuring optimal performance, security, and scalability. Rest easy knowing that your digital home is in capable hands.'),
      ('Informative + E-commerce Sites', 'Versatility at Your Fingertips', 'Whether you’re sharing valuable information or selling products online, our Website Development services cater to both informative and e-commerce needs. We specialize in creating user-friendly interfaces that facilitate seamless navigation for information seekers or online shoppers. Our e-commerce solutions are designed to enhance the online shopping experience, driving conversions and customer satisfaction.'),
      ('Professional and SEO-Optimized Sites', 'Visibility that Matters', 'Make a strong online impression with our Professional and SEO-Optimized Sites. Our designs exude professionalism, instilling confidence in your visitors. Additionally, our SEO experts ensure that your website is optimized for search engines, improving its visibility and ranking. From keyword optimization to site structure, we implement strategies that drive organic traffic and enhance your online presence.'),
    ],
    cta='Ready to establish your digital footprint? Contact us today to discuss how our Website Development services can elevate your online presence.',
    outro='Choose our Website Development services to embark on a digital journey that aligns with your brand identity, engages your audience, and drives tangible results.',
    related=['content-creation', 'influencer-marketing', 'social-media-management']),
  dict(slug='customised-packages', title='Customised Packages', art='svc-custom.png',
    card='Tailored services to fit your needs, flexible pricing, and scalable solutions for businesses of all sizes. Our skilled team can handle a wide range of tasks for your company.',
    h1='Customised Packages', tag='One Size Does Not Fit All…',
    intro='Welcome to our Customized Packages, where we understand that every client is unique, and one size does not fit all. Our tailored services, flexible pricing options, and scalable solutions are designed to meet your specific needs, ensuring a personalized and effective partnership.',
    features=[
      ('Tailored Services Based on Client Needs', 'Your Vision, Our Blueprint', 'We take the time to understand your goals, challenges, and aspirations. Our approach involves collaborating closely with you to identify the specific services and solutions that align with your vision. No cookie-cutter solutions here – just a personalized blueprint crafted to address your unique requirements.'),
      ('Flexible Pricing Options', 'Budgets That Work for You', 'Recognizing that budgets vary, we offer flexible pricing options to accommodate your financial parameters. Our goal is to provide high-quality services without compromising on value. Whether you’re a startup, a growing business, or an established enterprise, our flexible pricing ensures that you receive the best possible solutions within your budget constraints.'),
      ('Scalable Solutions for Businesses of All Sizes', 'Growing with You', 'Business needs evolve, and our solutions are designed to grow with you. Our scalable offerings cater to businesses of all sizes, adapting to the changing demands of your industry and audience. Whether you’re a small startup looking to expand or a large enterprise seeking enhanced services, our solutions scale seamlessly to meet your evolving requirements.'),
    ],
    cta='Ready to experience personalized excellence? Contact us today to explore how our Customized Packages can elevate your business to new heights.',
    outro='Choose our Customized Packages for a partnership that is as unique as your business. We believe in crafting solutions that not only meet but exceed your expectations, ensuring a collaborative and successful journey together.',
    related=['content-creation', 'influencer-marketing', 'social-media-management']),
]
SVC = {s['slug']: s for s in SERVICES}

POSTS = [
  dict(slug='how-professional-photography-enhances-your-online-presence', date='2024-01-21', nice='21 January 2024', tag='Photography',
    title='How Professional Photography Enhances Your Online Presence',
    glyph='<path d="M3 8h3l2-3h8l2 3h3v11H3z"/><circle cx="12" cy="13" r="4"/>', c=('20%', '75%', '80%', '25%'),
    intro='In the digital era, first impressions matter more than ever, and professional photography plays a crucial role in shaping how your audience perceives your brand. This blog post explores the impact of professional photography on your online presence and provides insights into how investing in high-quality visuals can significantly boost your SEO.',
    points=[
      ('The Visual Appeal of Professional Photography', 'Professional photographs are crafted with expertise, capturing the essence of your brand in a visually appealing manner. Explore the significance of visual aesthetics in creating a positive and memorable impression on your website visitors.'),
      ('Building Trust through Visual Credibility', 'High-quality visuals convey a sense of professionalism and credibility. Delve into how professional photography builds trust with your audience, influencing their perception of your brand and encouraging prolonged engagement on your website.'),
      ('Image Optimization for SEO', 'Uncover the SEO benefits of optimizing your images. From using descriptive filenames to incorporating alt text and captions, learn how proper image optimization can enhance your website’s visibility on search engines and attract organic traffic.'),
      ('Showcasing Products and Services', 'Professional photography is especially impactful when showcasing products and services. Explore how stunning visuals can highlight the unique features of your offerings, influencing purchasing decisions and contributing to a positive user experience.'),
      ('Visual Consistency Across Platforms', 'Consistency in visual branding is key. Discuss the importance of maintaining a cohesive visual identity across your website, social media, and other online platforms, reinforcing brand recognition and trust among your audience and search engines.'),
      ('Local SEO and Geotagging Images', 'If your business operates locally, explore the role of geotagging in professional photography. Learn how adding location data to your images can enhance your local SEO, making your business more discoverable to users in specific geographic areas.'),
      ('Image-Based Storytelling', 'Visual storytelling has the power to convey narratives that resonate with your audience. Discuss how professional photography can be leveraged to tell a compelling brand story, creating an emotional connection and leaving a lasting impact on visitors.'),
      ('Social Media Engagement with Visual Content', 'Dive into the impact of professional photography on social media engagement. Explore how visually striking images can increase shares, likes, and comments, amplifying your brand’s reach and generating signals that positively influence SEO.'),
      ('Incorporating Professional Headshots', 'Introduce the importance of professional headshots for personalizing your brand. Discuss how authentic and professional staff portraits contribute to a humanized online presence, fostering connections with your audience and enhancing brand trust.'),
      ('Case Studies: Before and After Photography', 'Share before-and-after examples showcasing the transformative power of professional photography. Highlight instances where businesses improved their online presence and SEO by investing in high-quality visuals, providing tangible evidence of the impact.'),
    ],
    outro='Professional photography is more than just visually pleasing; it’s a strategic investment in your brand’s online presence and SEO. By understanding the multifaceted benefits of stunning visuals, you can elevate your website, build trust with your audience, and position your brand for success in the competitive digital landscape. Optimize your images for search engines, tell your brand story through visuals, and watch as your online presence flourishes with the help of professional photography.'),
  dict(slug='web-development-trends-in-2024', date='2024-01-14', nice='14 January 2024', tag='Web development',
    title='Web Development Trends in 2024: What to Expect for Your SEO Strategy',
    glyph='<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 8h18M9 13l-2 2 2 2M15 13l2 2-2 2"/>', c=('75%', '70%', '25%', '30%'),
    intro='As technology continues to evolve, staying abreast of the latest web development trends is crucial for maintaining a competitive online presence. In this blog post, we explore the anticipated web development trends in 2024 and how aligning your website with these advancements can positively impact your SEO strategy.',
    points=[
      ('Embracing Progressive Web Apps (PWAs)', 'Dive into the benefits of Progressive Web Apps and their potential impact on user experience and SEO. Discuss how PWAs offer faster load times, enhanced offline functionality, and improved engagement, contributing to a positive signal for search engine rankings.'),
      ('User-Centric Design and Core Web Vitals', 'Explore the importance of user-centric design principles and the role of Core Web Vitals in web development. Learn how optimizing for factors like page speed, mobile-friendliness, and visual stability can enhance user experience and positively influence SEO rankings.'),
      ('Voice Search Optimization', 'With the rise of voice-activated devices, discuss the significance of optimizing your website for voice search. Explore how implementing voice-friendly elements and natural language processing can improve your site’s visibility in voice search results, a growing trend in search behavior.'),
      ('Mobile-First Indexing and Responsiveness', 'Uncover the impact of Google’s mobile-first indexing on SEO. Discuss the importance of responsive design in ensuring that your website provides a seamless user experience across various devices, contributing to higher search engine rankings.'),
      ('Artificial Intelligence (AI) Integration', 'Delve into the ways AI is revolutionizing web development. Discuss the potential applications of AI, such as personalized user experiences, chatbots, and content optimization, and how these innovations can positively impact user engagement and SEO.'),
      ('Enhanced Security with HTTPS', 'Discuss the SEO benefits of prioritizing website security. Explore how migrating to HTTPS not only safeguards user data but also serves as a ranking factor for search engines, contributing to a more secure online environment.'),
      ('Single Page Applications (SPAs)', 'Explore the rising popularity of Single Page Applications and their impact on user engagement. Discuss how SPAs, with their seamless and interactive user interfaces, contribute to a positive user experience, potentially boosting your SEO rankings.'),
      ('Schema Markup for Rich Snippets', 'Introduce the concept of Schema markup and its role in securing rich snippets in search results. Explore how implementing structured data can enhance the visibility of your content on search engine results pages (SERPs), attracting more clicks and improving SEO.'),
      ('Augmented Reality (AR) and Virtual Reality (VR)', 'Investigate the potential of AR and VR in web development and user engagement. Discuss how integrating immersive experiences into your website can set your brand apart and create shareable content, positively impacting SEO through increased visibility and interaction.'),
      ('Video Content Optimization', 'Explore the optimization of video content within web development. Discuss techniques for improving video load times, implementing video transcripts, and optimizing video metadata to enhance both user experience and SEO.'),
    ],
    outro='Staying ahead of web development trends is essential for maintaining a competitive edge in the digital landscape. By incorporating these anticipated trends into your website strategy, you not only provide a cutting-edge user experience but also position your site favorably in search engine rankings. Adaptability to emerging technologies is key, and by understanding and implementing these trends, your website can thrive in the ever-evolving world of web development and SEO.'),
  dict(slug='10-creative-ideas-for-engaging-short-form-videos', date='2024-01-07', nice='7 January 2024', tag='Short-form video',
    title='10 Creative Ideas for Engaging Short-Form Videos',
    glyph='<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 9l4 3-4 3z"/>', c=('30%', '30%', '70%', '75%'),
    intro='Short-form videos have become a cornerstone of effective online marketing, capturing the attention of audiences across various platforms. In this blog post, we explore 10 creative ideas to produce engaging short-form videos that not only resonate with your target audience but also contribute to boosting your SEO rankings.',
    points=[
      ('Behind-the-Scenes Sneak Peeks', 'Take your audience behind the curtains of your business. Whether it’s showcasing the making of a product, introducing your team, or providing glimpses of your workspace, behind-the-scenes content humanizes your brand and encourages viewer engagement.'),
      ('How-To Tutorials and Quick Tips', 'Create short and informative tutorials relevant to your industry. Whether it’s a DIY project, a quick cooking tip, or a life hack, providing value through how-to videos not only establishes your expertise but also encourages shares and engagement.'),
      ('Customer Testimonials in Bite-Sized Format', 'Turn customer testimonials into engaging short videos. Share success stories, positive feedback, or testimonials in a concise format. These authentic endorsements not only build trust but also contribute positively to your brand’s reputation and SEO.'),
      ('Product Showcases and Demos', 'Showcase your products or services in action. Highlight key features, demonstrate functionality, and emphasize what sets your offerings apart. Engaging product videos can lead to higher conversion rates and increased visibility on search engines.'),
      ('Creative Storytelling with Animations', 'Use animations to tell your brand story or convey complex concepts. Animated short-form videos are visually appealing and can effectively communicate messages in a memorable way, contributing to increased user engagement and sharing.'),
      ('Challenges and User-Generated Content', 'Create challenges or encourage user-generated content. Invite your audience to participate in fun challenges related to your brand. User-generated content not only fosters a sense of community but also generates organic visibility and interaction.'),
      ('Event Highlights and Recap', 'Capture the essence of events or milestones in short video snippets. Whether it’s a product launch, company anniversary, or community event, sharing event highlights adds a dynamic touch to your content and encourages social sharing.'),
      ('Quick Interviews and Q&A Sessions', 'Conduct brief interviews or Q&A sessions with team members, industry experts, or influencers. Short-form interview videos provide valuable insights, showcase expertise, and contribute to a diverse content strategy that appeals to both audiences and search engines.'),
      ('Trend-Related Content', 'Stay current with industry trends and pop culture. Create short videos that tap into trending topics, challenges, or memes relevant to your audience. Trend-related content has the potential to go viral and significantly boost your online visibility.'),
      ('Interactive Polls and Surveys', 'Engage your audience with interactive content. Create short polls, surveys, or quizzes to encourage participation. Interactive videos not only enhance user engagement but also provide valuable data for refining your marketing strategy.'),
    ],
    outro='By incorporating these 10 creative ideas into your short-form video content strategy, you not only keep your audience entertained but also enhance your SEO efforts. Remember to optimize video titles, descriptions, and captions with relevant keywords to maximize the discoverability of your content. Embrace creativity, stay authentic, and let your short-form videos become a powerful tool in elevating your brand’s online presence.'),
  dict(slug='the-power-of-short-form-videos-in-online-marketing-a-guide-to-boosting-your-seo', date='2024-01-01', nice='1 January 2024', tag='Marketing',
    title='The Power of Short-Form Videos in Online Marketing: A Guide to Boosting Your SEO',
    glyph='<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>', c=('70%', '30%', '30%', '70%'),
    intro='In the dynamic landscape of online marketing, businesses are constantly seeking innovative ways to capture the attention of their target audience. One such powerful tool that has emerged to the forefront is short-form videos. In this blog post, we will delve into the significance of short-form videos in online marketing and how leveraging this engaging content can positively impact your SEO efforts.',
    points=[
      ('Understanding the Appeal of Short-Form Videos', 'Short-form videos, typically lasting a few seconds to a few minutes, have gained immense popularity due to their snackable and easily digestible nature. Users prefer content that can be consumed quickly, making short videos a perfect fit for today’s fast-paced online environment.'),
      ('Increased User Engagement', 'Google’s algorithms prioritize user engagement, and short-form videos excel in holding viewer attention. The higher the engagement on your website, the more favorable it is for your SEO ranking. Explore creative ways to make your short videos not only informative but also entertaining to keep your audience captivated.'),
      ('Mobile Optimization for SEO', 'With the majority of online users accessing content through mobile devices, short-form videos are inherently mobile-friendly. Google values mobile optimization, and incorporating visually appealing videos can enhance the overall mobile experience, contributing positively to your SEO.'),
      ('Social Media Integration', 'Short-form videos are highly shareable on social media platforms, contributing to increased brand visibility. When users share your content across social networks, it sends positive signals to search engines, indicating the relevance and popularity of your content, thereby boosting your SEO ranking.'),
      ('Harnessing the Power of Visual Content', 'Visual content, including short-form videos, is known to resonate more effectively with audiences. Integrating visually appealing videos on your website not only enhances user experience but also signals to search engines that your content is diverse and engaging, which can positively impact your SEO.'),
      ('Keyword Optimization in Video Descriptions', 'Don’t overlook the importance of optimizing video descriptions with relevant keywords. Craft concise and compelling descriptions that not only inform viewers about the video content but also incorporate key terms relevant to your business. This practice enhances the discoverability of your videos through search engines.'),
    ],
    outro='Incorporating short-form videos into your online marketing strategy is not just about staying trendy; it’s a strategic move to improve your SEO and overall digital presence. By understanding the appeal of short-form videos, increasing user engagement, optimizing for mobile, integrating with social media, harnessing the power of visual content, and incorporating keyword optimization, you can leverage the power of short-form videos to boost your SEO and connect with your audience in a meaningful way. Stay ahead in the digital game by embracing the dynamic world of short-form video marketing.'),
]

def cover(post, big=False):
    c1x, c1y, c2x, c2y = post['c']
    return (f'<div class="cover{" article-cover" if big else ""}" style="--c1x:{c1x};--c1y:{c1y};--c2x:{c2x};--c2y:{c2y}" aria-hidden="true">'
            f'<span class="glyph"><svg viewBox="0 0 24 24">{post["glyph"]}</svg></span><span class="tag">{e(post["tag"])}</span></div>')

def svc_card(s, p, light=True):
    return f'''        <a class="svc tilt reveal" href="{p}services/{s['slug']}.html" data-cursor="Explore">
          <div class="art"><img src="{p}assets/img/{s['art']}" alt="" loading="lazy" /></div>
          <span class="go" aria-hidden="true">→</span>
          <h3>{e(s['title'])}</h3>
          <p>{e(s['card'])}</p>
        </a>'''

# ----------------------------------------------------------------------------------------------- pages
def page_services():
    p = ''
    cards = '\n'.join(svc_card(s, p) for s in SERVICES)
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap hero-row">
      <div>
        {crumbs(p, [('Services', None)])}
        <div class="eyebrow reveal">Services</div>
        <h1 class="reveal">This is everything we're <span class="grad-text">good at…</span></h1>
        <p class="lead reveal">From the first idea to the final post, we create, publish and grow content that gets your brand noticed — and remembered.</p>
        <div class="hero-ctas2 reveal"><span class="magnetic" data-magnetic><a class="btn btn-gold" href="contact.html">Get My Custom Quote <span class="arr" aria-hidden="true">↗</span></a></span><a class="btn btn-ghost" href="pricing.html">See packages</a></div>
      </div>
      <div class="art reveal"><img src="assets/img/svc-camera.png" alt="" /></div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="s-head">
        <div class="reveal"><div class="eyebrow">What we do</div><h2 class="title">Nine ways we grow <span class="grad-text">your brand.</span></h2></div>
        <p class="lead reveal">Pick one service or combine them into a package built around your goals.</p>
      </div>
      <div class="svc-grid">
{cards}
      </div>
    </div>
  </section>
{cta_band(p)}
</main>'''
    write('services.html', head('Services | Success Media', 'Content creation, influencer marketing, social media, branding, podcasts, events, videography and websites.', p) + nav(p, 'services') + body + footer(p))

def page_service(s):
    p = '../'
    feats = '\n'.join(f'''        <article class="feature reveal">
          <span class="n">{i:02d}</span>
          <h3>{e(t)}</h3>
          <h4>{e(sub)}</h4>
          <p>{e(b)}</p>
        </article>''' for i, (t, sub, b) in enumerate(s['features'], 1))
    rel = '\n'.join(svc_card(SVC[r], p) for r in s['related'])
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap hero-row">
      <div>
        {crumbs(p, [('Services', 'services.html'), (s['title'], None)])}
        <div class="eyebrow reveal">Service</div>
        <h1 class="reveal">{e(s['h1'])}</h1>
        <p class="lead reveal" style="color:#fff;font-weight:500">{e(s['tag'])}</p>
        <div class="hero-ctas2 reveal"><span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}contact.html">Get My Custom Quote <span class="arr" aria-hidden="true">↗</span></a></span><a class="btn btn-ghost" href="{p}services.html">All services</a></div>
      </div>
      <div class="art reveal"><img src="{p}assets/img/{s['art']}" alt="" /></div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="eyebrow reveal">About this service</div>
      <p class="big-quote reveal">{e(s['intro'])}</p>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">What's included</div><h2 class="title">How we <span class="grad-text">do it.</span></h2></div></div>
      <div class="features">
{feats}
      </div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="prose reveal"><p><strong>{e(s['outro'])}</strong></p></div>
      <div class="s-head" style="margin-top:70px"><div class="reveal"><div class="eyebrow">Similar services</div><h2 class="title">You might <span class="grad-text">also like…</span></h2></div></div>
      <div class="svc-grid">
{rel}
      </div>
    </div>
  </section>
{cta_band(p, 'Get Success Media to <span class="grad-text">transform your business!</span>', e(s['cta']))}
</main>'''
    write(f'services/{s["slug"]}.html', head(f'{s["title"]} | Success Media', s['card'], p) + nav(p, 'services') + body + footer(p))

def page_about():
    p = ''
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('About us', None)])}
      <div class="eyebrow reveal">About us</div>
      <h1 class="reveal">Success Media is a product of <span class="grad-text">excellence!</span></h1>
      <p class="lead reveal">Founded in 2021 under the banner of Xplode Digital, our journey has been one marked by continuous growth and profound expertise in the realms of marketing.</p>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap story">
      <div>
        <div class="eyebrow reveal">Our story</div>
        <h2 class="title reveal">Growing brands, <span class="mark"><span class="grad-text">strategically.</span></span></h2>
        <div class="prose reveal" style="margin-top:24px">
          <p>Our focus has centered on not only expanding businesses but also enhancing their social media presence strategically, resulting in substantial client acquisition and increased sales.</p>
          <p>Throughout our trajectory, we have honed our skills to become adept at navigating the dynamic landscape of digital marketing, positioning ourselves as a reliable partner dedicated to propelling businesses to new heights.</p>
          <p><strong>Everything changed when we challenged ourselves…</strong></p>
        </div>
      </div>
      <div class="shot reveal"><img src="assets/img/about-laptop.png" alt="The Success Equation YouTube channel on a laptop" loading="lazy" /></div>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="eyebrow reveal">The challenge…</div>
      <p class="big-quote reveal">Motivated by the desire to showcase our expertise in social media and business growth, we undertook the ambitious challenge of organically building our own brand, <span class="grad-text">“The Success Equation.”</span></p>
      <div class="stats" style="margin-top:56px">
        <div class="stat reveal"><div class="big" data-count="5" data-suffix="">0</div><p>Months of dedicated, consistent, high-quality content</p></div>
        <div class="stat reveal"><div class="big" data-count="50000" data-suffix="">0</div><p>Followers, built organically</p></div>
        <div class="stat reveal"><div class="big" data-count="5" data-suffix="M+">0</div><p>Views on our content</p></div>
      </div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap story">
      <div>
        <div class="eyebrow reveal">What we're proudest of</div>
        <h2 class="title reveal">Beyond the <span class="grad-text">numbers.</span></h2>
      </div>
      <div class="prose reveal">
        <p>Beyond numerical achievements, our proudest accomplishment lies in having assisted <strong>thousands in launching their first side hustles or making their initial investments</strong>, taking tangible steps towards financial freedom.</p>
        <p>This success propelled our evolution into Success Media, where our commitment to helping businesses thrive in every facet of their operations continues to be our driving force.</p>
      </div>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Our journey</div><h2 class="title">From challenge to <span class="grad-text">agency.</span></h2></div></div>
      <div class="timeline">
        <div class="tl reveal"><b>2021</b><h3>Founded under Xplode Digital</h3><p>Growing businesses and strengthening their social media presence.</p></div>
        <div class="tl reveal"><b>The challenge</b><h3>Building “The Success Equation”</h3><p>Five months of consistent content: 50,000 followers and over 5 million views — organically.</p></div>
        <div class="tl reveal"><b>Today</b><h3>Success Media</h3><p>Helping businesses thrive in every facet of their operations, with content that gets people talking.</p></div>
      </div>
    </div>
  </section>
{cta_band(p)}
</main>'''
    write('about.html', head('About Us | Success Media', 'Founded in 2021 under Xplode Digital. We built The Success Equation to 50,000 followers and 5M+ views in five months.', p) + nav(p, 'about') + body + footer(p))

def page_pricing():
    p = ''
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Packages', None)])}
      <div class="eyebrow reveal">Custom monthly pricing</div>
      <h1 class="reveal">Packages that <span class="grad-text">grow with you.</span></h1>
      <p class="lead reveal">We understand that every business is unique, therefore their content strategy needs to be tailor-made. These packages are guidelines — we design custom packages for your business needs.</p>
    </div>
  </section>
  <section class="solid" style="padding-top:0">
    <div class="wrap">
{PKG_GRID}
      <p class="pkg-note reveal">Need something different? <a href="services/customised-packages.html" style="color:var(--gold)">Customised packages →</a></p>
    </div>
  </section>
  <section class="solid light" style="overflow:hidden">
    <div class="wrap">
      <div class="t-head reveal">
        <div><div class="eyebrow">Meet our happy clients</div><h2 class="title">Simply <span class="grad-text">amazing.</span></h2></div>
      </div>
      <div class="posts" style="margin-top:44px" data-stagger>
{T_TRACK.replace('<div class="t-track">', '').rsplit('</div>', 1)[0].replace('class="t-card"', 'class="t-card reveal" style="width:auto"')}
      </div>
    </div>
  </section>
  <section class="solid">
    <div class="wrap faq">
      <div class="faq-side reveal">
        <div class="eyebrow">FAQ</div>
        <h2 class="title">Any questions?<br /><span class="grad-text">We have answers!</span></h2>
        <p class="lead">Don't find your answer here? Just send us a message for any query.</p>
        <span class="magnetic" data-magnetic><a class="btn btn-ghost" href="contact.html">Contact us <span class="arr" aria-hidden="true">↗</span></a></span>
      </div>
{FAQ_ITEMS}
    </div>
  </section>
{cta_band(p)}
</main>'''
    write('pricing.html', head('Packages & Pricing | Success Media', 'Starter Spark from R6 250, Growth Guru from R12 000 and Elite Expressions from R30 000 per month — or a custom package.', p) + nav(p, 'pricing') + body + footer(p))

def page_blog():
    p = ''
    cards = '\n'.join(f'''        <a class="post-card reveal" href="blog/{x['slug']}.html" data-cursor="Read">
          {cover(x)}
          <div class="body"><time datetime="{x['date']}">{x['nice']}</time><h3>{e(x['title'])}</h3><p>{e(x['intro'][:170].rsplit(' ', 1)[0])}…</p><span class="more">Read article →</span></div>
        </a>''' for x in POSTS)
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Blog', None)])}
      <div class="eyebrow reveal">Blog</div>
      <h1 class="reveal">Ideas that get <span class="grad-text">people talking.</span></h1>
      <p class="lead reveal">Practical tips on short-form video, photography, websites and SEO from the Success Media team.</p>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="posts">
{cards}
      </div>
    </div>
  </section>
{cta_band(p)}
</main>'''
    write('blog.html', head('Blog | Success Media', 'Tips on short-form video, photography, web development and SEO.', p) + nav(p, 'blog') + body + footer(p))

def page_post(i, x):
    p = '../'
    pts = '\n'.join(f'        <li class="reveal"><h3>{e(t)}</h3><p>{e(b)}</p></li>' for t, b in x['points'])
    others = [POSTS[(i + 1) % len(POSTS)], POSTS[(i - 1) % len(POSTS)]]
    nxt = '\n'.join(f'''        <a class="np reveal" href="{o['slug']}.html"><small>{o['nice']}</small><b>{e(o['title'])}</b></a>''' for o in others)
    share_text = html.escape(x['title'])
    body = f'''<main>
  <section class="page-hero article-hero" style="padding-bottom:50px">
    <div class="wrap">
      {crumbs(p, [('Blog', 'blog.html'), (x['tag'], None)])}
      <h1 class="reveal" style="font-size:clamp(34px,5vw,68px)">{e(x['title'])}</h1>
      <div class="meta reveal"><span>By <b>Success Media</b></span><span><time datetime="{x['date']}">{x['nice']}</time></span><span>{len(x['points'])} key points</span></div>
    </div>
  </section>
  <section style="padding-top:0;padding-bottom:0">
    <div class="wrap reveal">{cover(x, big=True)}</div>
  </section>
  <section class="solid light" style="margin-top:-120px;padding-top:180px">
    <div class="article">
      <p class="intro reveal">{e(x['intro'])}</p>
      <ol class="points">
{pts}
      </ol>
      <p class="outro reveal">{e(x['outro'])}</p>
      <div class="share reveal"><span>Share:</span>
        <a href="https://www.facebook.com/sharer/sharer.php?u=" data-share="fb" target="_blank" rel="noopener">Facebook</a>
        <a href="https://www.linkedin.com/sharing/share-offsite/?url=" data-share="li" target="_blank" rel="noopener">LinkedIn</a>
        <a href="https://wa.me/?text={share_text}%20" data-share="wa" target="_blank" rel="noopener">WhatsApp</a>
        <button type="button" data-copy-link>Copy link</button>
      </div>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Keep reading</div><h2 class="title">More from the <span class="grad-text">blog.</span></h2></div></div>
      <div class="next-posts">
{nxt}
      </div>
    </div>
  </section>
{cta_band(p)}
</main>
<script>document.querySelectorAll('[data-share]').forEach(a => a.href += encodeURIComponent(location.href));</script>'''
    write(f'blog/{x["slug"]}.html', head(f'{x["title"]} | Success Media Blog', x['intro'][:155], p) + nav(p, 'blog') + body + footer(p))

def page_404():
    p = '/success-media-website/'   # GitHub Pages serves 404.html for any missing path, so links must be absolute
    body = f'''<main>
  <section class="nf">
    <div>
      <div class="code grad-text reveal">404</div>
      <h1 class="reveal" style="font-size:clamp(28px,4vw,48px);color:#fff;letter-spacing:-.03em;margin-top:10px">This shot didn't make the final cut.</h1>
      <p class="lead reveal" style="margin:16px auto 0;text-align:center">The page you're looking for has moved or doesn't exist.</p>
      <div class="hero-ctas2 reveal" style="justify-content:center"><span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}index.html">Back to home <span class="arr" aria-hidden="true">↗</span></a></span><a class="btn btn-ghost" href="{p}contact.html">Contact us</a></div>
    </div>
  </section>
</main>'''
    write('404.html', head('Page not found | Success Media', 'This page could not be found.', p) + nav(p, '') + body + footer(p))

if __name__ == '__main__':
    page_services()
    for s in SERVICES: page_service(s)
    page_about(); page_pricing(); page_blog()
    for i, x in enumerate(POSTS): page_post(i, x)
    page_404()
