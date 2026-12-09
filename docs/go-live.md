# Go-live: moving the HTML site to successmedia.co.za

The site stays plain HTML. It replaces WordPress on the current host for successmedia.co.za.
Mz does this once the files in point 5 of docs/brief-answers.txt are in and the contact form backend (docs/form/SETUP.md) is built.

## Before you start

- [ ] All files from point 5 are in (video testimonials, team photos, Civitas logo, case study clips, analytics IDs).
- [ ] The Google Apps Script form backend is deployed and its web app URL is in `FORM_ENDPOINT` in assets/content.js (docs/form/SETUP.md).
- [ ] The legal review of the privacy policy is done (Mikal arranges it).

## 1. Back up WordPress

- [ ] In the host's control panel (cPanel or similar), download a full backup: the website files and the database.
- [ ] Keep the backup somewhere safe outside the host, so WordPress can be restored if anything goes wrong.

## 2. Build the live version

- [ ] In `_build/build.py`, set `PREVIEW = False`. This removes the noindex tag from every page, points link-preview images at successmedia.co.za and makes the 404 page's links work from the site root.
- [ ] Run `python3 _build/build.py` from the site folder.

## 3. Upload the HTML site

### Never move these out of public_html

- [ ] **The `.well-known` folder.** cPanel AutoSSL uses it to issue and renew the HTTPS certificate, and other services use it to check the domain. Turn on Settings › Show Hidden Files in File Manager to see it.
- [ ] **Verification files**, such as `google*.html` (Google Search Console), `BingSiteAuth.xml` (Bing Webmaster Tools) and any other file a service asked you to put there to prove you own the domain. If one is moved, that service loses access.
- [ ] **Subdomain folders.** cPanel often keeps subdomains (for example `mail.`, `shop.` or `staging.`) as folders inside public_html. Leave every one where it is. Check Domains in cPanel to see which folders belong to a subdomain.

### Move only the WordPress files

- [ ] In File Manager, make a folder outside public_html, for example `~/wp-old`.
- [ ] Move only WordPress's own files into it: `wp-admin`, `wp-content`, `wp-includes`, every `wp-*.php` file, `index.php`, `xmlrpc.php`, `license.txt`, `readme.html` and the old `.htaccess`. Do not delete them until the new site has run for a few weeks.
- [ ] If you're not sure whether something belongs to WordPress, leave it.

### Upload

- [ ] Upload `successmedia-live.zip` into public_html, choose Extract, then delete the zip. It holds every page, the `services` and `assets` folders, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt` and the new `.htaccess`.
- [ ] Do not upload `_build`, `docs` or `README.md`.

## 4. Redirects, HTTPS and caching

- [ ] Apache host (cPanel): the `.htaccess` in `successmedia-live.zip` is docs/htaccess.txt. If you upload files by hand instead, copy docs/htaccess.txt to public_html and rename it to `.htaccess`. Besides the redirects it sends every visit to https://www.successmedia.co.za, caches CSS, JS, images and video in the browser, and compresses text files.
- [ ] In cPanel, run AutoSSL (SSL/TLS Status) first, so both successmedia.co.za and www.successmedia.co.za have a certificate before the HTTPS redirect goes live.
- [ ] Other hosts: add each redirect in docs/redirects.md as a 301 in the host's redirect settings.
- [ ] Test a few: /pricing/, /contact-us/, /blog/ and /web-development-trends-in-2024/ should each land on their new page.

## 5. Leave email alone

- [ ] Do not change the domain's DNS or MX records. Email runs on Outlook and must keep working.
- [ ] After go-live, send a test email to mikal@successmedia.co.za to confirm.

## 6. Check the live site

- [ ] View the source of a few pages and confirm there is no `noindex` tag.
- [ ] Open https://www.successmedia.co.za/robots.txt and https://www.successmedia.co.za/sitemap.xml and confirm both load.
- [ ] Send a test enquiry through the contact form. Check the row in the "Website leads" sheet, both notification emails and the reply to the enquirer.
- [ ] Accept the cookie banner and confirm the analytics tools load. Decline it in a private window and confirm they don't.
- [ ] Check every page on a phone.

## 7. Search engines

- [ ] Google Search Console: add or verify successmedia.co.za and submit https://www.successmedia.co.za/sitemap.xml.
- [ ] Bing Webmaster Tools: add the site (it can import from Search Console) and submit the same sitemap. Bing's index feeds Microsoft Copilot.
- [ ] Use URL Inspection in Search Console to request indexing for the homepage, Services and Pricing.

## Updating the live site (after go-live)

The site has been live on successmedia.co.za (cPanel, public_html) since December 2026. Use this section for every update.

### Never delete from public_html

- `.well-known` (needed for SSL: AutoSSL issues and renews the certificate through it)
- `cgi-bin`
- `email`
- the Google Search Console verification file (`google….html`)
- `178ff42b0bcb4f81a01c7c9a819865bc.txt` (the IndexNow key)

### How to update

- [ ] Never clear out public_html when updating. Upload only the changed files, or upload the update zip and extract it with overwrite.
- [ ] Always make the live build with `PREVIEW = False` in `_build/build.py`. Never copy files from the GitHub preview build, because they have the noindex tag and would drop the site from Google.
- [ ] After every update, run `python3 _build/indexnow.py` from the site folder. It sends every address in sitemap.xml to IndexNow and prints the response code: 200 or 202 means it was accepted.
