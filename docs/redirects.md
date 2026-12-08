# 301 redirects for successmedia.co.za

The site stays plain HTML (no WordPress). When it replaces WordPress on the current host, every old WordPress address
sends visitors and search engines to the closest new page with a permanent (301) redirect.

- **Apache host** (most cPanel hosts): upload [htaccess.txt](htaccess.txt) to the site root and rename it to `.htaccess`.
- **Other hosts:** add each row below in the host's redirect settings as a 301 redirect.

Each old address should redirect with or without the closing slash.

## From the brief

| Old address | New page |
| --- | --- |
| /pricing/ | /pricing.html |
| /customised-packages/ | /pricing.html |
| /services/ | /services.html |
| /website-development/ | /services.html |
| /contact-us/ | /contact.html |
| /contact | /contact.html |
| /about-us/ | /about.html |
| /blog/ | /work.html |
| /content-creation/ | /services/social-media.html |
| /social-media-management/ | /services/social-media.html |
| /influencer-marketing/ | /services/influencer-marketing.html |
| /videography-photography/ | /services/video-production.html |

## Every other address in the old WordPress sitemaps

Pulled from /sitemap_index.xml on 8 December 2026 (post, page, category and template sitemaps).

| Old address | New page | What it was |
| --- | --- | --- |
| /podcast-production/ | /services/podcast-production.html | old service page |
| /event-coverage/ | /services/video-production.html | old service page; event coverage is part of Video production |
| /branding/ | /services.html | old service page, deleted |
| /how-professional-photography-enhances-your-online-presence/ | /services/photography.html | 2024 blog post |
| /10-creative-ideas-for-engaging-short-form-videos/ | /services/social-media.html | 2024 blog post |
| /the-power-of-short-form-videos-in-online-marketing-a-guide-to-boosting-your-seo/ | /services/social-media.html | 2024 blog post |
| /web-development-trends-in-2024/ | / | 2024 blog post; we do not offer websites |
| /category/business/ | /work.html | blog category |
| /category/marketing/ | /work.html | blog category |
| /home-2/ | / | old WordPress page |
| /home-verson-2/ | / | old WordPress page |
| /explode-your-brand-with-short-form-content/ | / | old WordPress page |
| /features/ | / | old WordPress page |
| /error-404/ | / | WordPress template |
| /er-blog-tpl/error-404/ | / | WordPress template |
| /header-footer/header/ | / | WordPress template |
| /header-footer/footer/ | / | WordPress template |
| /login/ | / | WordPress shop page |
| /sign-up/ | / | WordPress shop page |
| /shop/ | / | WordPress shop page |
| /cart/ | / | WordPress shop page |
| /checkout/ | / | WordPress shop page |
| /my-account/ | / | WordPress shop page |

The homepage (/) keeps its address. Also redirected: /feed/, /wp-admin/ and /wp-login.php go to the homepage.
