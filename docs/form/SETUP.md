# Contact form backend: set-up for Mz

The contact form sends each enquiry to a free Google Apps Script web app. The script adds a row to a Google Sheet,
emails Mikal and Khensani, and sends the enquirer a short reply. No paid form service is involved.

Until this is set up, the form opens the visitor's email app with the enquiry filled in. That is how the preview works now.

Use the Google account that should own the leads (ideally a company account). The emails are sent from that account,
and Google allows about 100 emails a day on a free account (1,500 on Google Workspace). Each enquiry uses 2.

## 1. Create the Sheet

1. Go to https://sheets.google.com and create a blank spreadsheet.
2. Rename it **Website leads** (click "Untitled spreadsheet" at the top left).
3. Leave the first tab empty. The script writes the column headings on the first enquiry.
4. Share the sheet with Mikal and Khensani (Share button, top right) so they can see every lead.

## 2. Paste the script

1. In the sheet, open **Extensions > Apps Script**. A new tab opens with a file called Code.gs.
2. Delete everything in Code.gs.
3. Open docs/form/apps-script.gs from the website files, copy all of it and paste it into Code.gs.
4. Check the settings at the top: `NOTIFY` (who gets each lead) and `REPLY_TO` (where the enquirer's reply goes).
5. Click the disk icon to save. Name the project **Website form**.

## 3. Test it before going live

1. In the function menu at the top (next to Run and Debug), choose **testSubmission**, then click **Run**.
2. Google asks for permission the first time. Click **Review permissions**, choose your account, then **Advanced > Go to Website form (unsafe) > Allow**. "Unsafe" only means Google hasn't reviewed your own script.
3. Check that a row appeared in the sheet and that the test emails arrived. Delete the test row afterwards.

## 4. Deploy it as a web app

1. Click **Deploy > New deployment**.
2. Click the gear icon next to "Select type" and choose **Web app**.
3. Fill in:
   - Description: Website form
   - Execute as: **Me**
   - Who has access: **Anyone**
4. Click **Deploy**, then copy the **Web app URL**. It looks like `https://script.google.com/macros/s/AKfy.../exec`.
5. Paste that URL into a browser tab. You should see `"ok":true` and a short message. That confirms it's running.

## 5. Connect the website

1. Open assets/content.js.
2. Near the top, put the web app URL between the quotes:

   ```js
   const FORM_ENDPOINT = 'https://script.google.com/macros/s/AKfy.../exec';
   ```

3. Upload the changed content.js, then send a real test enquiry from the contact page.
   You should see the thank-you screen, a new row in the sheet, both notification emails and the reply.

If the script ever fails, the form falls back to opening the visitor's email app, so no enquiry is lost.

## Changing the script later

After editing the code, use **Deploy > Manage deployments**, click the pencil, set Version to **New version** and click **Deploy**.
This keeps the same web app URL. (A "New deployment" creates a new URL, which would then need to go into content.js again.)

## Not in the script

- **WhatsApp instant reply:** Mikal turns on a greeting message in WhatsApp Business (Settings > Business tools > Greeting message), so anyone who messages gets an instant reply.
- **Follow-up:** Khensani follows up each new lead within 5 minutes during business hours.
