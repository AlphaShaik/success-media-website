/**
 * Success Media: website enquiry form backend (Google Apps Script web app).
 *
 * Set-up steps are in docs/form/SETUP.md. In short: create a Google Sheet called "Website leads",
 * open Extensions > Apps Script, paste this file, deploy it as a web app (Execute as: Me,
 * Who has access: Anyone) and put the web app URL in FORM_ENDPOINT in assets/content.js.
 *
 * For every enquiry it:
 *  a) ignores the submission if the hidden honeypot field is filled in (a spam bot)
 *  b) adds a row to the first tab of the sheet
 *  c) emails Mikal and Khensani
 *  d) sends the enquirer a short reply
 */

// ---------- settings ----------
const NOTIFY = ['mikal@successmedia.co.za', 'khensani@successmedia.co.za'];
const REPLY_FROM_NAME = 'Success Media';
const REPLY_TO = 'mikal@successmedia.co.za';
const WHATSAPP = 'https://wa.me/27746966058';

// Sheet columns, in order: [key sent by the website, column heading]
const COLUMNS = [
  ['timestamp', 'Timestamp'],
  ['name', 'Name'],
  ['company', 'Company'],
  ['email', 'Email'],
  ['whatsapp', 'WhatsApp number'],
  ['website', 'Website or Instagram'],
  ['need', 'What do you need?'],
  ['budget', 'Monthly marketing budget'],
  ['start', 'When do you want to start?'],
  ['worth', 'What is a new customer worth to you?'],
  ['heard', 'How did you hear about us?'],
  ['consent', 'Consent to be contacted'],
  ['page', 'Page URL'],
  ['utm_source', 'utm_source'],
  ['utm_campaign', 'utm_campaign'],
];
const HONEYPOT = 'fax';   // hidden field on the form; people never see it, bots fill it in
const MAX_LEN = 2000;      // longest value kept from any one field

// ---------- web app ----------
function doPost(e) {
  let data = {};
  try {
    data = JSON.parse((e && e.postData && e.postData.contents) || '{}');
  } catch (err) {
    data = (e && e.parameter) || {};
  }

  // a) honeypot filled in: answer "ok" so the bot moves on, but save and send nothing
  if (String(data[HONEYPOT] || '').trim() !== '') return json_({ ok: true });

  const clean = {};
  COLUMNS.forEach(([key]) => { clean[key] = String(data[key] == null ? '' : data[key]).trim().slice(0, MAX_LEN); });
  clean.timestamp = new Date();
  if (!clean.name || !clean.email) return json_({ ok: false, error: 'missing name or email' });

  // b) add the row (a lock stops two enquiries arriving at once from overwriting each other)
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(COLUMNS.map(([, heading]) => heading));
      sheet.setFrozenRows(1);
    }
    sheet.appendRow(COLUMNS.map(([key]) => key === 'timestamp' ? clean.timestamp : safeCell_(clean[key])));
  } finally {
    lock.releaseLock();
  }

  // c) tell the team
  const subject = `New website lead: ${clean.company || clean.name}, ${clean.budget || 'no budget given'}`;
  const body = COLUMNS.filter(([key]) => key !== 'timestamp')
    .map(([key, heading]) => `${heading}: ${clean[key] || '-'}`).join('\n')
    + `\n\nReceived: ${Utilities.formatDate(clean.timestamp, 'Africa/Johannesburg', 'd MMMM yyyy, HH:mm')}`
    + `\nSheet: ${SpreadsheetApp.getActiveSpreadsheet().getUrl()}`;
  const replyTo = validEmail_(clean.email) ? clean.email : REPLY_TO;
  MailApp.sendEmail({ to: NOTIFY.join(','), subject: subject, body: body, replyTo: replyTo, name: 'Success Media website' });

  // d) reply to the enquirer
  if (validEmail_(clean.email)) {
    const first = clean.name.split(/\s+/)[0];
    MailApp.sendEmail({
      to: clean.email,
      subject: 'We\'ve got your enquiry',
      body: `Thanks ${first}, we've got your enquiry and will reply within one working day. Want to talk sooner? WhatsApp us: ${WHATSAPP}`,
      name: REPLY_FROM_NAME,
      replyTo: REPLY_TO,
    });
  }

  return json_({ ok: true });
}

// Opening the web app URL in a browser shows this, which confirms the deployment works.
function doGet() {
  return json_({ ok: true, message: 'Success Media form backend is running. The website sends enquiries here.' });
}

// ---------- helpers ----------
function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function validEmail_(s) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s);
}

// Stop a value such as =HYPERLINK(...) running as a formula in the sheet.
function safeCell_(v) {
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

// Run this once from the editor (select testSubmission, press Run) to check the sheet and emails work.
function testSubmission() {
  const fake = {
    name: 'Test Person', company: 'Test Company', email: NOTIFY[0], whatsapp: '074 000 0000', website: '',
    need: 'Monthly content', budget: 'R5,000 to R12,500', start: 'Next month', worth: '', heard: 'Google',
    consent: 'Yes', page: 'https://www.successmedia.co.za/contact.html', utm_source: 'test', utm_campaign: 'test',
  };
  Logger.log(doPost({ postData: { contents: JSON.stringify(fake) } }).getContent());
}
