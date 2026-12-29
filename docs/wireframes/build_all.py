"""สร้าง wireframe ขาวดำของทุกหน้า (ตาม SYSTEM-SPEC §8) → all-pages.html
รัน: python3 docs/wireframes/build_all.py
"""
import re, pathlib

HERE = pathlib.Path(__file__).parent
CSS = re.search(r"<style>(.*?)</style>", (HERE / "wireframes.html").read_text(), re.S).group(1)
CSS += """
  .desk{width:960px;height:600px}
  .grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
  .grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
  .kpi{border:1.5px solid var(--k);border-radius:8px;padding:10px}
  .kpi b{font-size:22px;display:block}
  .tabs{display:flex;gap:6px;flex-wrap:wrap}
  .id{font:600 11px ui-monospace,monospace;background:var(--k);color:#fff;padding:1px 6px;border-radius:4px;margin-right:6px}
  .toc{columns:3;font-size:13px;color:var(--g1);margin-top:10px}
  .toc div{break-inside:avoid;padding:1px 0}
  .qr{width:110px;height:110px;border:1.5px solid var(--k);background:
      repeating-linear-gradient(90deg,#111 0 6px,#fff 6px 12px),repeating-linear-gradient(0deg,#111 0 6px,#fff 6px 12px);
      background-blend-mode:difference;opacity:.85}
  .bc{height:34px;background:repeating-linear-gradient(90deg,#111 0 2px,#fff 2px 4px,#111 4px 5px,#fff 5px 8px)}
  .sw{width:34px;height:18px;border:1.5px solid var(--k);border-radius:9px;position:relative}
  .sw::after{content:"";position:absolute;width:12px;height:12px;border-radius:50%;background:var(--k);top:1.5px;right:2px}
  .sw.off::after{left:2px;right:auto;background:var(--g3)}
  .station{border:1.5px solid var(--k);border-radius:10px;padding:14px 10px;text-align:center;font-weight:600}
"""

NAV = ["หน้าหลัก", "รับผ้าเข้า", "บิล", "เตรียมผ้าวันนี้", "ส่งมอบ", "รายการโทร",
       "ลูกค้า", "ตู้และราว", "ประเภทผ้า", "พนักงาน", "ค่าแรง", "ตั้งค่า"]


def desk(path, active, body, side=True, w=None):
    nav = "".join(f'<div class="{"on" if n == active else "it"}">{n}</div>' for n in NAV)
    sidebar = f'<div class="side"><div class="logo">ศรีบริสุทธิ์</div>{nav}<div class="it" style="margin-top:auto">ออกจากระบบ</div></div>' if side else ""
    style = f' style="width:{w}px"' if w else ""
    return (f'<div class="desk"{style}><div class="chrome"><i></i><i></i><i></i><span>{path}</span></div>'
            f'<div class="dwrap">{sidebar}<div class="main">{body}</div></div></div>')


def phone(title, body, foot="", right="", dark=None):
    f = f'<div class="foot">{foot}</div>' if foot else ""
    d = f'<div class="full">{dark}</div>' if dark else ""
    return (f'<div class="phone"><div class="notch"><i></i></div><div class="bar">{title}<span class="x">{right}</span></div>'
            f'<div class="body">{body}</div>{f}{d}</div>')


def step(sid, name, path, frame, note):
    return (f'<div class="step">{frame}<div class="cap"><span class="id">{sid}</span><b>{name}</b> '
            f'<code class="sm">{path}</code><br>{note}</div></div>')


def head(title, chip=""):
    return f'<div class="between"><div class="big">{title}</div>{chip}</div>'


def table(cols, rows, widths=None):
    th = "".join(f"<th>{c}</th>" for c in cols)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><tr>{th}</tr>{tr}</table>"


def inp(label, ph="", style=""):
    return f'<div style="{style}"><div class="lbl">{label}</div><div class="in">{ph}</div></div>'


S = []  # (section title, meta, [steps])

# ───────────────────────── FRONT OFFICE ─────────────────────────
fo = []
fo.append(step("FO-01", "เข้าระบบ", "/login", desk("/login", "", f"""
<div style="margin:auto;width:340px;display:flex;flex-direction:column;gap:12px">
  <div style="text-align:center"><div class="img" style="width:60px;height:60px;margin:0 auto 6px;border-radius:50%"></div>
  <div class="big">ศรีบริสุทธิ์ ซักแห้ง</div><div class="sm muted">Front Office · สำหรับเจ้าของร้าน</div></div>
  {inp("ชื่อผู้ใช้", "username")}{inp("รหัสผ่าน", "••••••••")}
  <div class="between sm"><span class="flex"><span class="opt" style="padding:0;border:none"><span class="rad"></span></span>จำเครื่องนี้</span><u>ลืมรหัสผ่าน?</u></div>
  <div class="btn p">เข้าสู่ระบบ</div>
  <div class="note">ผิดหลายครั้ง ล็อกชั่วคราว</div>
</div>""", side=False), "ชื่อผู้ใช้ + รหัสผ่าน · F01"))

fo.append(step("FO-02", "ลืมรหัสผ่าน", "/forgot-password", desk("/forgot-password", "", f"""
<div style="margin:auto;width:620px;display:flex;flex-direction:column;gap:14px">
  <div class="big">ตั้งรหัสผ่านใหม่</div>
  <div class="tabs"><span class="chip f">1 ชื่อผู้ใช้</span><span class="chip">2 รหัส OTP</span><span class="chip d">3 รหัสใหม่</span></div>
  <div class="grid3">
    <div class="box">{inp("ชื่อผู้ใช้", "username")}<div class="btn p" style="margin-top:8px">ส่ง OTP</div></div>
    <div class="box"><div class="lbl">OTP 6 หลัก (SMS ถึงเบอร์ ***-***-1234)</div>
      <div class="flex">{''.join('<div class="in" style="width:26px;padding:6px 0;text-align:center">_</div>' for _ in range(6))}</div>
      <div class="sm muted" style="margin-top:6px">ส่งใหม่ได้ใน 0:45</div></div>
    <div class="box" style="opacity:.55">{inp("รหัสใหม่", "••••")}{inp("ยืนยันรหัสใหม่", "••••", "margin-top:6px")}</div>
  </div>
  <u class="sm">‹ กลับไปหน้าเข้าระบบ</u>
</div>""", side=False), "3 ขั้นในหน้าเดียว · F01"))

fo.append(step("FO-03", "หน้าหลัก", "/", desk("/", "หน้าหลัก", f"""
{head("วันนี้ · วันพุธ __/__", '<div class="flex"><div class="btn s">ค้นบิล / ลูกค้า ⌘K</div><div class="btn p s">+ รับผ้าเข้า</div></div>')}
<div class="grid4">
  <div class="kpi"><span class="sm muted">รับเข้าวันนี้</span><b>— บิล</b><span class="sm muted">— ชิ้น</span></div>
  <div class="kpi"><span class="sm muted">ครบกำหนดวันนี้</span><b>— บิล</b><span class="sm muted">พร้อมแล้ว — · ยังไม่พร้อม —</span></div>
  <div class="kpi"><span class="sm muted">ลูกค้าแจ้งมารับ</span><b>— ราย</b><span class="sm muted">เตรียมแล้ว — / —</span></div>
  <div class="kpi"><span class="sm muted">รับเงินวันนี้</span><b>฿ —</b><span class="sm muted">— บิล</span></div>
</div>
<div class="grid3" style="flex:1">
  <div class="box"><div class="between"><b>ต้องทำ</b><span class="sm muted">กดเพื่อไป</span></div>
    <div class="between sm" style="margin-top:6px">บิลรอลูกค้ายืนยัน<span class="chip">—</span></div>
    <div class="between sm">ต้องโทรแจ้ง<span class="chip">—</span></div>
    <div class="between sm">ป้ายรอพิมพ์ใหม่<span class="chip">—</span></div>
    <div class="between sm">เกิน 30 วัน<span class="chip">—</span></div></div>
  <div class="box"><b>ผ้าในแต่ละขั้น</b>
    {''.join(f'<div class="between sm" style="margin-top:4px"><span style="width:70px">{s}</span><div class="line" style="flex:1;background:linear-gradient(90deg,#111 {p}%,#e6e6e6 {p}%)"></div><span>—</span></div>' for s, p in [("รับเข้า",40),("กำลังซัก",25),("ตาก",30),("รอรีด",55),("รอเก็บ",15),("พร้อมรับ",70)])}</div>
  <div class="box"><b>ลูกค้าจะมารับ (ตามเวลา)</b>
    {''.join(f'<div class="between sm" style="margin-top:6px"><span>{t} · บิล ____</span><span class="chip {c}">{s}</span></div>' for t, s, c in [("10:30","เตรียมแล้ว","f"),("11:00","ยังไม่เตรียม",""),("13:00","ยังไม่เตรียม",""),("13:30","ผ้าไม่ครบ","d")])}</div>
</div>""", ), "งานที่ต้องทำวันนี้ในหน้าเดียว · F21"))

fo.append(step("FO-04", "ลูกค้า", "/customers", desk("/customers", "ลูกค้า", f"""
{head("ลูกค้า", '<div class="btn p s">+ เพิ่มลูกค้า</div>')}
<div class="in" style="color:#111">🔍 พิมพ์เบอร์หรือชื่อ · ระบบเลือกวิธีค้นเอง</div>
{table(["ชื่อ","เบอร์","LINE","บิลที่ยังเปิด","มาล่าสุด",""],
       [["คุณตัวอย่าง ก","08x-xxx-1234",'<span class="chip">ผูกแล้ว</span>',"1","__/__","›"],
        ["คุณตัวอย่าง ข","09x-xxx-5678",'<span class="chip d">ยังไม่ผูก</span>',"0","__/__","›"],
        ["คุณตัวอย่าง ค","—",'<span class="chip">ผูกแล้ว</span>',"2","__/__","›"]])}
<div class="box" style="width:420px;margin-left:auto">
  <b>เพิ่มลูกค้าใหม่</b><div class="grid2" style="margin-top:6px">{inp("ชื่อ")}{inp("เบอร์")}</div>{inp("หมายเหตุ","","margin-top:6px")}
  <div class="note" style="margin-top:6px">เบอร์ซ้ำ → แสดงลูกค้าเดิมแทน ไม่สร้างใหม่</div></div>
"""), "ช่องค้นเดียว · ฟอร์มเพิ่ม · F03"))

fo.append(step("FO-05", "รายละเอียดลูกค้า", "/customers/[id]", desk("/customers/[id]", "ลูกค้า", f"""
{head("‹ คุณตัวอย่าง ก", '<div class="flex"><div class="btn s">แก้ไข</div><div class="btn s">รวมลูกค้าซ้ำ</div><div class="btn p s">+ รับผ้าเข้า</div></div>')}
<div class="grid3">
  <div class="box"><div class="lbl">ข้อมูล</div><b>08x-xxx-1234</b><div class="sm muted">หมายเหตุ: ชอบรีดแข็ง</div><div class="sm muted">ลูกค้าตั้งแต่ __/__/____</div></div>
  <div class="box"><div class="lbl">LINE</div><div class="flex"><div class="img" style="width:28px;height:28px;border-radius:50%"></div><b>ชื่อใน LINE</b></div><div class="sm muted">ผูกเมื่อ __/__ · ยืนยันเบอร์แล้ว</div></div>
  <div class="box"><div class="lbl">สรุป</div><div class="between sm">บิลทั้งหมด<b>—</b></div><div class="between sm">ยอดค้างชำระ<b>฿ —</b></div></div>
</div>
<b>บิลทั้งหมด</b>
{table(["เลขบิล","วันที่รับ","ชิ้น","วันนัด","สถานะ","ยอด"],
       [["____","__/__","6","__/__",'<span class="chip">กำลังทำ</span>',"฿ —"],
        ["____","__/__","4","__/__",'<span class="chip f">พร้อมรับ</span>',"฿ —"],
        ["____","__/__","3","__/__",'<span class="chip d">ปิดแล้ว</span>',"฿ —"]])}
"""), "ข้อมูล · LINE ที่ผูก · บิลทั้งหมด · F03"))

fo.append(step("FO-06", "รับผ้าเข้า (บิลร่าง)", "/intake", desk("/intake", "รับผ้าเข้า", f"""
{head("รับผ้าเข้า · บิลร่าง", '<span class="chip d">ยังไม่มีเลขบิล</span>')}
<div class="flex" style="align-items:flex-end">{inp("เบอร์โทรลูกค้า","08x-xxx-xxxx","flex:1")}
  <div class="box" style="flex:2;padding:7px 10px"><div class="between"><b>คุณตัวอย่าง ก</b><span class="chip">ผูก LINE แล้ว</span></div><div class="sm muted">บิลที่ยังเปิด 1 บิล</div></div>
  <div class="btn s">+ ลูกค้าใหม่</div></div>
{table(["#","ประเภทผ้า","จำนวน","ราคา/ชิ้น","หมายเหตุ","รวม",""],
       [["1",'<div class="in" style="padding:3px 7px;color:#111">เสื้อเชิ้ต ▾</div>',"3","—","คราบที่ปก","—","✕"],
        ["2",'<div class="in" style="padding:3px 7px;color:#111">กางเกงสแล็ค ▾</div>',"2","—","—","—","✕"],
        ["",'<span class="muted">+ เพิ่มแถว (Enter)</span>',"","","","",""]])}
<div class="flex" style="margin-top:auto;align-items:stretch">
  <div class="box" style="flex:1"><div class="lbl">วันนัดรับ (ระบบเสนอ)</div><div class="between"><b>__ / __ / ____</b><span class="sm muted">แก้ได้ ✎</span></div>
    <div class="note" style="margin-top:4px">คิดจากวันทำงานของประเภทผ้า + วันหยุดร้าน</div></div>
  <div class="box" style="flex:1"><div class="between"><span class="muted">จำนวน</span><b>5 ชิ้น</b></div><div class="between"><span class="muted">ยอดรวม</span><span class="big">฿ —</span></div></div>
  <div style="display:flex;flex-direction:column;gap:8px;width:190px"><div class="btn p">ให้ลูกค้าตรวจ →</div><div class="btn">บันทึกร่าง</div></div>
</div>"""), "ระบบคิดยอดและเสนอวันนัด · F07 F19"))

fo.append(step("FO-07", "โหมดลูกค้า (ยืนยันบิล)", "/intake/[billId]/confirm", desk("/intake/[billId]/confirm · โหมดลูกค้า", "", f"""
<div style="padding:8px 18px;display:flex;flex-direction:column;gap:12px;flex:1;font-size:16px">
{head('<span style="font-size:26px">กรุณาตรวจรายการผ้าของคุณ</span>', '<span class="sm muted">🔒 ปุ่มเจ้าของร้าน</span>')}
<div class="flex" style="align-items:stretch;gap:16px;flex:1">
  <div class="box" style="flex:1.4">{table(["รายการ","จำนวน","ราคา"],[["เสื้อเชิ้ต · คราบที่ปก","3","—"],["กางเกงสแล็ค","2","—"]])}
    <div class="between" style="margin-top:10px"><b>ยอดรวม</b><span style="font-size:28px;font-weight:700">฿ —</span></div>
    <div class="between"><b>วันนัดรับ</b><span style="font-size:20px;font-weight:700">__ / __ / ____</span></div></div>
  <div class="box" style="flex:1;font-size:13px"><b>เงื่อนไขของร้าน</b><ol style="padding-left:18px;margin:6px 0">
    <li>เกิน 30 วันและต้องซักใหม่ คิด 2 เท่า</li><li>ใบรับหายต้องรีบแจ้ง</li><li>ชดใช้ไม่เกิน 8 เท่าค่าซัก</li><li>ไม่มารับใน 1 เดือน ร้านไม่รับผิดชอบ</li></ol></div>
</div>
<div class="flex" style="gap:16px"><div class="btn" style="padding:16px;font-size:18px">ขอแก้ไข</div><div class="btn p" style="padding:16px;font-size:20px;flex:1.6">✓ ยืนยันรายการ</div></div>
</div>""", side=False), "หันจอให้ลูกค้า · ไม่มีเมนู · F08"))

fo.append(step("FO-08", "รายการบิล", "/bills", desk("/bills", "บิล", f"""
{head("บิล", "")}
<div class="flex"><div class="in" style="flex:1">🔍 เลขบิล / เบอร์ / ชื่อ</div><div class="in">วันที่ __/__ – __/__ ▾</div></div>
<div class="tabs"><span class="chip f">ทั้งหมด</span><span class="chip">รอยืนยัน</span><span class="chip">กำลังทำ</span><span class="chip">พร้อมรับ</span><span class="chip">รับบางส่วน</span><span class="chip">ปิดแล้ว</span><span class="chip">เกิน 30 วัน</span></div>
{table(["เลขบิล","ลูกค้า","รับเข้า","วันนัด","ชิ้น (พร้อม/ทั้งหมด)","สถานะ","ยอด",""],
       [["____","คุณ ก","__/__","__/__","3/6",'<span class="chip">กำลังทำ</span>',"฿ —","›"],
        ["____","คุณ ข","__/__","__/__","4/4",'<span class="chip f">พร้อมรับ</span>',"฿ —","›"],
        ["(ร่าง)","คุณ ค","__/__","__/__","0/2",'<span class="chip d">รอยืนยัน</span>',"฿ —","›"],
        ["____","คุณ ง","__/__","__/__","5/5",'<span class="chip f">พร้อมรับ · เกิน 30 วัน</span>',"฿ —","›"]])}
<div class="sm muted" style="margin-top:auto">หน้า 1 / — · ‹ ›</div>"""), "กรองตามสถานะ วันที่ · ค้นเลขบิล · F09"))

fo.append(step("FO-09", "รายละเอียดบิล", "/bills/[id]", desk("/bills/[id]", "บิล", f"""
{head("‹ บิล ____ · คุณ ก", '<div class="flex"><div class="btn s">ส่งใบรับของซ้ำ</div><div class="btn s">พิมพ์ป้าย</div><div class="btn p s">ส่งมอบ</div></div>')}
<div class="flex sm"><span class="chip">กำลังทำ</span><span class="muted">รับเข้า __/__ · นัด __/__ · ฿ — · ยืนยันบนจอ __/__ 10:12</span></div>
<div class="flex" style="align-items:stretch;flex:1">
  <div style="flex:1.5">{table(["ชิ้น","ประเภท","สถานะ","ตำแหน่ง","อัปเดต"],
       [["01","เสื้อเชิ้ต",'<span class="chip f">พร้อมรับ</span>',"C-02-05","__:__"],
        ["02","เสื้อเชิ้ต",'<span class="chip f">พร้อมรับ</span>',"C-02-05","__:__"],
        ["03","เสื้อเชิ้ต",'<span class="chip">รอรีด</span>',"—","__:__"],
        ["04","กางเกง",'<span class="chip">ตาก</span>',"R-03","__:__"],
        ["05","กางเกง",'<span class="chip">กำลังซัก</span>',"—","__:__"]])}</div>
  <div class="box" style="flex:1"><b>ประวัติ</b><div class="tl" style="margin-top:6px">
    <div class="s f"><i></i>__:__ ชิ้น 01 → พร้อมรับ · สมหญิง</div>
    <div class="s f"><i></i>__:__ ชิ้น 04 → ตาก · สมชาย</div>
    <div class="s f"><i></i>__:__ ส่งใบรับของเข้า LINE</div>
    <div class="s f"><i></i>__:__ ลูกค้ายืนยันบนจอ</div>
    <div class="s f"><i></i>__:__ สร้างบิลร่าง</div></div>
    <div class="note" style="margin-top:6px">ประวัติแก้ไม่ได้ · แก้ = เพิ่มรายการใหม่</div></div>
</div>"""), "รายชิ้น สถานะ ตำแหน่ง · ประวัติสแกน · F09"))

fo.append(step("FO-10", "พิมพ์ป้ายผ้า", "/bills/[id]/labels", desk("/bills/[id]/labels", "บิล", f"""
{head("พิมพ์ป้ายผ้า · บิล ____", '<div class="flex"><div class="btn s">พิมพ์ใบรับสั้น + QR</div><div class="btn p s">พิมพ์ทั้งหมด (5)</div></div>')}
<div class="tabs"><span class="chip f">ทุกชิ้น</span><span class="chip">เฉพาะที่ขอพิมพ์ใหม่ (1)</span></div>
<div class="grid4">{''.join(f'<div class="box" style="padding:8px"><div class="bc"></div><div class="between sm" style="margin-top:4px"><b>____-{i:02d}</b><span>{i}/5</span></div><div class="sm muted">{t} · นัด __/__</div></div>' for i, t in enumerate(["เชิ้ต","เชิ้ต","เชิ้ต","กางเกง","กางเกง"],1))}</div>
<div class="note">ป้ายละ 1 ชิ้น · บาร์โค้ด + เลขบิล + วันนัด · ไม่มีชื่อลูกค้า</div>"""), "พร้อมพิมพ์ · F09"))

fo.append(step("FO-11", "ส่งมอบ · ค้นบิล", "/pickup", desk("/pickup", "ส่งมอบ", f"""
{head("ส่งมอบผ้า", "")}
<div class="in" style="color:#111;padding:12px">🔍 เลขบิล / เบอร์ / ชื่อ · หรือสแกน QR ใบรับของ</div>
<b>ลูกค้าที่แจ้งมาวันนี้</b>
{table(["เวลา","ลูกค้า","บิล","ชิ้น","เตรียม",""],
       [["10:30","คุณ ก","____","4/6 พร้อม",'<span class="chip f">เตรียมแล้ว</span>',"เปิด ›"],
        ["11:00","คุณ ข","____","4/4 พร้อม",'<span class="chip">ยังไม่เตรียม</span>',"เปิด ›"],
        ["13:30","คุณ ง","____","5/5 พร้อม",'<span class="chip d">เลยเวลา</span>',"เปิด ›"]])}
<div class="note">ลูกค้าที่ไม่ได้แจ้ง (walk-in) ค้นจากช่องด้านบนได้ตามเดิม</div>"""), "เลือกจากรายการวันนี้ หรือค้น · F17"))

fo.append(step("FO-12", "ส่งมอบและรับเงิน", "/pickup/[billId]", desk("/pickup/[billId]", "ส่งมอบ", f"""
{head("‹ ส่งมอบ · บิล ____ · คุณ ก", '<span class="chip">มารับ 10:30</span>')}
<div class="flex" style="align-items:stretch;flex:1">
  <div style="flex:1.5">{table(["รับ","ชิ้น","ประเภท","สถานะ","ช่องที่เก็บ","ราคา"],
       [["☑","01","เชิ้ต",'<span class="chip f">พร้อมรับ</span>',"<b>C-02-05</b>","—"],
        ["☑","02","เชิ้ต",'<span class="chip f">พร้อมรับ</span>',"<b>C-02-05</b>","—"],
        ["☑","04","กางเกง",'<span class="chip f">พร้อมรับ</span>',"<b>C-01-11</b>","—"],
        ['<span class="muted">☐</span>',"05","กางเกง",'<span class="chip d">กำลังทำ</span>',"—","—"]])}
    <div class="note" style="margin-top:6px">ชิ้นที่ยังไม่พร้อมเลือกไม่ได้ · บิลยังเปิดพร้อมยอดค้าง</div></div>
  <div class="box" style="flex:1;display:flex;flex-direction:column;gap:8px">
    <div class="between"><span class="muted">รับวันนี้ 3 ชิ้น</span><span class="big">฿ —</span></div>
    <div class="tabs"><span class="chip f">โอน PromptPay</span><span class="chip">เงินสด</span></div>
    <div class="qr" style="margin:4px auto"></div><div class="sm muted" style="text-align:center">QR พร้อมยอด</div>
    <div class="btn p" style="margin-top:auto">ตรวจเงินแล้ว · ยืนยันรับ</div></div>
</div>"""), "เลือกชิ้นที่รับ · ยอด · QR · F17"))

fo.append(step("FO-13", "เตรียมผ้าวันนี้", "/prep", desk("/prep", "เตรียมผ้าวันนี้", f"""
{head("เตรียมผ้าวันนี้", '<div class="btn p s">+ บันทึกแทนลูกค้าที่โทรมา</div>')}
<div class="tabs"><span class="chip f">วันนี้ (—)</span><span class="chip">พรุ่งนี้ (—)</span></div>
{''.join(f'''<div class="box" style="padding:8px 10px"><div class="between"><div class="flex"><b>{t}</b><span>คุณ {n} · บิล ____</span><span class="chip d sm">{ch}</span></div>
<div class="flex"><span class="sm muted">{info}</span><span class="chip {cc}">{st}</span></div></div>
<div class="sm muted" style="margin-top:3px">ช่องที่เก็บ: {slots}</div></div>''' for t, n, ch, info, st, cc, slots in [
 ("10:30","ก","LINE","4/6 พร้อม · รับเฉพาะที่พร้อม","เตรียมแล้ว ✓","f","C-02-05 (2) · C-01-11 (1)"),
 ("11:00","ข","โทร","4/4 พร้อม","กด เตรียมแล้ว","","C-03-02 (4)"),
 ("13:00","จ","แชท","2/2 พร้อม","กด เตรียมแล้ว","","C-01-07 (2)"),
 ("13:30","ง","LINE","5/5 พร้อม","เลยเวลา","d","C-02-09 (5)")])}
<div class="note">ช่วง 30 นาที · จองแล้ว / สูงสุดต่อช่วงใช้ตัดสินใจให้ walk-in รอหรือไม่</div>"""), "เรียงตามเวลาที่ลูกค้าจะมา · F23"))

fo.append(step("FO-14", "รายการโทร", "/calls", desk("/calls", "รายการโทร", f"""
{head("ต้องโทรแจ้งลูกค้า", '<span class="sm muted">ลูกค้าที่ไม่ได้ผูก LINE</span>')}
<div class="tabs"><span class="chip f">ผ้าพร้อมรับ (—)</span><span class="chip">ค้างรับ (—)</span><span class="chip">ใกล้ 30 วัน (—)</span></div>
{table(["ลูกค้า","เบอร์","บิล","พร้อมตั้งแต่","ค้าง","โทรล่าสุด","บันทึกผล"],
       [["คุณ ข","09x-xxx-5678","____","__/__","3 วัน","—",'<span class="chip">รับสาย</span> <span class="chip">ไม่รับ</span> <span class="chip">นัดวันแล้ว</span>'],
        ["คุณ ฉ","08x-xxx-0000","____","__/__","12 วัน","__/__ ไม่รับ",'<span class="chip">รับสาย</span> <span class="chip">ไม่รับ</span> <span class="chip">นัดวันแล้ว</span>'],
        ["คุณ ช","06x-xxx-1111","____","__/__","27 วัน",'<b>ใกล้ 30 วัน</b>','<span class="chip">รับสาย</span> <span class="chip">ไม่รับ</span> <span class="chip">นัดวันแล้ว</span>']])}
<div class="box sm" style="width:420px"><b>นัดวันแล้ว →</b> เลือกวัน/ช่วงเวลา → เข้า “เตรียมผ้าวันนี้”</div>"""), "บันทึกผลการโทร · F15 F23"))

fo.append(step("FO-15", "ตู้และราว", "/storage", desk("/storage", "ตู้และราว", f"""
{head("ตู้และราว", '<div class="btn p s">+ เพิ่ม</div>')}
<div class="tabs"><span class="chip f">ตู้รอซัก (A)</span><span class="chip">ราวตาก (R)</span><span class="chip">ตู้ผ้าเสร็จ (C)</span></div>
<div class="grid3">{''.join(f'<div class="box"><div class="between"><b>{c}</b><span class="chip {cc}">{s}</span></div><div class="sm muted">{n} ช่อง · มีผ้า {u}</div><div class="line" style="margin:6px 0;background:linear-gradient(90deg,#111 {p}%,#e6e6e6 {p}%)"></div><div class="flex sm"><u>พิมพ์ป้ายช่อง</u><u>ปิดใช้งาน</u></div></div>' for c, n, u, p, s, cc in [("C-01",20,"12",60,"ใช้งาน",""),("C-02",20,"18",90,"ใช้งาน",""),("C-03",20,"3",15,"ใช้งาน",""),("C-04",20,"0",0,"ปิด","d")])}</div>
<div class="box" style="width:400px"><b>เพิ่มตู้ใหม่</b><div class="grid2" style="margin-top:6px">{inp("ประเภท","ตู้ผ้าเสร็จ ▾")}{inp("จำนวนช่อง","20")}</div><div class="note" style="margin-top:6px">ได้เลขถัดไป C-05 อัตโนมัติ · ปิดได้เมื่อไม่มีผ้า</div></div>"""), "3 ประเภท · เลขรันอัตโนมัติ · F10"))

fo.append(step("FO-16", "พิมพ์ป้ายช่อง", "/storage/[id]/labels", desk("/storage/[id]/labels", "ตู้และราว", f"""
{head("พิมพ์ป้ายช่อง · ตู้ C-01", '<div class="btn p s">พิมพ์ 20 ป้าย</div>')}
<div class="grid4">{''.join(f'<div class="box" style="padding:8px"><div class="bc"></div><b class="sm">C-01-{i:02d}</b></div>' for i in range(1, 13))}</div>
<div class="sm muted">… ถึง C-01-20</div>"""), "บาร์โค้ดทุกช่อง · F10"))

fo.append(step("FO-17", "ประเภทผ้าและราคา", "/catalog", desk("/catalog", "ประเภทผ้า", f"""
{head("ประเภทผ้าและราคา", '<div class="btn p s">+ เพิ่มประเภท</div>')}
{table(["ประเภท","ราคาตั้งต้น","เวลาตาก (นาที)","วันทำงาน","ใช้งาน",""],
       [["เสื้อเชิ้ต","—","—","—",'<span class="sw"></span>',"แก้ ✎"],
        ["กางเกงสแล็ค","—","—","—",'<span class="sw"></span>',"แก้ ✎"],
        ["สูท","—","—","—",'<span class="sw"></span>',"แก้ ✎"],
        ["ผ้าม่าน","—","—","—",'<span class="sw off"></span>',"แก้ ✎"]])}
<div class="note">ราคาว่างทั้งหมด รอร้านให้ข้อมูลจริง · แก้ราคาต้องกรอกรหัสผ่านซ้ำ · ราคาถูกล็อกที่ชิ้นผ้าตอนรับเข้า</div>"""), "ราคา เวลาตาก วันทำงาน · F06"))

fo.append(step("FO-18", "พนักงาน", "/staff", desk("/staff", "พนักงาน", f"""
{head("พนักงาน", '<div class="btn p s">+ เพิ่มพนักงาน</div>')}
{table(["ชื่อ","บทบาท","เครื่อง","ใช้ล่าสุด","สถานะ",""],
       [["สมชาย","ช่างซัก","มือถือ 2","__:__",'<span class="chip">ใช้งาน</span>',"›"],
        ["สมหญิง","ช่างรีด","มือถือ 3","__:__",'<span class="chip">ใช้งาน</span>',"›"],
        ["สมศรี","ผู้ช่วย","—","—",'<span class="chip d">ยังไม่ผูกเครื่อง</span>',"›"],
        ["สมปอง","ช่างซัก","มือถือ 4","__/__",'<span class="chip f">ล็อก (PIN ผิด)</span>',"›"]])}
<div class="note">ต้องกรอกรหัสผ่านเจ้าของร้านซ้ำก่อนแก้ข้อมูลพนักงาน</div>"""), "รายชื่อ บทบาท เครื่อง สถานะล็อก · F02"))

fo.append(step("FO-19", "รายละเอียดพนักงาน", "/staff/[id]", desk("/staff/[id]", "พนักงาน", f"""
{head("‹ สมชาย · ช่างซัก", '<div class="btn s">ปิดใช้งาน</div>')}
<div class="grid3">
  <div class="box">{inp("ชื่อ","สมชาย")}{inp("บทบาท","ช่างซัก ▾","margin-top:6px")}<div class="btn" style="margin-top:8px">บันทึก</div></div>
  <div class="box"><b>PIN</b><div class="sm muted">ตั้งล่าสุด __/__</div><div class="btn" style="margin-top:8px">ตั้ง PIN ใหม่</div><div class="btn" style="margin-top:6px">ปลดล็อก</div></div>
  <div class="box" style="text-align:center"><b>ผูกเครื่อง</b><div class="qr" style="margin:8px auto"></div><div class="sm muted">ให้พนักงานสแกนด้วยเครื่องของร้าน · หมดอายุใน 4:59</div></div>
</div>
{table(["เครื่อง","ผูกเมื่อ","ใช้ล่าสุด",""],[["มือถือ 2","__/__","__:__",'<u>ยกเลิกเครื่อง</u>'],["(สำรอง) มือถือ 9","__/__","หมดอายุ __:__",'<u>ยกเลิก</u>']])}"""), "PIN · ผูกเครื่องด้วย QR · F02"))

fo.append(step("FO-20", "ยอดงานและค่าแรง", "/payroll", desk("/payroll", "ค่าแรง", f"""
{head("ยอดงานและค่าแรง", '<div class="flex"><div class="in">งวด __/__ – __/__ ▾</div><div class="btn p s">ปิดงวด 🔒</div></div>')}
{table(["พนักงาน","ซัก","ตาก","รีด","เก็บ","ปรับ","รวมชิ้น","ค่าแรง"],
       [["สมชาย","—","—","—","—","+2","—","฿ —"],
        ["สมหญิง","—","—","—","—","0","—","฿ —"],
        ["สมศรี","—","—","—","—","−1","—","฿ —"],
        ["<b>รวม</b>","—","—","—","—","","<b>—</b>","<b>฿ —</b>"]])}
<div class="box" style="width:460px"><b>ปรับยอด</b><div class="grid3" style="margin-top:6px">{inp("พนักงาน","▾")}{inp("ขั้น","▾")}{inp("จำนวน","±")}</div>{inp("เหตุผล (บังคับ)","","margin-top:6px")}<div class="note" style="margin-top:6px">เพิ่มรายการแก้ ไม่ลบของเดิม · จ่ายเงินนอกระบบ</div></div>"""), "คน × ขั้น · ปรับพร้อมเหตุผล · F18"))

fo.append(step("FO-21", "ตั้งค่าร้าน", "/settings", desk("/settings", "ตั้งค่า", f"""
{head("ตั้งค่าร้าน", '<span class="sm muted">แก้ล่าสุดโดย เจ้าของร้าน __/__</span>')}
<div class="flex" style="align-items:stretch;flex:1">
  <div style="width:170px;display:flex;flex-direction:column;gap:4px" class="sm">
    <div class="opt on" style="padding:6px 8px">วันนัดรับ</div><div class="opt" style="padding:6px 8px">วันหยุดร้าน</div><div class="opt" style="padding:6px 8px">ช่วงเวลามารับ</div>
    <div class="opt" style="padding:6px 8px">การเตือน</div><div class="opt" style="padding:6px 8px">เงื่อนไขร้าน</div><div class="opt" style="padding:6px 8px">PromptPay</div>
    <div class="opt" style="padding:6px 8px">OTP / SMS</div><div class="opt" style="padding:6px 8px">ล็อกเครื่อง</div></div>
  <div class="box" style="flex:1;display:flex;flex-direction:column;gap:10px">
    <b>วันนัดรับ</b>
    <div class="grid2">{inp("วันทำงานตั้งต้น (ถ้าประเภทผ้าไม่ได้ตั้ง)","— วัน")}{inp("รับผ้าหลังเวลานี้ นับเป็นวันถัดไป","__:__")}</div>
    <div class="between"><span>เลื่อนวันนัดตามจำนวนงานค้าง</span><span class="sw off"></span></div>
    <div class="between"><span>ข้ามวันหยุดร้านอัตโนมัติ</span><span class="sw"></span></div>
    <div class="flex" style="margin-top:auto;justify-content:flex-end"><div class="btn s">ยกเลิก</div><div class="btn p s">บันทึก</div></div></div>
</div>"""), "แบ่งหมวด · บันทึกว่าใครแก้ · F19 F20"))

S.append(("Front Office", "เจ้าของร้าน · คอมพิวเตอร์ที่เคาน์เตอร์ · 21 หน้า", fo))

# ───────────────────────── BACK OFFICE ─────────────────────────
bo = []
bo.append(step("BO-01", "ผูกเครื่อง", "/scan/pair", phone("ผูกเครื่องนี้", """
<div class="sm muted">ทำครั้งเดียวต่อเครื่อง · ให้เจ้าของร้านเปิด QR ที่หน้าพนักงาน</div>
<div class="cam"><div class="tgt"></div><div class="t">ส่อง QR จากจอเจ้าของร้าน</div></div>
<div class="note">QR หมดอายุใน 5 นาที</div>""", '<div class="btn">ยกเลิก</div>'), "สแกน QR จากจอเจ้าของร้าน · F02"))

bo.append(step("BO-02", "ปลดล็อก", "/scan/unlock", phone("Back Office", """
<div style="text-align:center;margin-top:10px"><div class="img" style="width:64px;height:64px;border-radius:50%;margin:0 auto"></div><b>สมชาย (ช่างซัก)</b><div class="sm muted">เครื่องนี้ผูกกับคุณ</div></div>
<div style="text-align:center" class="muted">ใส่ PIN</div><div class="dots"><i class="f"></i><i class="f"></i><i></i><i></i></div>
<div class="pin" style="padding:0 26px"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div><div>7</div><div>8</div><div>9</div><div style="border:none"></div><div>0</div><div style="border:none;font-size:13px">ลบ</div></div>""",
 right="มือถือ 2"), "ชื่อเจ้าของเครื่อง + แป้น PIN · F02"))

bo.append(step("BO-03", "เลือกสถานี", "/scan", phone("สวัสดี สมชาย", """
<div class="grid2">
<div class="station">ซัก<div class="sm muted">คิว —</div></div><div class="station">ตาก<div class="sm muted">คิว —</div></div>
<div class="station">ตรวจแห้ง<div class="sm muted">น่าจะแห้ง —</div></div><div class="station">รีด<div class="sm muted">คิว —</div></div>
<div class="station">เก็บเข้าตู้<div class="sm muted">คิว —</div></div><div class="station" style="border-style:dashed">ขอพิมพ์ป้ายใหม่</div></div>
<div class="box between"><span>ยอดของฉันวันนี้</span><b>— ชิ้น ›</b></div>""", '<div class="btn">ล็อกเครื่อง</div>', "มือถือ 2"), "ซัก ตาก ตรวจแห้ง รีด เก็บ · F11"))

bo.append(step("BO-04", "สแกนตามสถานี (ตาก)", "/scan/[station]", phone("‹ สถานี: ตาก", """
<div class="box sm" style="padding:6px 10px"><div class="between"><span>① สแกนราว</span><b>R-03 ✓</b></div><div class="between"><span>② สแกนผ้าที่แขวน</span><b>4 ชิ้น</b></div></div>
<div class="cam" style="flex:0 0 220px"><div class="tgt" style="width:130px;height:130px"></div><div class="t">สแกนผ้าชิ้นต่อไป</div></div>
<div class="lbl">คิว (เรียงตามวันนัด)</div>
<div class="between sm"><span>____-03 เชิ้ต · นัด __/__</span><span class="muted">จาก A-01-04</span></div>
<div class="between sm"><span>____-01 สแล็ค · นัด __/__</span><span class="muted">จาก A-01-07</span></div>
<div class="between sm"><span>____-02 สูท · นัด __/__</span><span class="muted">จาก A-02-01</span></div>""",
 '<div class="btn">ย้อนกลับล่าสุด</div><div class="btn p">จบราวนี้</div>', "วันนี้ —"), "กล้อง · คิวพร้อมตำแหน่ง · ขั้นต่อไป · F11"))

bo.append(step("BO-05", "ผลการสแกน", "/scan/[station]", phone("สถานี: ตาก", "", "", "", """
<div class="ok">✓</div><div style="font-size:22px;font-weight:700">บันทึกแล้ว</div>
<div>____-03 เสื้อเชิ้ต → <b>ตาก</b> · ราว R-03</div><div class="sm" style="opacity:.75">มีเสียงยืนยัน · กลับกล้องเองใน 1 วิ</div>
<div style="border:1.5px solid #fff;border-radius:8px;padding:10px 18px;margin-top:12px">สแกนต่อ</div><div class="sm" style="text-decoration:underline;opacity:.75">ย้อนกลับรายการนี้</div>"""),
 "สำเร็จ = เต็มจอดำ · ไม่สำเร็จ = จอลายขวาง + เหตุผล · F11"))

bo.append(step("BO-06", "สแกนไม่สำเร็จ", "/scan/[station]", phone("สถานี: รีด", "", "", "", """
<div class="ok" style="font-size:40px">!</div><div style="font-size:20px;font-weight:700">ข้ามขั้น</div>
<div>____-05 ยังอยู่ขั้น <b>กำลังซัก</b> · ยังไม่ได้ตาก</div>
<div style="background:#fff;color:#111;border-radius:8px;padding:8px;width:100%;text-align:left;font-size:12px">เหตุผล (บังคับ)<div style="border:1.5px solid #111;border-radius:6px;height:28px;margin-top:4px"></div></div>
<div class="flex" style="width:100%"><div style="flex:1;border:1.5px solid #fff;border-radius:8px;padding:9px">ยกเลิก</div><div style="flex:1;background:#fff;color:#111;border-radius:8px;padding:9px;font-weight:700">ยืนยันข้าม</div></div>"""),
 "ข้ามขั้นต้องใส่เหตุผล · ออฟไลน์ = แจ้งว่าไม่บันทึก · F11"))

bo.append(step("BO-07", "รายการน่าจะแห้ง", "/scan/drying", phone("‹ ตรวจแห้ง", """
<div class="tabs"><span class="chip f">น่าจะแห้ง (—)</span><span class="chip">บนราวทั้งหมด</span></div>
""" + "".join(f'<div class="box" style="padding:8px 10px"><div class="between"><b>ราว {r}</b><span class="sm">{n} ชิ้น</span></div>' + "".join(f'<div class="between sm"><span>____-{i} {t}</span><span>{m} นาที</span></div>' for i, t, m in items) + "</div>" for r, n, items in [
    ("R-03", 3, [("03","เชิ้ต","95"),("01","สแล็ค","80"),("02","สูท","62")]),
    ("R-01", 2, [("04","เชิ้ต","70"),("06","เชิ้ต","65")])]) + """
<div class="note">คำนวณจากเวลาเท่านั้น · จับดูทุกครั้ง แล้วสแกนชิ้นที่แห้ง → รอรีด</div>""",
 '<div class="btn p">สแกนชิ้นที่แห้ง</div>'), "เรียงจากตากนานสุด · F12"))

bo.append(step("BO-08", "ยอดของฉัน", "/scan/me", phone("‹ ยอดของฉัน", """
<div class="tabs"><span class="chip f">วันนี้</span><span class="chip">งวดนี้</span></div>
<div class="kpi" style="text-align:center"><span class="sm muted">รวมวันนี้</span><b style="font-size:34px">—</b><span class="sm muted">ชิ้น</span></div>
<div class="between box"><span>ซัก</span><b>—</b></div><div class="between box"><span>ตาก</span><b>—</b></div>
<div class="between box"><span>รีด</span><b>—</b></div><div class="between box"><span>เก็บ</span><b>—</b></div>
<div class="note">นับเมื่อขั้นเสร็จ · ซักนับตอนผ้าเข้าราว</div>""", right="สมชาย"), "แยกขั้น วันนี้ / งวดนี้ · F11 F18"))

S.append(("Back Office", "ผู้ช่วย · ช่างซัก · ช่างรีด · มือถือของร้าน · ไม่แสดงชื่อและเบอร์ลูกค้า (PDPA) · 8 จอ", bo))

# ───────────────────────── CUSTOMER LIFF ─────────────────────────
cu = []
cu.append(step("CU-01", "ลงทะเบียน", "/register", phone("ลงทะเบียนลูกค้า", """
<div class="flex"><div class="img" style="width:40px;height:40px;border-radius:50%"></div><div class="sm muted">ข้อมูลจากโปรไฟล์ LINE</div></div>
<div><div class="lbl">ชื่อ</div><div class="in" style="color:#111">ชื่อใน LINE</div></div>
<div><div class="lbl">เบอร์โทร (ไม่บังคับ)</div><div class="in">08x-xxx-xxxx</div></div>
<div class="soft sm">ใส่เบอร์ → ส่ง OTP เพื่อเชื่อมกับประวัติเดิมที่ร้าน</div>
<div class="box sm" style="padding:8px">☐ ยอมรับเงื่อนไขการเก็บข้อมูลส่วนบุคคล <u>อ่าน</u></div>
<div class="lbl" style="margin-top:6px">ขั้นถัดไป: ใส่ OTP 6 หลัก</div>
<div class="flex">""" + "".join('<div class="in" style="width:34px;text-align:center;padding:6px 0">_</div>' for _ in range(6)) + "</div>",
 '<div class="btn p">ลงทะเบียน</div>', "LINE ✕"), "ชื่อ · เบอร์ · ยอมรับเงื่อนไข → OTP · F04"))

cu.append(step("CU-02", "ผูก LINE ผ่านบิล", "/link", phone("ผูก LINE กับบิล", """
<div class="box"><div class="between"><b>บิล ____</b><span class="sm muted">__/__</span></div><div class="sm muted">5 ชิ้น · นัด __/__</div></div>
<div>เพื่อยืนยันว่าเป็นเจ้าของบิล<br>กรุณาใส่ <b>เบอร์โทร 4 ตัวท้าย</b></div>
<div class="flex" style="justify-content:center">""" + "".join('<div class="in" style="width:44px;text-align:center;font-size:20px;padding:8px 0">_</div>' for _ in range(4)) + """</div>
<div class="note">ผูกแล้วจะได้แจ้งเตือนเมื่อผ้าพร้อม และดูสถานะได้เอง</div>""",
 '<div class="btn p">ยืนยัน</div>', "LINE ✕"), "เปิดจาก QR บนใบรับ · F05"))

cu.append(step("CU-03", "บิลของฉัน", "/status", phone("ศรีบริสุทธิ์ ซักแห้ง", """
<div class="flex"><div class="img" style="width:36px;height:36px;border-radius:50%"></div><div><b>สวัสดี คุณ ก</b><div class="sm muted">ยังไม่ได้รับ 2 บิล</div></div></div>
<div class="box"><div class="between"><b>บิล ____</b><span class="chip">กำลังทำ</span></div><div class="sm muted">6 ชิ้น · นัด __/__ · ฿ —</div>
<div class="line" style="margin-top:8px;background:linear-gradient(90deg,#111 50%,#e6e6e6 50%)"></div><div class="sm" style="margin-top:4px">พร้อมรับ 3/6</div></div>
<div class="box"><div class="between"><b>บิล ____</b><span class="chip f">พร้อมรับ</span></div><div class="sm muted">4 ชิ้น · นัด __/__ · ฿ —</div>
<div class="line" style="margin-top:8px;background:#111"></div><div class="sm" style="margin-top:4px">พร้อมรับ 4/4</div></div>
<div class="soft sm" style="text-align:center">ประวัติบิลที่รับแล้ว ›</div>""", "", "บัญชี ›"), "บิลที่ยังไม่รับ · สถานะรวม · F16"))

cu.append(step("CU-04", "รายละเอียดบิล", "/status/[billId]", phone("‹ บิล ____", """
<div class="box" style="padding:8px 10px"><div class="between"><span class="muted sm">นัดรับ</span><b>__/__/____</b></div><div class="between"><span class="muted sm">ยอดชำระ</span><b>฿ —</b></div></div>
<div class="lbl">สถานะรายชิ้น</div>
<div class="between sm"><span>เชิ้ต ชิ้น 1–3</span><span class="chip f">พร้อมรับ</span></div>
<div class="between sm"><span>สแล็ค ชิ้น 4–5</span><span class="chip">กำลังทำ</span></div>
<div class="between sm"><span>สูท ชิ้น 6</span><span class="chip d">รับแล้ว (ร้านรับผ้า)</span></div>
<div class="tl" style="margin-top:6px"><div class="s f"><i></i>รับผ้าแล้ว · __/__</div><div class="s f"><i></i>กำลังทำ</div><div class="s d"><i></i>พร้อมรับ</div></div>""",
 '<div class="btn p">แจ้งมารับผ้า</div>', "ใบรับ PDF"), "สถานะย่อ 3 ขั้น · ใบรับ PDF · F16"))

cu.append(step("CU-05", "แจ้งมารับผ้า", "/status/[billId]", phone("‹ แจ้งมารับผ้า", """
<div class="soft sm">ยังไม่เสร็จ 3 ชิ้น คาดว่าเสร็จ __/__</div>
<div class="opt on"><span class="rad"></span>รับเฉพาะชิ้นที่พร้อม (3)</div><div class="opt"><span class="rad"></span>รอรับทั้งบิล</div>
<div><div class="lbl">วันที่</div><div class="in" style="color:#111">วันนี้ __/__ ▾</div></div>
<div class="lbl">ช่วงเวลา</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px"><span class="chip d" style="text-align:center">10:00 เต็ม</span><span class="chip" style="text-align:center">10:30</span><span class="chip f" style="text-align:center">11:00</span><span class="chip" style="text-align:center">11:30</span></div>
<div class="note">ไม่บังคับจอง · ช่วงที่เต็มเลือกไม่ได้</div>""",
 '<div class="btn p">ยืนยัน มารับ 11:00</div>'), "เลือกชิ้นและช่วงเวลา · F23"))

cu.append(step("CU-06", "บัญชีของฉัน", "/account", phone("‹ บัญชีของฉัน", """
<div class="box"><div class="lbl">ข้อมูลที่ร้านเก็บ</div><div class="between sm"><span>ชื่อ</span><b>คุณ ก</b></div><div class="between sm"><span>เบอร์</span><b>08x-xxx-1234 ✓</b></div><div class="between sm"><span>ผูก LINE เมื่อ</span><b>__/__/____</b></div><div class="between sm"><span>ยอมรับเงื่อนไข</span><b>เวอร์ชัน __</b></div></div>
<div class="between box"><span>รับแจ้งเตือนทาง LINE</span><span class="sw"></span></div>
<div class="btn">ยกเลิกการผูก LINE</div>
<div class="soft sm">ต้องการลบข้อมูลทั้งหมด → ติดต่อร้าน (โทร / แชท)</div>"""), "PDPA · ยกเลิกการผูก · F22"))

S.append(("Customer App (LINE LIFF)", "ลูกค้า · มือถือ เปิดในแอป LINE · ไม่มีรหัสผ่าน · 6 จอ", cu))

# ───────────────────────── PAGE ─────────────────────────
toc = "".join(f'<div><b>{t}</b></div>' + "".join(
    "<div>{} · {}</div>".format(*re.search(r'<span class="id">(.*?)</span><b>(.*?)</b>', s).groups()) for s in steps)
    for t, _, steps in S)
secs = "".join(f'<section><h2>{t}</h2><div class="meta">{m}</div><div class="row">{"".join(steps)}</div></section>'
               for t, m, steps in S)
html = f"""<!doctype html><html lang="th"><head><meta charset="utf-8"><title>ศรีบริสุทธิ์ · Wireframe ทุกหน้า</title>
<style>{CSS}</style></head><body>
<header><h1>ศรีบริสุทธิ์ ซักแห้ง · Wireframe ทุกหน้า</h1>
<div class="sub">ขาวดำ · low-fidelity · ตาม SYSTEM-SPEC §8 (ไม่รวม F13 ที่ตัดออก และ /dev/qr) · ข้อมูลเป็นตัวอย่าง ราคา/จำนวนแสดง “—”</div>
<div class="legend"><span><span class="chip f">ดำ</span> ปุ่มหลัก / สถานะปัจจุบัน</span><span><span class="chip">ขอบดำ</span> ปุ่มรอง / ช่องกรอก</span><span><span class="chip d">เส้นประ</span> ยังไม่ถึง / เลือกไม่ได้</span></div>
<div class="toc">{toc}</div></header>{secs}</body></html>"""
(HERE / "all-pages.html").write_text(html)
print("screens:", sum(len(s) for _, _, s in S))
