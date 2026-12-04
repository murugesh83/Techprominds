# Techpro Intake Assistant (WordPress plugin)

A 24/7 website intake assistant for law firms. It greets visitors, collects intake details, flags urgent matters, books consultations and emails every lead to the firm. It always says it is not a lawyer and never gives legal advice.

## What it does
- Asks the matter type, urgency, a short description, location, name, email and phone.
- Flags emergencies (detention, arrest, court dates in the next few days) and tells the visitor to call the office now. Urgent leads are marked `[URGENT]`.
- Asks for consent before texting (US carrier/TCPA practice).
- Sends the visitor to the firm's booking page (Cal.com, Calendly, Clio…).
- Saves each lead under **Intake leads** in wp-admin and emails it to the firm.
- Optional: answers general questions (hours, services, fees listed in "Firm facts") with Claude, under strict rules. Without an API key it still runs the full intake.

## Install
1. Zip the `techpro-intake` folder and upload it in **Plugins → Add New → Upload Plugin**, then activate.
2. Open **Settings → Intake Assistant**: firm name, phone, notification email, booking link, practice areas, brand color.
3. Optional AI answers: tick **AI answers**, paste an Anthropic API key and fill in **Firm facts**. The key stays on the server.
4. Send a test inquiry and confirm the email arrives (many hosts need an SMTP plugin for reliable email).

## Safety notes
- Every reply that touches a person's case points to a consultation; the AI prompt forbids legal advice, outcome predictions and asking for ID numbers.
- Leads are stored as private posts; requests need the page's WordPress nonce and are rate limited per IP (5 leads, 30 questions per hour).
- Review the firm's bar rules (e.g. ABA Formal Opinion 512) and add the firm's own disclaimer wording before going live.

## Demo
A static demo with a fictional firm lives at `public/demo/law-intake/` (served at `/demo/law-intake/`). After editing `assets/intake.js` or `assets/intake.css`, run `scripts/sync-intake-demo.sh` to update the demo copy.
