/* Success Media: footer year, conversion tracking, Ask AI buttons, Work filters and the contact form.
   Tracking: every event goes into window.dataLayer (for Google Tag Manager / GA4) and to any of
   gtag, fbq (Meta Pixel), ttq (TikTok Pixel) or lintrk (LinkedIn Insight Tag) that is installed. */

/* Contact form backend: the Google Apps Script web app URL (docs/form/SETUP.md).
   Empty: the form opens the visitor's email app with the enquiry filled in.
   Filled in: the form posts to that URL, and falls back to the email app if the request fails. */
const FORM_ENDPOINT = '';

(() => {
  /* ---------- footer year ---------- */
  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  /* ---------- tracking ---------- */
  window.dataLayer = window.dataLayer || [];
  const META = { generate_lead: 'Lead', whatsapp_click: 'Contact', phone_click: 'Contact', booking_click: 'Schedule' };
  const track = (event, params = {}) => {
    const data = Object.assign({ page: location.pathname }, params);
    window.dataLayer.push(Object.assign({ event }, data));
    try { if (window.gtag) gtag('event', event, data); } catch (_) {}
    try { if (window.fbq) META[event] ? fbq('track', META[event], data) : fbq('trackCustom', event, data); } catch (_) {}
    try { if (window.ttq) ttq.track(event === 'generate_lead' ? 'SubmitForm' : 'ClickButton', data); } catch (_) {}
    try { if (window.lintrk && window.SM_LINKEDIN_CONVERSIONS && SM_LINKEDIN_CONVERSIONS[event]) lintrk('track', { conversion_id: SM_LINKEDIN_CONVERSIONS[event] }); } catch (_) {}
  };
  window.smTrack = track;

  /* ---------- remember the campaign a visitor arrived from, for the leads sheet ---------- */
  try {
    const q = new URLSearchParams(location.search);
    ['utm_source', 'utm_campaign'].forEach(k => { if (q.get(k)) sessionStorage.setItem('sm_' + k, q.get(k).slice(0, 200)); });
  } catch (_) {}
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    if (a.dataset.askai) track('ask_ai_click', { assistant: a.dataset.askai });
    else if (href.startsWith('https://wa.me/')) track('whatsapp_click', { link_text: a.textContent.trim() });
    else if (href.startsWith('tel:')) track('phone_click');
    else if (href.includes('calendar.app.google') || href.endsWith('#book')) track('booking_click', { link_text: a.textContent.trim() });
  }, true);

  /* ---------- Ask AI: Gemini can't take the question in its link, so copy it first ---------- */
  document.querySelectorAll('[data-copy-prompt]').forEach(a => a.addEventListener('click', () => {
    const box = a.closest('.ai-btns'), toast = a.closest('.ask-box')?.querySelector('.ai-toast');
    const text = box?.dataset.prompt || '';
    const done = ok => { if (toast) { toast.textContent = ok ? 'Prompt copied, paste it in' : 'Copy this question into Gemini: ' + text; } };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(() => done(true), () => done(false));
    else done(false);
  }));

  /* ---------- Work page filters ---------- */
  const cases = [...document.querySelectorAll('#cases .case')];
  if (cases.length) {
    const chips = [...document.querySelectorAll('.chip')], none = document.querySelector('.no-match');
    let f = 'All', ind = '';
    const apply = () => {
      let shown = 0;
      cases.forEach(c => {
        const ok = (f === 'All' || c.dataset.filters.split(' ').join(' ').includes(f)) && (!ind || c.dataset.industry === ind);
        c.hidden = !ok; if (ok) { shown++; c.classList.add('is-in'); }
      });
      chips.forEach(ch => ch.classList.toggle('is-on', ch.dataset.filter ? ch.dataset.filter === f : ch.dataset.industry === ind));
      if (none) none.hidden = shown > 0;
    };
    document.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('[data-filter], [data-industry]');
      if (!b || b.tagName !== 'BUTTON') return;
      if (b.dataset.filter) { f = b.dataset.filter; if (b.classList.contains('link')) ind = ''; }
      else ind = ind === b.dataset.industry ? '' : b.dataset.industry;
      apply();
    });
  }

  /* ---------- contact form ---------- */
  const form = document.getElementById('leadForm');
  if (!form) return;
  const budget = form.querySelector('[name=budget]'), msg = document.getElementById('budgetMsg');
  const err = document.getElementById('formError'), done = document.getElementById('formDone');
  budget.addEventListener('change', () => { msg.hidden = budget.value !== 'Under R12,500'; });
  const labels = { name: 'Name', company: 'Company', email: 'Email', whatsapp: 'WhatsApp number', website: 'Website or Instagram',
    need: 'What do you need?', budget: 'Monthly marketing budget', start: 'When do you want to start?', worth: 'What is a new customer worth to you?',
    heard: 'How did you hear about us?' };
  const esc = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const WA = 'https://wa.me/27746966058';
  const waButton = (name, company) => {
    const text = `Hi Success Media, I've just sent an enquiry from your website. My name is ${name} from ${company}.`;
    return `<a class="btn btn-gold wa-now" href="${WA}?text=${encodeURIComponent(text)}" target="_blank" rel="noopener">WhatsApp us now <span class="arr" aria-hidden="true">↗</span></a>`;
  };
  const openEmailApp = data => {
    const body = Object.keys(labels).map(k => `${labels[k]}: ${data[k] || '-'}`).join('\n') + '\nConsent to be contacted: Yes';
    location.href = `mailto:mikal@successmedia.co.za?subject=${encodeURIComponent('Website enquiry from ' + (data.company || data.name))}&body=${encodeURIComponent(body)}`;
  };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    let bad = null;
    form.querySelectorAll('[required]').forEach(el => {
      const ok = el.type === 'checkbox' ? el.checked : el.checkValidity() && el.value.trim() !== '';
      el.classList.toggle('is-bad', !ok); if (!ok && !bad) bad = el;
    });
    if (bad) {
      err.textContent = bad.type === 'checkbox' ? 'Please tick the box so we may contact you about your enquiry.' : 'Please fill in the highlighted fields.';
      err.hidden = false; bad.focus(); return;
    }
    err.hidden = true;
    const data = Object.fromEntries(new FormData(form).entries());
    data.consent = 'Yes'; data.page = location.href;
    try { data.utm_source = sessionStorage.getItem('sm_utm_source') || ''; data.utm_campaign = sessionStorage.getItem('sm_utm_campaign') || ''; } catch (_) {}
    const fullName = (data.name || '').trim(), name = esc(fullName.split(/\s+/)[0]);
    const btn = form.querySelector('button[type=submit]'); btn.disabled = true;
    const wa = waButton(fullName, (data.company || '').trim());
    let sent = false;
    if (FORM_ENDPOINT) {
      try {
        // text/plain keeps this a "simple" request, so the browser sends it to Google without a CORS preflight
        const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(data) });
        const res = await r.json().catch(() => ({}));
        sent = r.ok && res.ok === true;
      } catch (_) { sent = false; }
    }
    if (sent) {
      done.innerHTML = `<p>Thanks, ${name}. We've got your details and will reply within one working day. Want to talk sooner? WhatsApp us on <a href="${WA}">074 696 6058</a>.</p>${wa}`;
    } else {
      // No backend yet, or it failed: open the visitor's email app with the enquiry filled in.
      openEmailApp(data);
      done.innerHTML = `<p>Thanks, ${name}. Your email app should have opened with your enquiry filled in: press send and we'll reply within one working day. Want to talk sooner? WhatsApp us on <a href="${WA}">074 696 6058</a>.</p>${wa}`;
    }
    track('generate_lead', { need: data.need, budget: data.budget, start: data.start, heard: data.heard || '', method: sent ? 'form' : 'email_app' });
    form.hidden = true; done.hidden = false;
  });
})();
