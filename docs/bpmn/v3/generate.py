"""Generate BPMN 2.0 XML (bpmn.io compatible) for P1-P7 As-Is / To-Be.

Source: proposal deck v3 (slides 5-22) + fixes from the OMG BPMN 2.0.2 review:
  - start events single thin ring (timer/message start are startEvent)
  - mid-flow waits are intermediateCatchEvent (double ring) joined by sequence flow
  - system work = serviceTask / sendTask, staff on system = userTask, paper work = manualTask
  - Database = dataStoreReference, paper = dataObjectReference, data associations with direction
  - gateway outgoing flows labelled

Run: python3 generate.py  -> writes *.bpmn next to this file.
"""
import os, html

OUT = os.path.dirname(os.path.abspath(__file__))

# fill, stroke, label colour
COL = {
    'g': ('#C8D0DA', '#4A5563', None),       # unchanged / manual
    'r': ('#FF4D4D', '#8A0000', '#FFFFFF'),  # As-Is pain point
    'y': ('#FFD84D', '#6B5300', None),       # To-Be new
    'b': ('#5CE1E6', '#0B5C63', None),       # To-Be improved
    's': ('#C1FF72', '#3D6B00', None),       # To-Be system does it
}

COLW, X0, LBL = 170, 70, 30  # column width, content start x, pool/lane label width
TW, TH = 124, 76
EV, GW = 36, 50
DOW, DOH = 36, 50
DSW, DSH = 50, 50
PGAP = 46

TASKS = {'manual': 'manualTask', 'user': 'userTask', 'service': 'serviceTask',
         'send': 'sendTask', 'task': 'task', 'rule': 'businessRuleTask'}


def esc(s):
    return html.escape(s, quote=True).replace('\n', '&#10;')


# one-line reason shown inside each As-Is pain-point (red) task
WHY = {
    'P1-as-is': {
        'o1': 'ใช้ความจำ วันนัดไม่แม่น ราคาไม่สม่ำเสมอ',
        'o2': 'เขียนมือซ้ำหลายที่ ช้า ค้นย้อนหลังยาก',
        'a2': 'เขียนทีละชิ้น ป้ายหลุดหรือเลือน ผ้าหลุดจากบิล',
    },
    'P2-as-is': {
        'a1': 'ไล่ดูเลขบิลด้วยตา งานใกล้วันนัดอาจถูกลืม',
    },
    'P3-as-is': {
        'a1': 'ไม่รู้ว่าตากเมื่อไร ต้องเดินเช็กซ้ำหลายรอบ',
        'a3': 'ไม่บันทึกว่าเก็บช่องไหน ตอนส่งมอบหาช้า',
    },
    'P4-as-is': {
        'o1': 'ไล่นับชิ้นเทียบบิลทีละใบ ใช้เวลาตอนเย็น',
        'o2': 'โทรทีละราย ใช้เวลามาก บางรายติดต่อไม่ได้',
        'o4': 'นัดอยู่ในความจำ ลืมได้ ลูกค้ามาพร้อมกันจนร้านแน่น',
    },
    'P5-as-is': {
        'o1': 'ไม่มีรายการนัดชัดเจน ต้องค้นจากเล่มบิล',
        'a1': 'ไม่รู้ตำแหน่งผ้า ลูกค้ายืนรอนาน',
    },
    'P6-as-is': {
        'a1': 'งานหลักสะดุด ทุกครั้งที่มีคนถาม',
        'a2': 'เปิดเล่มบิลหาทีละหน้า ช้า',
        'a3': 'ไม่รู้ว่าผ้าอยู่ขั้นไหน ต้องเดินดูเอง',
    },
    'P7-as-is': {
        'w1': 'จดมือ ตรวจย้อนหลังไม่ได้ อาจจดผิดหรือลืม',
        'i1': 'จดมือ ตรวจย้อนหลังไม่ได้ อาจจดผิดหรือลืม',
        'a1': 'ไม่มีข้อมูลจริงให้เทียบ ค่าแรงอาจผิดและเกิดข้อโต้แย้ง',
    },
}
RW, RH = 158, 106  # size of a red task that carries a reason


def size(kind):
    if kind in TASKS:
        return TW, TH
    if kind == 'xor':
        return GW, GW
    if kind == 'dobj':
        return DOW, DOH
    if kind == 'dstore':
        return DSW, DSH
    if kind == 'ann':
        return 150, 44
    return EV, EV


def build(m):
    pid = m['id']
    # ---- layout pools / lanes
    maxcol = max(n[3] for n in m['nodes']) + 1
    width = X0 + LBL + maxcol * COLW + 30
    y = 0
    pools, lanes = [], {}
    for pk, pname, lns in m['pools']:
        top = y
        for lk, lname, h in lns:
            lanes[lk] = dict(pool=pk, name=lname, top=y, h=h)
            y += h
        pools.append(dict(key=pk, name=pname, top=top, h=y - top, lanes=lns))
        y += PGAP
    # ---- node geometry
    geo = {}
    nodes = {}
    for n in m['nodes']:
        nid, kind, lk, col, label, color = n[:6]
        dy = n[6] if len(n) > 6 else 0
        w, h = size(kind)
        why = WHY.get(pid, {}).get(nid)
        if color == 'r' and why:
            w, h = RW, RH
            label = f'{label}\n•\u00a0{why}'
        L = lanes[lk]
        cx = X0 + LBL + col * COLW + COLW / 2
        cy = L['top'] + L['h'] / 2 + dy
        geo[nid] = (cx - w / 2, cy - h / 2, w, h)
        nodes[nid] = dict(id=nid, kind=kind, lane=lk, pool=L['pool'], label=label, color=color)

    def box(i):
        x, yy, w, h = geo[i]
        return x, yy, w, h, x + w / 2, yy + h / 2

    # ---- edges
    def seq_wp(a, b, route):
        ax, ay, aw, ah, acx, acy = box(a)
        bx, by, bw, bh, bcx, bcy = box(b)
        if route == 'BL':  # down out of a, then horizontal into b side
            ey = bcy
            sy = ay + ah if ey > acy else ay
            ex = bx + bw if bcx < acx else bx
            return [(acx, sy), (acx, ey), (ex, ey)]
        if route == 'LV':  # left/right out of a, then vertical into b bottom/top
            sx = ax if bcx < acx else ax + aw
            ey = by + bh if bcy < acy else by
            return [(sx, acy), (bcx, acy), (bcx, ey)]
        if route == 'V':
            if bcy > acy:
                return [(acx, ay + ah), (acx, by)]
            return [(acx, ay), (acx, by + bh)]
        if route == 'VH':  # vertical out of a, then horizontal into b left
            sy = ay + ah if bcy > acy else ay
            return [(acx, sy), (acx, bcy), (bx, bcy)]
        if abs(acy - bcy) < 1:
            if bcx > acx:
                return [(ax + aw, acy), (bx, bcy)]
        if bcx > acx:
            mx = (ax + aw + bx) / 2
            return [(ax + aw, acy), (mx, acy), (mx, bcy), (bx, bcy)]
        # loop back underneath
        low = max(ay + ah, by + bh) + 22
        return [(acx, ay + ah), (acx, low), (bcx, low), (bcx, by + bh)]

    def msg_wp(a, b, dxa=0, dxb=0):
        ax, ay, aw, ah, acx, acy = box(a)
        bx, by, bw, bh, bcx, bcy = box(b)
        acx += dxa
        bcx += dxb
        down = bcy > acy
        sy = ay + ah if down else ay
        ey = by if down else by + bh
        if abs(acx - bcx) < 2:
            return [(acx, sy), (bcx, ey)]
        # bend in the gap between pools
        pa, pb = nodes[a]['pool'], nodes[b]['pool']
        P = {p['key']: p for p in pools}
        if down:
            midy = P[pa]['top'] + P[pa]['h'] + PGAP / 2
        else:
            midy = P[pb]['top'] + P[pb]['h'] + PGAP / 2
        return [(acx, sy), (acx, midy), (bcx, midy), (bcx, ey)]

    def clip(i, tx, ty):
        x, yy, w, h, cx, cy = box(i)
        dx, dy = tx - cx, ty - cy
        if dx == 0 and dy == 0:
            return cx, cy
        sx = (w / 2) / abs(dx) if dx else 1e9
        sy = (h / 2) / abs(dy) if dy else 1e9
        s = min(sx, sy)
        return cx + dx * s, cy + dy * s

    def line_wp(a, b):
        *_, acx, acy = box(a)
        *_, bcx, bcy = box(b)
        return [clip(a, bcx, bcy), clip(b, acx, acy)]

    # ---- semantic XML
    seq = m.get('seq', [])
    incoming, outgoing = {}, {}
    for k, s in enumerate(seq):
        fid = f'Flow_{pid}_{k}'
        outgoing.setdefault(s[0], []).append(fid)
        incoming.setdefault(s[1], []).append(fid)
    din, dout = {}, {}
    for k, (a, b) in enumerate(m.get('data', [])):
        if nodes[a]['kind'] in ('dobj', 'dstore'):
            din.setdefault(b, []).append((f'DIA_{pid}_{k}', a))
        else:
            dout.setdefault(a, []).append((f'DOA_{pid}_{k}', b))

    procs = []
    for P in pools:
        pk = P['key']
        out = [f'<bpmn:process id="Proc_{pid}_{pk}" isExecutable="false">']
        named = [l for l in P['lanes'] if l[1]]
        if named:
            out.append(f'<bpmn:laneSet id="LS_{pid}_{pk}">')
            for lk, lname, _ in named:
                out.append(f'<bpmn:lane id="Lane_{pid}_{lk}" name="{esc(lname)}">')
                for n in nodes.values():
                    if n['lane'] == lk and n['kind'] not in ('dobj', 'dstore', 'ann'):
                        out.append(f'<bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>')
                out.append('</bpmn:lane>')
            out.append('</bpmn:laneSet>')
        for n in nodes.values():
            if n['pool'] != pk:
                continue
            i, k, lab = n['id'], n['kind'], esc(n['label'])
            io = ''.join(f'<bpmn:incoming>{f}</bpmn:incoming>' for f in incoming.get(i, []))
            io += ''.join(f'<bpmn:outgoing>{f}</bpmn:outgoing>' for f in outgoing.get(i, []))
            if k in TASKS:
                da = ''.join(f'<bpmn:dataInputAssociation id="{aid}"><bpmn:sourceRef>{src}</bpmn:sourceRef></bpmn:dataInputAssociation>'
                             for aid, src in din.get(i, []))
                da += ''.join(f'<bpmn:dataOutputAssociation id="{aid}"><bpmn:targetRef>{tgt}</bpmn:targetRef></bpmn:dataOutputAssociation>'
                              for aid, tgt in dout.get(i, []))
                out.append(f'<bpmn:{TASKS[k]} id="{i}" name="{lab}">{io}{da}</bpmn:{TASKS[k]}>')
            elif k in ('start', 'startT', 'startM'):
                d = {'start': '', 'startT': f'<bpmn:timerEventDefinition id="TD_{i}"/>',
                     'startM': f'<bpmn:messageEventDefinition id="MD_{i}"/>'}[k]
                out.append(f'<bpmn:startEvent id="{i}" name="{lab}">{io}{d}</bpmn:startEvent>')
            elif k == 'end':
                out.append(f'<bpmn:endEvent id="{i}" name="{lab}">{io}</bpmn:endEvent>')
            elif k in ('catchM', 'catchT'):
                d = (f'<bpmn:messageEventDefinition id="MD_{i}"/>' if k == 'catchM'
                     else f'<bpmn:timerEventDefinition id="TD_{i}"/>')
                out.append(f'<bpmn:intermediateCatchEvent id="{i}" name="{lab}">{io}{d}</bpmn:intermediateCatchEvent>')
            elif k == 'xor':
                out.append(f'<bpmn:exclusiveGateway id="{i}" name="{lab}">{io}</bpmn:exclusiveGateway>')
            elif k == 'dobj':
                out.append(f'<bpmn:dataObject id="DO_{i}"/>')
                out.append(f'<bpmn:dataObjectReference id="{i}" name="{lab}" dataObjectRef="DO_{i}"/>')
            elif k == 'dstore':
                out.append(f'<bpmn:dataStoreReference id="{i}" name="{lab}" dataStoreRef="DS_{m["store"]}"/>')
            elif k == 'ann':
                out.append(f'<bpmn:textAnnotation id="{i}"><bpmn:text>{lab}</bpmn:text></bpmn:textAnnotation>')
        for k, s in enumerate(seq):
            if nodes[s[0]]['pool'] == pk:
                nm = f' name="{esc(s[2])}"' if len(s) > 2 and s[2] else ''
                out.append(f'<bpmn:sequenceFlow id="Flow_{pid}_{k}"{nm} sourceRef="{s[0]}" targetRef="{s[1]}"/>')
        for k, (a, b) in enumerate(m.get('ann_links', [])):
            if nodes[a]['pool'] == pk:
                out.append(f'<bpmn:association id="Assoc_{pid}_{k}" sourceRef="{a}" targetRef="{b}"/>')
        out.append('</bpmn:process>')
        procs.append(''.join(out))

    coll = [f'<bpmn:collaboration id="Collab_{pid}">']
    for P in pools:
        coll.append(f'<bpmn:participant id="Part_{pid}_{P["key"]}" name="{esc(P["name"])}" processRef="Proc_{pid}_{P["key"]}"/>')
    for k, mf in enumerate(m.get('msg', [])):
        nm = f' name="{esc(mf[2])}"' if len(mf) > 2 and mf[2] else ''
        coll.append(f'<bpmn:messageFlow id="Msg_{pid}_{k}"{nm} sourceRef="{mf[0]}" targetRef="{mf[1]}"/>')
    coll.append('</bpmn:collaboration>')

    # ---- DI
    di = [f'<bpmndi:BPMNDiagram id="Diag_{pid}"><bpmndi:BPMNPlane id="Plane_{pid}" bpmnElement="Collab_{pid}">']

    def bounds(x, yy, w, h):
        return f'<dc:Bounds x="{x:.0f}" y="{yy:.0f}" width="{w:.0f}" height="{h:.0f}"/>'

    def wps(pts):
        return ''.join(f'<di:waypoint x="{x:.0f}" y="{yy:.0f}"/>' for x, yy in pts)

    for P in pools:
        di.append(f'<bpmndi:BPMNShape id="Part_{pid}_{P["key"]}_di" bpmnElement="Part_{pid}_{P["key"]}" isHorizontal="true">'
                  f'{bounds(X0, P["top"], width - X0, P["h"])}</bpmndi:BPMNShape>')
        for lk, lname, _ in P['lanes']:
            if lname:
                L = lanes[lk]
                di.append(f'<bpmndi:BPMNShape id="Lane_{pid}_{lk}_di" bpmnElement="Lane_{pid}_{lk}" isHorizontal="true">'
                          f'{bounds(X0 + LBL, L["top"], width - X0 - LBL, L["h"])}</bpmndi:BPMNShape>')
    for n in nodes.values():
        i = n['id']
        x, yy, w, h = geo[i]
        attrs, lab = '', ''
        if n['color']:
            f, s, lc = COL[n['color']]
            attrs = f' bioc:fill="{f}" bioc:stroke="{s}" color:background-color="{f}" color:border-color="{s}"'
            if lc:
                lab = f'<bpmndi:BPMNLabel color:color="{lc}"/>'
        if i in m.get('labtop', ()):
            lab = f'<bpmndi:BPMNLabel>{bounds(x + w / 2 - 50, yy - 30, 100, 26)}</bpmndi:BPMNLabel>'
        di.append(f'<bpmndi:BPMNShape id="{i}_di" bpmnElement="{i}"{attrs}>{bounds(x, yy, w, h)}{lab}</bpmndi:BPMNShape>')
    for k, s in enumerate(seq):
        route = s[3] if len(s) > 3 else None
        di.append(f'<bpmndi:BPMNEdge id="Flow_{pid}_{k}_di" bpmnElement="Flow_{pid}_{k}">{wps(seq_wp(s[0], s[1], route))}</bpmndi:BPMNEdge>')
    for k, mf in enumerate(m.get('msg', [])):
        di.append(f'<bpmndi:BPMNEdge id="Msg_{pid}_{k}_di" bpmnElement="Msg_{pid}_{k}">{wps(msg_wp(mf[0], mf[1], *(mf[3:5] if len(mf) > 3 else ())))}</bpmndi:BPMNEdge>')
    for k, (a, b) in enumerate(m.get('data', [])):
        aid = (f'DIA_{pid}_{k}' if nodes[a]['kind'] in ('dobj', 'dstore') else f'DOA_{pid}_{k}')
        di.append(f'<bpmndi:BPMNEdge id="{aid}_di" bpmnElement="{aid}">{wps(line_wp(a, b))}</bpmndi:BPMNEdge>')
    for k, (a, b) in enumerate(m.get('ann_links', [])):
        di.append(f'<bpmndi:BPMNEdge id="Assoc_{pid}_{k}_di" bpmnElement="Assoc_{pid}_{k}">{wps(line_wp(a, b))}</bpmndi:BPMNEdge>')
    di.append('</bpmndi:BPMNPlane></bpmndi:BPMNDiagram>')

    store = f'<bpmn:dataStore id="DS_{m["store"]}" name="{esc(m["store_name"])}"/>' if m.get('store') else ''
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
            'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
            'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" xmlns:bioc="http://bpmn.io/schema/bpmn/biocolor/1.0" '
            'xmlns:color="http://www.omg.org/spec/BPMN/non-normative/color/1.0" '
            f'id="Defs_{pid}" targetNamespace="https://sriborisud.local/bpmn" exporter="sriborisud-gen" exporterVersion="3">\n'
            + ''.join(coll) + '\n' + store + '\n' + '\n'.join(procs) + '\n' + ''.join(di) + '\n</bpmn:definitions>\n')


# ---------------------------------------------------------------- models
C1 = ('C', 'ลูกค้า', [('C', '', 130)])


def shop(*lns):
    return ('S', 'ร้านศรีบริสุทธิ์', list(lns))


O = ('O', 'เจ้าของร้าน', 150)
A = ('A', 'ผู้ช่วย', 150)
W = ('W', 'ช่างซัก', 130)
I = ('I', 'ช่างรีด', 130)
S = ('S', 'ระบบ', 150)

MODELS = []

# ---------- P1 As-Is (slide 5)
MODELS.append(dict(id='P1-as-is', title='P1 รับผ้าเข้า (As-Is)', store='book', store_name='เล่มรวมบิล',
    pools=[C1, shop(O, ('A', 'ผู้ช่วย', 160))],
    nodes=[
        ('c0', 'start', 'C', 0, 'มีผ้าจะซัก', None),
        ('c1', 'manual', 'C', 1, 'ส่งผ้าที่ร้าน', 'g'),
        ('c2', 'manual', 'C', 4, 'รับใบรับของ', 'g'),
        ('c3', 'end', 'C', 5, 'กลับบ้าน', None),
        ('a0', 'startM', 'A', 1, 'รับผ้ามา', None, -20),
        ('a1', 'manual', 'A', 2, 'ตรวจนับและคัดแยก', 'g', -20),
        ('o1', 'manual', 'O', 3, 'ประเมินวันรับและราคา', 'r'),
        ('o2', 'manual', 'O', 4, 'ขอเบอร์ เขียนบิลและใบรับของ', 'r'),
        ('a2', 'manual', 'A', 5, 'เขียนเลขบิลบนเสื้อผ้า', 'r', -20),
        ('a3', 'manual', 'A', 6, 'นำเข้าตู้ผ้ารอซัก', 'g', -20),
        ('a4', 'end', 'A', 7, 'ไป P2', None, -20),
        ('d1', 'dobj', 'O', 5, 'ใบรับของ (กระดาษ)', None, -32),
        ('d2', 'dstore', 'O', 5.55, 'เล่มรวมบิล', None, 30),
        ('d3', 'dobj', 'A', 5.6, 'เลขบิลบนเสื้อผ้า', None, 42),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('a0', 'a1'), ('a1', 'o1'), ('o1', 'o2'),
         ('o2', 'a2', '', 'VH'), ('a2', 'a3'), ('a3', 'a4')],
    msg=[('c1', 'a0', 'เสื้อผ้า'), ('o2', 'c2', 'ใบรับของ')],
    data=[('o2', 'd1'), ('o2', 'd2'), ('a2', 'd3')],
))

# ---------- P2 As-Is (slide 7)
MODELS.append(dict(id='P2-as-is', title='P2 ซักและตาก (As-Is)',
    pools=[shop(('A', 'ผู้ช่วย', 190), W)],
    nodes=[
        ('a0', 'startT', 'A', 0, 'เริ่มงานประจำวัน', None, -30),
        ('a1', 'manual', 'A', 1, 'เลือกงานของวันจากตู้รอซัก', 'r', -30),
        ('w1', 'manual', 'W', 2, 'นำเสื้อผ้าไปซัก', 'g'),
        ('a2', 'manual', 'A', 3, 'นำเสื้อผ้าไปตาก', 'g', -30),
        ('a3', 'end', 'A', 4, 'ผ้าอยู่บนราว', None, -30),
        ('d1', 'dobj', 'A', 0.45, 'เลขบิลบนเสื้อผ้า', None, 45),
    ],
    seq=[('a0', 'a1'), ('a1', 'w1'), ('w1', 'a2'), ('a2', 'a3')],
    data=[('d1', 'a1')],
))

# ---------- P3 As-Is (slide 8)
MODELS.append(dict(id='P3-as-is', title='P3 รีดและจัดเก็บ (As-Is)',
    pools=[shop(('A', 'ผู้ช่วย', 190), I)],
    nodes=[
        ('a0', 'start', 'A', 0, 'ผ้าอยู่บนราว', None, -30),
        ('gm', 'xor', 'A', 1, '', None, -30),
        ('a1', 'manual', 'A', 2, 'เดินไปจับดูว่าผ้าแห้งหรือยัง', 'r', -30),
        ('gs', 'xor', 'A', 3, 'แห้งหรือยัง?', None, -30),
        ('t1', 'catchT', 'A', 2, 'รอรอบถัดไป', None, 55),
        ('a2', 'manual', 'A', 4, 'เก็บจากราวส่งให้ช่างรีด', 'g', -30),
        ('i1', 'manual', 'I', 5, 'รีดผ้า', 'g'),
        ('a3', 'manual', 'A', 6, 'นำผ้าเสร็จเข้าตู้', 'r', -30),
        ('a4', 'end', 'A', 7, 'ผ้าเสร็จ (ไป P4)', None, -30),
    ],
    seq=[('a0', 'gm'), ('gm', 'a1'), ('a1', 'gs'), ('gs', 'a2', 'แห้ง'), ('gs', 't1', 'ยังไม่แห้ง', 'BL'),
         ('t1', 'gm', '', 'LV'), ('a2', 'i1'), ('i1', 'a3'), ('a3', 'a4')],
    labtop=['gs'],
))

# ---------- P4 As-Is (slide 9)
MODELS.append(dict(id='P4-as-is', title='P4 แจ้งลูกค้าและนัดรับ (As-Is)', store='book', store_name='เล่มรวมบิล',
    pools=[C1, shop(('O', 'เจ้าของร้าน', 210))],
    labtop=['c0'],
    nodes=[
        ('c0', 'startM', 'C', 2, 'ได้รับโทรแจ้ง', None),
        ('c1', 'manual', 'C', 3, 'โทรหรือทัก LINE แจ้งวันเวลามารับ', 'g'),
        ('c2', 'end', 'C', 4, 'รอไปรับ', None),
        ('o0', 'startT', 'O', 0, 'ก่อนร้านปิด', None, -20),
        ('o1', 'manual', 'O', 1, 'ตรวจตู้ว่าบิลใดครบ', 'r', -20),
        ('o2', 'manual', 'O', 2, 'ค้นเบอร์ แล้วโทรแจ้งลูกค้าทีละราย', 'r', -20),
        ('o3', 'catchM', 'O', 3, 'รอลูกค้าแจ้งวันมารับ', None, -20),
        ('o4', 'manual', 'O', 4, 'จดหรือจำว่าใครจะมาวันไหน', 'r', -20),
        ('o5', 'end', 'O', 5, 'รอวันมารับ (ไป P5)', None, -20),
        ('d1', 'dstore', 'O', 1.5, 'เล่มรวมบิล', None, 68),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('o0', 'o1'), ('o1', 'o2'), ('o2', 'o3'), ('o3', 'o4'), ('o4', 'o5')],
    msg=[('o2', 'c0', 'โทรแจ้งผ้าเสร็จ'), ('c1', 'o3', 'วันเวลามารับ')],
    data=[('d1', 'o2')],
))

# ---------- P5 As-Is (slide 10)
MODELS.append(dict(id='P5-as-is', title='P5 ส่งมอบและชำระเงิน (As-Is)',
    pools=[('C', 'ลูกค้า', [('C', '', 170)]), shop(O, A)],
    nodes=[
        ('c0', 'startT', 'C', 1, 'ถึงวันนัดรับ', None),
        ('c1', 'manual', 'C', 2, 'มาที่ร้าน ยื่นใบรับของ', 'g'),
        ('c2', 'manual', 'C', 4, 'จ่ายเงินสด/โอน', 'g'),
        ('c3', 'manual', 'C', 5, 'รับผ้าคืน', 'g'),
        ('c4', 'end', 'C', 6, 'กลับบ้าน', None),
        ('d1', 'dobj', 'C', 2.6, 'ใบรับของ (กระดาษ)', None, 30),
        ('o0', 'startT', 'O', 0, 'วันนัดรับ', None),
        ('o1', 'manual', 'O', 1, 'เตรียมบิลของวันนี้ ตรวจว่าผ้าพร้อม', 'r'),
        ('o2', 'catchM', 'O', 2, 'ลูกค้ามาถึง', None),
        ('a1', 'manual', 'A', 3, 'ค้นหาบิลและผ้าในตู้', 'r'),
        ('o3', 'manual', 'O', 4, 'รับเงิน ตรวจยอดโอนในแอปธนาคาร', 'g'),
        ('o4', 'manual', 'O', 5, 'ส่งมอบผ้า', 'g'),
        ('o5', 'end', 'O', 6, 'จบ', None),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('c3', 'c4'), ('o0', 'o1'), ('o1', 'o2'), ('o2', 'a1'),
         ('a1', 'o3'), ('o3', 'o4'), ('o4', 'o5')],
    msg=[('c1', 'o2', 'ใบรับของ'), ('c2', 'o3', 'เงิน'), ('o4', 'c3', 'ผ้า')],
    data=[('c1', 'd1')],
))

# ---------- P6 As-Is (slide 12)
MODELS.append(dict(id='P6-as-is', title='P6 ตอบคำถามสถานะผ้า (As-Is)', store='book', store_name='เล่มรวมบิล',
    pools=[C1, shop(('A', 'ผู้ช่วย', 210))],
    nodes=[
        ('c0', 'start', 'C', 0, 'อยากรู้ว่าผ้าเสร็จหรือยัง', None),
        ('c1', 'manual', 'C', 1, 'โทรหรือทัก LINE ถามสถานะ', 'g'),
        ('c2', 'catchM', 'C', 5, 'ได้รับคำตอบ', None),
        ('c3', 'end', 'C', 6, 'จบ', None),
        ('a0', 'startM', 'A', 1, 'ลูกค้าถาม', None, -20),
        ('a1', 'manual', 'A', 2, 'หยุดงานที่ทำอยู่', 'r', -20),
        ('a2', 'manual', 'A', 3, 'ค้นเลขบิลจากเล่ม', 'r', -20),
        ('a3', 'manual', 'A', 4, 'ค้นหาผ้าจากตู้ต่าง ๆ', 'r', -20),
        ('a4', 'manual', 'A', 5, 'แจ้งสถานะลูกค้า', 'g', -20),
        ('a5', 'end', 'A', 6, 'กลับไปทำงานต่อ', None, -20),
        ('d1', 'dstore', 'A', 2.5, 'เล่มรวมบิล', None, 68),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('a0', 'a1'), ('a1', 'a2'), ('a2', 'a3'), ('a3', 'a4'), ('a4', 'a5')],
    msg=[('c1', 'a0', 'คำถาม / เลขบิล'), ('a4', 'c2', 'สถานะ')],
    data=[('d1', 'a2')],
    labtop=['c2'],
))

# ---------- P7 As-Is (slide 13)
MODELS.append(dict(id='P7-as-is', title='P7 คิดค่าแรง (As-Is)',
    pools=[shop(('O', 'เจ้าของร้าน', 130), ('A', 'ผู้ช่วย', 150), ('W', 'ช่างซัก', 180), ('I', 'ช่างรีด', 180))],
    nodes=[
        ('w0', 'start', 'W', 0, 'ซักเสร็จ', None, -22),
        ('w1', 'manual', 'W', 1, 'จดจำนวนเสื้อผ้าที่ซัก', 'r', -22),
        ('w2', 'end', 'W', 2.2, 'จดแล้ว', None, -22),
        ('i0', 'start', 'I', 0, 'รีดเสร็จ', None, -22),
        ('i1', 'manual', 'I', 1, 'จดจำนวนเสื้อผ้าที่รีด', 'r', -22),
        ('i2', 'end', 'I', 2.2, 'จดแล้ว', None, -22),
        ('dw', 'dobj', 'W', 1.62, 'กระดาษจดจำนวน (ซัก)', None, 42),
        ('di', 'dobj', 'I', 1.62, 'กระดาษจดจำนวน (รีด)', None, 42),
        ('a0', 'startT', 'A', 3, 'สิ้นวัน', None),
        ('a1', 'manual', 'A', 4, 'ตรวจสอบจำนวนในแต่ละวัน', 'r'),
        ('o1', 'manual', 'O', 5, 'จ่ายค่าแรง', 'g'),
        ('o2', 'end', 'O', 6, 'จบ', None),
    ],
    seq=[('w0', 'w1'), ('w1', 'w2'), ('i0', 'i1'), ('i1', 'i2'), ('a0', 'a1'), ('a1', 'o1'), ('o1', 'o2')],
    data=[('w1', 'dw'), ('i1', 'di'), ('dw', 'a1'), ('di', 'a1')],
))

# ================= To-Be
DB = dict(store='db', store_name='Database')

# ---------- P1 To-Be (slide 16)
MODELS.append(dict(id='P1-to-be', title='P1 รับผ้าเข้า (To-Be)', **DB,
    pools=[('C', 'ลูกค้า', [('C', '', 180)]), shop(O, A, S)],
    nodes=[
        ('c0', 'start', 'C', 0, 'มีผ้าจะซัก', None, 25),
        ('c1', 'manual', 'C', 1, 'ส่งผ้าที่ร้าน', 'g', 25),
        ('c2', 'user', 'C', 5, 'ตรวจบิลใน LINE', 'y', 25),
        ('c3', 'user', 'C', 6, 'รับใบรับของใน LINE', 'y', 25),
        ('c4', 'end', 'C', 7, 'กลับบ้าน', None, 25),
        ('n1', 'ann', 'C', 7.1, 'ลูกค้าไม่มี LINE: รับใบรับสั้นพิมพ์ QR แทน', None, -52),
        ('a0', 'startM', 'A', 1, 'รับผ้ามา', None),
        ('a1', 'manual', 'A', 2, 'ตรวจนับและคัดแยก', 'g'),
        ('o1', 'user', 'O', 3, 'ค้นหาลูกค้าด้วยเบอร์ บันทึกข้อมูลผ้า', 'b'),
        ('s1', 'service', 'S', 4, 'เสนอวันนัดรับ และคิดยอด', 's'),
        ('o2', 'user', 'O', 5, 'ตรวจวันนัดและยอด ส่งบิลร่างให้ลูกค้า', 'b'),
        ('a2', 'user', 'A', 6, 'ติดป้าย สแกนผ้าเข้าช่องตู้รอซัก', 'b'),
        ('a3', 'end', 'A', 7, 'ไป P2', None),
        ('db', 'dstore', 'S', 3, 'Database', None),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('c3', 'c4'), ('a0', 'a1'), ('a1', 'o1'), ('o1', 's1'),
         ('s1', 'o2'), ('o2', 'a2'), ('a2', 'a3')],
    msg=[('c1', 'a0', 'เสื้อผ้า'), ('o2', 'c2', 'บิลร่าง (LINE)')],
    data=[('o1', 'db'), ('db', 's1')],
    ann_links=[('n1', 'c3')],
))

# ---------- P2 To-Be (slide 17)
MODELS.append(dict(id='P2-to-be', title='P2 ซักและตาก (To-Be)', **DB,
    pools=[shop(A, W, S)],
    nodes=[
        ('a0', 'startT', 'A', 0, 'เริ่มงานประจำวัน', None),
        ('s1', 'service', 'S', 1, 'แสดงคิวรอซัก เรียงตามวันนัด', 's'),
        ('a1', 'user', 'A', 2, 'หยิบผ้าจากช่องที่คิวบอก', 'b'),
        ('w1', 'user', 'W', 3, 'สแกนป้ายผ้า แล้วซัก', 'b'),
        ('a2', 'user', 'A', 4, 'ตาก สแกนราวและผ้าที่แขวน', 'b'),
        ('s2', 'service', 'S', 5, 'บันทึกสถานะและตำแหน่งผ้า', 's'),
        ('a3', 'end', 'A', 6, 'ผ้าอยู่บนราว', None),
        ('db1', 'dstore', 'S', 2, 'Database', None),
        ('db2', 'dstore', 'S', 6, 'Database', None),
    ],
    seq=[('a0', 's1'), ('s1', 'a1'), ('a1', 'w1'), ('w1', 'a2'), ('a2', 's2'), ('s2', 'a3')],
    data=[('db1', 's1'), ('s2', 'db2')],
))

# ---------- P3 To-Be (slide 18)
MODELS.append(dict(id='P3-to-be', title='P3 รีดและจัดเก็บ (To-Be)', **DB,
    pools=[shop(('A', 'ผู้ช่วย', 190), I, ('S', 'ระบบ', 190))],
    labtop=['gs'],
    nodes=[
        ('s0', 'start', 'S', 0, 'ผ้าอยู่บนราว', None, -25),
        ('s1', 'service', 'S', 1, 'แสดงรายการที่น่าจะแห้ง', 's', -25),
        ('gm', 'xor', 'A', 2, '', None, -30),
        ('a1', 'user', 'A', 3, 'จับดูผ้าตามรายการ', 'b', -30),
        ('gs', 'xor', 'A', 4, 'แห้งหรือยัง?', None, -30),
        ('t1', 'catchT', 'A', 3, 'รอรอบถัดไป', None, 55),
        ('a2', 'user', 'A', 5, 'สแกนชิ้นที่แห้ง ส่งเข้าคิวรีด', 'b', -30),
        ('i1', 'user', 'I', 6, 'รีด แล้วสแกนรีดเสร็จ', 'b'),
        ('a3', 'user', 'A', 7, 'สแกนเก็บเข้าช่องที่ระบบแนะนำ', 'b', -30),
        ('s2', 'end', 'S', 8, 'ผ้าเสร็จ (ไป P4)', None, -25),
        ('db1', 'dstore', 'S', 1, 'Database', None, 55),
        ('db2', 'dstore', 'S', 7, 'Database', None, 30),
    ],
    seq=[('s0', 's1'), ('s1', 'gm'), ('gm', 'a1'), ('a1', 'gs'), ('gs', 'a2', 'แห้ง'), ('gs', 't1', 'ยังไม่แห้ง', 'BL'),
         ('t1', 'gm', '', 'LV'), ('a2', 'i1'), ('i1', 'a3'), ('a3', 's2')],
    data=[('db1', 's1'), ('a3', 'db2')],
))

# ---------- P4 To-Be (slide 19 + owner call for non-LINE customers)
MODELS.append(dict(id='P4-to-be', title='P4 แจ้งลูกค้าและนัดรับ (To-Be)', **DB,
    pools=[C1, shop(O, ('S', 'ระบบ', 170))],
    nodes=[
        ('c0', 'startM', 'C', 2, 'ได้รับแจ้งเตือน', None),
        ('c1', 'user', 'C', 3, 'เลือกช่วงเวลามารับใน LINE', 'b'),
        ('c2', 'end', 'C', 4, 'รอไปรับ', None),
        ('s0', 'start', 'S', 0, 'ผ้าชิ้นสุดท้ายของบิลเสร็จ', None, -20),
        ('g1', 'xor', 'S', 1, 'ลูกค้ามี LINE?', None, -20),
        ('s1', 'send', 'S', 2, 'ส่ง LINE แจ้งผ้าพร้อมรับ', 's', -20),
        ('s2', 'catchM', 'S', 3, 'ลูกค้าเลือกช่วงเวลา', None, -20),
        ('s3', 'service', 'S', 4, 'บันทึกนัด เพิ่มเข้ารายการเตรียมผ้า', 's', -20),
        ('o1', 'user', 'O', 4, 'โทรแจ้งลูกค้าที่ไม่มี LINE แล้วบันทึกนัด', 'b'),
        ('g2', 'xor', 'S', 5, '', None, -20),
        ('s4', 'end', 'S', 6, 'รอมารับ (ไป P5)', None, -20),
        ('db', 'dstore', 'S', 4.6, 'Database', None, 50),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('s0', 'g1'), ('g1', 's1', 'มี'), ('g1', 'o1', 'ไม่มี', 'VH'), ('s1', 's2'),
         ('s2', 's3'), ('s3', 'g2'), ('o1', 'g2', '', 'LV'), ('g2', 's4')],
    msg=[('s1', 'c0', 'แจ้งผ้าพร้อม (LINE)'), ('c1', 's2', 'ช่วงเวลามารับ')],
    data=[('s3', 'db')],
    labtop=['c0'],
))

# ---------- P5 To-Be (slide 20)
MODELS.append(dict(id='P5-to-be', title='P5 ส่งมอบและชำระเงิน (To-Be)', **DB,
    pools=[('C', 'ลูกค้า', [('C', '', 150)]), shop(O, ('S', 'ระบบ', 190))],
    nodes=[
        ('c0', 'startT', 'C', 1, 'ถึงวันนัดรับ', None),
        ('c1', 'user', 'C', 3, 'มาที่ร้าน แสดง QR', 'b'),
        ('c2', 'manual', 'C', 5, 'จ่ายเงิน (โอนหรือเงินสด)', 'g'),
        ('c3', 'manual', 'C', 6, 'รับผ้า', 'g'),
        ('c4', 'end', 'C', 7, 'กลับบ้าน', None),
        ('n1', 'ann', 'C', 1.9, 'ไม่มี LINE: ใช้ QR บนใบรับสั้น', None, 40),
        ('s0', 'startT', 'S', 0, 'วันนัดรับ', None, -25),
        ('s1', 'service', 'S', 1, 'แสดงรายการเตรียมผ้าวันนี้', 's', -25),
        ('o1', 'user', 'O', 2, 'เตรียมผ้าตามรายการ กด "เตรียมแล้ว"', 'b'),
        ('o2', 'catchM', 'O', 3, 'ลูกค้ามาถึง', None),
        ('s2', 'service', 'S', 4, 'สร้าง QR PromptPay จากยอด', 's', -25),
        ('o3', 'catchM', 'O', 5, 'ได้รับเงิน', None),
        ('o4', 'user', 'O', 6, 'ตรวจเงิน กดยืนยันรับเงิน ส่งมอบผ้า', 'b'),
        ('s3', 'service', 'S', 7, 'บันทึกรับแล้วรายชิ้น ปิดบิล', 's', -25),
        ('s4', 'end', 'S', 8, 'ปิดบิล', None, -25),
        ('db1', 'dstore', 'S', 1, 'Database', None, 55),
        ('db2', 'dstore', 'S', 7, 'Database', None, 55),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('c3', 'c4'), ('s0', 's1'), ('s1', 'o1'), ('o1', 'o2'),
         ('o2', 's2'), ('s2', 'o3'), ('o3', 'o4'), ('o4', 's3'), ('s3', 's4')],
    msg=[('c1', 'o2', 'QR ใบรับของ'), ('s2', 'c2', 'QR PromptPay', 0, -30), ('c2', 'o3', 'เงิน'), ('o4', 'c3', 'ผ้า')],
    data=[('db1', 's1'), ('s3', 'db2')],
    ann_links=[('n1', 'c1')],
))

# ---------- P6 To-Be (slide 21)
MODELS.append(dict(id='P6-to-be', title='P6 ตอบคำถามสถานะผ้า (To-Be)', **DB,
    pools=[('C', 'ลูกค้า', [('C', '', 180)]), shop(('S', 'ระบบ', 190))],
    labtop=['c2'],
    nodes=[
        ('c0', 'start', 'C', 0, 'อยากรู้ว่าผ้าเสร็จหรือยัง', None, 25),
        ('c1', 'user', 'C', 1, 'ดูสถานะใน LINE', 'y', 25),
        ('c2', 'catchM', 'C', 3, 'ได้รับคำตอบ', None, 25),
        ('c3', 'end', 'C', 4, 'จบ', None, 25),
        ('n1', 'ann', 'C', 2.1, 'ลูกค้าที่โทรมา: ผู้ช่วยค้นในระบบด้วยเบอร์หรือเลขบิล', None, -52),
        ('s0', 'startM', 'S', 1, 'ขอสถานะทาง LINE', None, -25),
        ('s1', 'service', 'S', 2, 'แสดงสถานะรายชิ้น วันนัด ยอดชำระ', 's', -25),
        ('s2', 'end', 'S', 3.4, 'จบ', None, -25),
        ('db', 'dstore', 'S', 2.6, 'Database', None, 55),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('s0', 's1'), ('s1', 's2')],
    msg=[('c1', 's0', 'LINE'), ('s1', 'c2', 'สถานะ')],
    data=[('db', 's1')],
    ann_links=[('n1', 'c1')],
))

# ---------- P7 To-Be (slide 22)
MODELS.append(dict(id='P7-to-be', title='P7 คิดค่าแรง (To-Be)', **DB,
    pools=[shop(('O', 'เจ้าของร้าน', 130), ('S', 'ระบบ', 170), W, I)],
    nodes=[
        ('w0', 'start', 'W', 0, 'ซักเสร็จ', None),
        ('w1', 'user', 'W', 1, 'สแกนป้ายผ้าตอนซัก', 'b'),
        ('w2', 'end', 'W', 2, 'บันทึกแล้ว', None),
        ('i0', 'start', 'I', 0, 'รีดเสร็จ', None),
        ('i1', 'user', 'I', 1, 'สแกนป้ายผ้าตอนรีด', 'b'),
        ('i2', 'end', 'I', 2, 'บันทึกแล้ว', None),
        ('db', 'dstore', 'S', 2.6, 'Database', None, 40),
        ('s0', 'startT', 'S', 3, 'สิ้นวัน', None, -25),
        ('s1', 'service', 'S', 4, 'สรุปค่าแรงต่อคน', 's', -25),
        ('o1', 'manual', 'O', 5, 'จ่ายค่าแรง', 'g'),
        ('o2', 'end', 'O', 6, 'จบ', None),
    ],
    seq=[('w0', 'w1'), ('w1', 'w2'), ('i0', 'i1'), ('i1', 'i2'), ('s0', 's1'), ('s1', 'o1'), ('o1', 'o2')],
    data=[('w1', 'db'), ('i1', 'db'), ('db', 's1')],
))


if __name__ == '__main__':
    for m in MODELS:
        p = os.path.join(OUT, m['id'] + '.bpmn')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(build(m))
        print('wrote', p)
