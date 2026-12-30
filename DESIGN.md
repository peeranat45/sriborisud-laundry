# DESIGN.md · design brief for ศรีบริสุทธิ์ ซักแห้ง

Read this before designing any screen. It is written for a human designer and for design tools
(Claude Design, Figma AI) that import this repository.

- System behaviour, data and rules: [`docs/spec/SYSTEM-SPEC.md`](docs/spec/SYSTEM-SPEC.md) (Thai). **The spec wins** when anything here disagrees.
- Wireframes of every screen: [`docs/wireframes/all-pages.html`](docs/wireframes/all-pages.html) · image [`all-pages.png`](docs/wireframes/all-pages.png)
- Intake page in the chosen form layout: [`docs/wireframes/intake-form.html`](docs/wireframes/intake-form.html) · image [`intake-form.png`](docs/wireframes/intake-form.png)
- Business processes (BPMN As-Is / To-Be): [`docs/bpmn/v3/viewer.html`](docs/bpmn/v3/viewer.html)

> Status (Dec 2026): application code was removed on purpose to restart from zero. Only CI/CD, project config and documents remain. No UI exists in code yet.

---

## 1. Product in one paragraph

A 70-year-old specialist dry-cleaning shop in Rattanakosin, Bangkok (about 20,000 bills a year) runs on one paper bill book and handwritten tags. The system gives every garment a barcode, tracks it piece by piece through washing, drying, pressing and storage, lets customers check status and book a pickup time in LINE, and gives the owner one screen to see the whole shop.

## 2. Three apps, three very different contexts

| App | Who | Device | Context of use | Design priority |
|---|---|---|---|---|
| **Front Office** | Owner (one person) | Computer at the counter (screen size not confirmed) | Customer standing in front of her, queue may build up | Fast data entry, keyboard-friendly, everything for today on one screen |
| **Back Office** | Assistant, washer, presser | Shop-owned phone, one per person | Standing, wet or busy hands, noisy room | Huge targets, scan-first, result readable without reading (full-screen state + sound) |
| **Customer App** | Customers (many older) | Own phone, opened inside LINE (LIFF) | Checking status, booking pickup | Simple, large text, feels like part of LINE, no password |

All three live in one Next.js app with three route groups: `(front-office)`, `(floor)`, `(customer)`.

## 3. Design system decision

| Item | Choice | Status |
|---|---|---|
| Component library | **shadcn/ui** (Radix + Tailwind 4) | Chosen |
| Icons | Lucide | Chosen (comes with shadcn) |
| Thai font | IBM Plex Sans Thai **or** Noto Sans Thai | To decide |
| Visual direction | Rounded, soft, neutral cards with pill inputs (see `intake-form.png`) | Chosen |
| Main colour | Neutral black/grey **or** the existing sage/sand palette in [`design/design-system.html`](design/design-system.html) | To decide |

Rules that apply whatever palette is picked:

- Text and status colours pass **WCAG AA** (CI checks colour pairs).
- Status is never shown by colour alone; always text and/or icon too.
- One primary (filled) button per screen.
- Touch targets at least 44 px; Back Office and customer-confirm screens larger.
- All UI text in **Thai**. Numbers use Arabic digits. Dates show as วัน/เดือน/ปี.

## 4. Vocabulary (use these exact labels)

**Piece status (staff and owner see all):**
รับเข้า → กำลังซัก → ตาก → รอรีด → รอเก็บ → พร้อมรับ → รับแล้ว

**Customer sees only 3:** รับผ้าแล้ว · กำลังทำ · พร้อมรับ

**Bill status:** รอลูกค้ายืนยัน → ยืนยันแล้ว → ปิด · ยกเลิก

**Pickup request:** แจ้งแล้ว → เตรียมแล้ว → รับแล้ว · ยกเลิก · (shown) เลยเวลา

**Places:** ตู้รอซัก (A-xx-yy) · ราวตาก (R-xx) · ตู้ผ้าเสร็จ (C-xx-yy)

**Bill / piece codes:** bill number issued only after the customer confirms, e.g. `2026-04834`; piece code `2026-04834-01`.

## 5. Every screen to design (35)

IDs match the wireframes in `docs/wireframes/all-pages.html`.

### Front Office (21)

| ID | Path | Screen | Feature |
|---|---|---|---|
| FO-01 | `/login` | Log in (username, password, remember this device) | F01 |
| FO-02 | `/forgot-password` | Reset password with SMS OTP | F01 |
| FO-03 | `/` | Home: today's numbers, to-do, pieces per stage, today's pickups | F21 |
| FO-04 | `/customers` | Search (one box: phone or name) and add customer | F03 |
| FO-05 | `/customers/[id]` | Customer detail, LINE link, all bills, merge duplicates | F03 |
| FO-06 | `/intake` | **Intake / draft bill** (form layout in `intake-form.png`) | F07 F19 |
| FO-07 | `/intake/[billId]/confirm` | **Customer mode**: large text, items, total, due date, 4 shop terms, confirm | F08 |
| FO-08 | `/bills` | Bill list with status filters | F09 |
| FO-09 | `/bills/[id]` | Bill detail: pieces, status, location, history | F09 |
| FO-10 | `/bills/[id]/labels` | Print garment labels (barcode, bill no., due date, no customer name) | F09 |
| FO-11 | `/pickup` | Handover: today's booked pickups + search | F17 |
| FO-12 | `/pickup/[billId]` | Pick pieces, total, PromptPay QR, confirm payment | F17 |
| FO-13 | `/prep` | Today's prep list by arrival time, with storage slots | F23 |
| FO-14 | `/calls` | Call list for customers without LINE, log call result | F15 |
| FO-15 | `/storage` | Cabinets and racks (3 kinds), add, close | F10 |
| FO-16 | `/storage/[id]/labels` | Print slot labels | F10 |
| FO-17 | `/catalog` | Clothes types, default price, drying time, working days | F06 |
| FO-18 | `/staff` | Staff list, role, device, lock state | F02 |
| FO-19 | `/staff/[id]` | Staff detail, reset PIN, pair device by QR | F02 |
| FO-20 | `/payroll` | Pieces per person per stage, adjustments with reason, close period | F18 |
| FO-21 | `/settings` | Shop settings by category | F19 F20 |

### Back Office (8)

| ID | Path | Screen | Feature |
|---|---|---|---|
| BO-01 | `/scan/pair` | Pair this phone by scanning the owner's QR | F02 |
| BO-02 | `/scan/unlock` | Owner of device + PIN pad | F02 |
| BO-03 | `/scan` | Choose station: ซัก · ตาก · ตรวจแห้ง · รีด · เก็บเข้าตู้ · my count | F11 |
| BO-04 | `/scan/[station]` | Camera, queue with locations, next step (scan rack/slot) | F11 |
| BO-05 | `/scan/[station]` | Success state: full screen, sound, auto-return | F11 |
| BO-06 | `/scan/[station]` | Error / skip-a-step state: reason required | F11 |
| BO-07 | `/scan/drying` | Likely-dry list per rack, longest first | F12 |
| BO-08 | `/scan/me` | My piece count today / this period | F11 F18 |

### Customer App · LINE LIFF (6)

| ID | Path | Screen | Feature |
|---|---|---|---|
| CU-01 | `/register` | Register: name, phone (optional), consent → OTP | F04 |
| CU-02 | `/link` | Link LINE to a bill with last 4 phone digits | F05 |
| CU-03 | `/status` | My open bills with progress | F16 |
| CU-04 | `/status/[billId]` | Bill detail: piece status (3 labels), due date, amount, receipt PDF | F16 |
| CU-05 | `/status/[billId]` | Book pickup: ready pieces only or whole bill, time slot | F23 |
| CU-06 | `/account` | What the shop stores, unlink LINE, contact to delete | F22 |

Out of scope: quality-issue screens (F13 removed) and `/dev/qr`.

## 6. Key flows to prototype

1. **Intake → confirm → labels**: FO-06 → FO-07 (screen turned to customer) → FO-10. Bill number appears only after confirm. Receipt goes to LINE, or a short printed receipt with QR if the customer has no LINE.
2. **Scan a piece**: BO-02 → BO-03 → BO-04 → BO-05/06. Drying needs two scans: rack once, then each piece.
3. **Customer pickup**: CU-03 → CU-04 → CU-05 → owner FO-13 → FO-12.
4. **Customer without LINE**: owner sees them on FO-14, calls, records the appointment, which appears on FO-13.

## 7. Hard constraints

- **PDPA**: Back Office screens never show customer name or phone. Garment labels show no customer name.
- **Never invent shop numbers** (prices, wage rates, turnaround days, drying times, capacity). Show "—" until the shop supplies them.
- Customer-mode screen (FO-07) has no menu; only the owner can leave it.
- Back Office has no offline mode: if the network drops, say clearly that the scan was **not** saved.
- Pickup booking is optional; walk-ins are always allowed.
- Full slots cannot be picked (default 30 minutes, 15 bills per slot, configurable).

## 8. Open design questions

| Question | Affects |
|---|---|
| Counter screen size; same screen turned to customer or a separate tablet? | FO-06, FO-07 layout |
| Thai font and main colour (neutral vs sage/sand) | Everything |
| Back Office: station first then scan (spec) vs scan first then pick status (`wireframes.html`) | BO-03 – BO-06 |
| Customer-facing status names (shop to confirm) | CU-03, CU-04 |
| Real clothes types and prices | FO-06, FO-17 |

## 9. File map for design

```
DESIGN.md                      ← this brief
docs/spec/SYSTEM-SPEC.md       ← behaviour, data, rules (source of truth)
docs/spec/FEATURE-PAINPOINT.md ← which feature solves which pain point
docs/wireframes/               ← all-pages.*, intake-form.*, wireframes.* (scan-first variant)
docs/bpmn/v3/                  ← As-Is / To-Be processes (presentation + detailed)
docs/proposal/                 ← proposal diagrams, system architecture
design/design-system.html      ← earlier sage/sand palette and WCAG checks (option for main colour)
design/screens.html            ← older screen set (superseded by docs/wireframes)
```
