"""
Tell IndexNow (Bing, Yandex, Seznam, Naver and others) that every page in the sitemap has changed.

Run it after every upload to successmedia.co.za, from the site folder:

    python3 _build/indexnow.py

It reads every <loc> address in sitemap.xml (the local copy, which is the same file you uploaded)
and sends them in one request to https://api.indexnow.org/indexnow. The key file
178ff42b0bcb4f81a01c7c9a819865bc.txt must stay in public_html, or IndexNow rejects the request.

Response codes: 200 = accepted, 202 = accepted (key not checked yet), 400 = bad request,
403 = key file not found or doesn't match, 422 = an address isn't on this host, 429 = too many requests.
"""
import json, os, re, sys, urllib.error, urllib.request

HOST = 'www.successmedia.co.za'
KEY = '178ff42b0bcb4f81a01c7c9a819865bc'
KEY_LOCATION = f'https://{HOST}/{KEY}.txt'
ENDPOINT = 'https://api.indexnow.org/indexnow'

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sitemap = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
urls = [u.strip() for u in re.findall(r'<loc>(.*?)</loc>', sitemap, re.S)]
if not urls:
    sys.exit('No addresses found in sitemap.xml')
wrong = [u for u in urls if not u.startswith(f'https://{HOST}/')]
if wrong:
    sys.exit('These sitemap addresses are not on https://%s/ (is PREVIEW still True?):\n  %s' % (HOST, '\n  '.join(wrong)))

body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': KEY_LOCATION, 'urlList': urls}).encode('utf-8')
req = urllib.request.Request(ENDPOINT, data=body, method='POST',
                             headers={'Content-Type': 'application/json; charset=utf-8'})
print(f'Submitting {len(urls)} addresses to {ENDPOINT} ...')
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        code, text = r.status, r.read().decode('utf-8', 'replace')
except urllib.error.HTTPError as e:
    code, text = e.code, e.read().decode('utf-8', 'replace')
except urllib.error.URLError as e:
    sys.exit(f'Could not reach IndexNow: {e.reason}')

print(f'Response code: {code}')
if text.strip():
    print(text.strip()[:500])
sys.exit(0 if code in (200, 202) else 1)
