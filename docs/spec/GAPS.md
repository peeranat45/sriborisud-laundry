# Requirement gaps before building F01–F22

Goal: build the whole spec (`SYSTEM-SPEC.md`) so that `./scripts/dev.sh` starts everything and you can walk every flow end to end on one machine.

The items below are what the spec does not decide. I have not guessed any of them. Write your answer under each one (or "use proposal"), and I build from that.

Blocking means I cannot start that feature without the answer. Non-blocking means I can build it with the value null or empty and show "—", which is what AGENTS.md says to do.

## A. Local end-to-end testing (blocks the "run one script and test" goal)

### G01 · LINE identity on localhost · blocking for F04 F05 F08 F16 F22

Every customer page needs a LINE ID token that LINE's server verifies. On localhost with no LIFF endpoint and no phone, no token exists, so `/register`, `/confirm`, `/status`, `/account`, `/link` cannot be tested.

Options:
1. Dev-only fake LINE login. A page lets you pick a fake LINE user. It only works when `NODE_ENV !== "production"` and `LINE_DEV_FAKE=1`, and the production build refuses to start if the flag is set.
2. No fake. You set up a real LINE Login channel, LIFF endpoint and ngrok, and test the customer pages on a phone.

Proposal: option 1.

### G02 · Outgoing LINE messages on localhost · blocking for F08 F14 F15 F17

The spec says SMS uses a fake sender that logs the code in dev. It says nothing about LINE push (ready notice, reminders, receipts).

Proposal: the same pattern. A `LineMessenger` interface, a real Messaging API sender, and a dev sender that writes to the console and to a `/dev/outbox` page. Production with no token logs FAILED and the customer goes on the call list.

### G03 · First owner account · blocking for F01

The spec never says how the first owner login is created.

Options:
1. Seed creates owner `owner` with a dev password stored in `.env.example` as `SEED_OWNER_PASSWORD`. Production runs a one-time `npm run owner:create` command.
2. A first-run `/setup` page that works only while there is no owner.

Proposal: option 1.

### G04 · Scanning with no phone camera · blocking for F02 F11

Pairing and every station screen assume a phone camera. On a desktop you have no camera scan.

Proposal: every scan field also accepts typing or a USB scanner (a USB scanner types like a keyboard), and pairing shows the code as text under the QR.

### G05 · Automated e2e tests

Do you also want a Playwright suite that runs the whole flow (intake → confirm → scan → ready → pickup), or only manual testing from `dev.sh`?

## B. Numbers the spec needs but does not give (AGENTS.md forbids inventing them)

### G06 · Owner session times · blocking for F01

None of these are in the §12 Setting table:
- session length without "remember this device"
- session length with "remember this device"
- how long "reauth" stays valid for important actions
- how long the account stays locked after 5 wrong passwords

Answer with numbers, or tell me to add them as Settings rows with null defaults. Null means: no expiry, which is unsafe, so I need either numbers or permission to choose them.

### G07 · Staff PIN length · blocking for F02

4 or 6 digits (open question in F02). Staff lockout after 5 wrong PINs lasts until the owner unlocks, so that part is clear.

### G08 · Wage rates have no screen · non-blocking

F18 shows money only when `WageRate` rows exist, but the spec lists no action or page to enter rates. Should I add a rate editor on `/payroll`, or leave amounts as "—" until Q04 is answered?

### G09 · Payroll periods · non-blocking

`closePayrollPeriodAction` takes a `periodId`, but no action creates a period. Proposal: closing a from–to range creates the period. Can periods overlap? Proposal: no.

## C. Places where the spec contradicts itself

### G10 · Settings and reauth

F20 says changing a setting needs the password again. The action table says `updateSettingAction` needs only `owner`. Which one is right?

### G11 · Which statuses can go ON_HOLD, and where they can return

The enum says ON_HOLD "can happen at any step". The state diagram allows it only from WASHING, DRYING, AWAIT_PRESS, and lets it return only to WASHING or AWAIT_PRESS. Which rule do I enforce?

### G12 · Receipt to LINE with no push

F08 says confirming the bill sends the receipt into LINE, and also says no push message is used (to save quota). The only no-push way is `liff.sendMessages`, which posts the message from the customer's own chat. Is that what you want, or is the receipt a push after all?

## D. Flow steps the spec leaves undefined

### G13 · Putting a new piece into the waiting cabinet

F09 step 3 says "stick the label, then scan into a waiting-cabinet slot". No station does this, and RECEIVED has no slot step in the diagram. Options:
1. A sixth station on `/scan`, "เข้าตู้รอซัก" (into waiting cabinet), that sets the slot without changing status.
2. The owner does it on `/bills/[id]/labels` after printing.
3. Skip it. A piece has no location until it is washed.

### G14 · Skipping steps

F11 says skipping a step needs a reason. May a piece jump any number of steps forward (RECEIVED → AWAIT_STORE), or only skip one? Can a scan move a piece backward?

### G15 · Quality issue type when the list is empty

`issue.types` defaults to `[]` (Q11), so staff cannot pick a type. Proposal: when the list is empty, type is free text.

### G16 · Issue photos

No storage is chosen. Proposal: build without photos now and leave `photoUrl` null. Or name a store (Supabase Storage is already in your stack).

### G17 · Status words the customer sees

F16 gives three: รับแล้ว (received), กำลังทำ (in progress), พร้อมรับ (ready). What does the customer see for PICKED_UP and ON_HOLD? "รับแล้ว" could mean the shop received it or the customer collected it.

### G18 · Consent text

Q10 is open. Proposal: version `draft-0` with placeholder text marked "ข้อความชั่วคราว" (temporary text), so registration works and records consent.

## E. Libraries and printing

### G19 · Barcode type on labels

Labels and slot tags need a symbology: Code 128 (1D, needs a wider label) or QR (2D, small square). Which one? It also decides the phone scanning library.

### G20 · Label and receipt output

The printer model is unknown (F09). Proposal: labels are a print-ready HTML page sized by CSS, and you set the size later. The receipt "PDF": a real PDF needs a library plus a Thai font file (Sarabun, OFL licence). May I add `pdfkit` and the font, or should the receipt be a printable HTML page?

### G21 · New dependencies

I expect to add: a password hash (Node's built-in `scrypt`, no dependency), a barcode/QR renderer (`bwip-js`), a camera scanner (`@zxing/browser`), and maybe `pdfkit`. Is adding dependencies OK?

## F. Existing data and scope

### G22 · Existing bills in the database

`Bill.createdById` becomes a required link to Staff, and existing bills have no staff. Is there real data in Supabase now? If not, I write migrations for an empty database and dev data comes only from the seed.

### G23 · Scope and order

All 22 features is a large build. Do you want all five phases in one go, or phase by phase with a check-in after each? The spec order is fixed (phase 1 → 5).

### G24 · Bill cancellation and deposits (Q09)

Proposal: only drafts (AWAITING_CONFIRM) can be cancelled, there is no deposit at intake, and payment happens at pickup. Confirm or correct.
