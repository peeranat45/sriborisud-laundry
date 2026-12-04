# BPMN v3 · P1–P7 As-Is / To-Be (bpmn.io)

Matches the proposal deck v3 (slides 5–22), with the OMG BPMN 2.0.2 fixes applied.

- `P*-as-is.bpmn`, `P*-to-be.bpmn` — BPMN 2.0 XML. Open at https://demo.bpmn.io (drag the file in) or Camunda Modeler. Colours are kept (bioc + OMG color).
- `viewer.html` — offline viewer (bpmn-js inline). `viewer.html?d=P4-to-be` opens one diagram; `&print` hides the toolbar.
- `png/` — renders at 2×.
- `generate.py` — source of truth. Edit the model there, then `python3 generate.py`.

Colours: As-Is grey = current work, red = pain point. To-Be grey = unchanged, blue = improved, yellow = new, green = system does it.

Spec fixes vs the slides: mid-flow waits are intermediate catch events (double ring) joined by sequence flow; system tasks use the service/send marker; Database is a data store with directed data associations; gateway flows labelled.
Content added vs the slides: P4 To-Be owner call for customers without LINE; P5 To-Be cash or transfer; P6 To-Be note for phone enquiries; P1/P5 note for printed short receipt with QR.
