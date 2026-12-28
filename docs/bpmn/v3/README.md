# BPMN v3 · P1–P7 As-Is / To-Be (bpmn.io)

Matches the proposal deck v3 (slides 5–22), with the OMG BPMN 2.0.2 fixes applied.

- `presentation/` — first v3: same boxes as slides v3 with the spec fixes, no exceptions, no pain reasons. Source: `presentation/generate_presentation.py`.
- `detailed/` — full version: split tasks, exceptions, data objects and Database.
- In each folder: `P*-as-is.bpmn`, `P*-to-be.bpmn` — BPMN 2.0 XML. Open at https://demo.bpmn.io (drag the file in) or Camunda Modeler. Colours are kept (bioc + OMG color).
- `viewer.html` — offline viewer (bpmn-js inline). `viewer.html?d=presentation/P4-to-be` opens one diagram; `&print` hides the toolbar.
- `presentation/png/`, `detailed/png/` — renders at 2×.
- `build_viewer.py` — rebuild viewer.html after `npm i bpmn-js@17`.
- `generate.py` — source of truth. Edit the model there, then `python3 generate.py`.

Colours: As-Is grey = current work, red = pain point. To-Be grey = unchanged, blue = improved, yellow = new, green = system does it.

Spec fixes vs the slides: mid-flow waits are intermediate catch events (double ring) joined by sequence flow; system tasks use the service/send marker; Database is a data store with directed data associations; gateway flows labelled.
Content added vs the slides: P4 To-Be owner call for customers without LINE; P5 To-Be cash or transfer; P6 To-Be note for phone enquiries; P1/P5 note for printed short receipt with QR.

## Exceptions per process (v3.1)

| Process | As-Is | To-Be |
|---|---|---|
| P1 | — | ลูกค้าขอแก้ไขบิล (วนกลับให้เจ้าของร้านแก้) · ลูกค้าไม่ใช้ LINE (ยืนยันที่เคาน์เตอร์ พิมพ์ใบรับสั้น) |
| P2 | — | สแกนป้ายไม่ได้ → ขอพิมพ์ป้ายใหม่ (F09) |
| P3 | ผ้ายังไม่แห้ง → รอรอบถัดไป | เหมือนกัน |
| P4 | ติดต่อลูกค้าไม่ได้ → โทรใหม่รอบหน้า | ลูกค้าไม่ใช้ LINE · ลูกค้ายังไม่ตอบ → รอบโทรตอนเย็น |
| P5 | ใบรับของหาย → ตรวจตัวตน/ใบแจ้งความ (เงื่อนไขข้อ 2) | walk-in ค้นด้วยเบอร์ · เกิน 30 วันและต้องซักใหม่ (เงื่อนไขข้อ 1) |
| P6 | — | ลูกค้าไม่ใช้ LINE โทรมา → ผู้ช่วยค้นในระบบ |
| P7 | ยอดไม่ตรงกับที่ช่างแจ้ง → คุยตกลง | มีรายการผิด → เพิ่มรายการแก้พร้อมเหตุผล (F18) |
