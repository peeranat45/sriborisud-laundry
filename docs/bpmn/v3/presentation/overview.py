"""BPMN level-0 overview (value chain as BPMN): P1-P5 main flow, P6-P7 support, as collapsed sub-processes.

Run: python3 overview.py  -> writes P0-overview.bpmn
"""
import os
import generate_presentation as g

g.TASKS['sub'] = 'subProcess'   # collapsed sub-process (bpmn-js draws the [+] marker)

M = dict(id='P0-overview', title='ภาพรวมกระบวนการ (As-Is)', store='paper', store_name='กระดาษจดยอดงาน',
    pools=[('C', 'ลูกค้า', [('C', '', 200)]),
           g.shop(('X', 'กระบวนการสนับสนุน', 220), ('M', 'กระบวนการหลัก', 150))],
    nodes=[
        # customer
        ('c0', 'start', 'C', 0, 'มีผ้าจะซัก', None, -40),
        ('c1', 'manual', 'C', 1, 'นำผ้ามาส่ง', 'g', -40),
        ('c2', 'catchM', 'C', 5, 'ได้รับแจ้งผ้าเสร็จ', None, -40),
        ('c3', 'manual', 'C', 6, 'มารับผ้าและชำระเงิน', 'g', -40),
        ('c4', 'end', 'C', 7, 'นำผ้ากลับบ้าน', None, -40),
        ('c5', 'start', 'C', 1.4, 'อยากรู้สถานะผ้า', None, 50),
        ('c6', 'manual', 'C', 2, 'โทรหรือทัก LINE ถาม', 'g', 50),
        ('c7', 'catchM', 'C', 3, 'ได้รับคำตอบ', None, 50),
        ('c8', 'end', 'C', 4, 'จบ', None, 50),
        # main process
        ('m0', 'startM', 'M', 1, 'ลูกค้านำผ้ามาส่ง', None),
        ('p1', 'sub', 'M', 2, 'P1 รับผ้าเข้า', 'g'),
        ('p2', 'sub', 'M', 3, 'P2 ซักและตาก', 'g'),
        ('p3', 'sub', 'M', 4, 'P3 รีดและจัดเก็บ', 'g'),
        ('p4', 'sub', 'M', 5, 'P4 แจ้งลูกค้าและนัดรับ', 'g'),
        ('p5', 'sub', 'M', 6, 'P5 ส่งมอบและชำระเงิน', 'g'),
        ('m9', 'end', 'M', 7, 'ลูกค้านำผ้ากลับ', None),
        # support processes
        ('x0', 'startM', 'X', 2, 'ลูกค้าถามสถานะ', None, -45),
        ('p6', 'sub', 'X', 3, 'P6 ตอบคำถามสถานะผ้า', 'g', -45),
        ('x1', 'end', 'X', 4, 'ตอบแล้ว', None, -45),
        ('x2', 'startT', 'X', 2, 'สิ้นวัน', None, 55),
        ('p7', 'sub', 'X', 3, 'P7 คิดค่าแรง', 'g', 55),
        ('x3', 'end', 'X', 4.4, 'จ่ายค่าแรงแล้ว', None, 55),
        ('d1', 'dobj', 'X', 3.62, 'กระดาษจดยอดงาน', None, 0),
    ],
    seq=[('c0', 'c1'), ('c1', 'c2'), ('c2', 'c3'), ('c3', 'c4'), ('c5', 'c6'), ('c6', 'c7'), ('c7', 'c8'),
         ('m0', 'p1'), ('p1', 'p2'), ('p2', 'p3'), ('p3', 'p4'), ('p4', 'p5'), ('p5', 'm9'),
         ('x0', 'p6'), ('p6', 'x1'), ('x2', 'p7'), ('p7', 'x3')],
    msg=[('c1', 'm0', 'เสื้อผ้า'), ('p4', 'c2', 'โทรแจ้ง'), ('c3', 'p5', 'ใบรับของ + เงิน', -25, -25),
         ('p5', 'c3', 'ผ้า', 25, 25), ('c6', 'x0', 'คำถาม'), ('p6', 'c7', 'สถานะ')],
    data=[('p2', 'd1'), ('p3', 'd1'), ('d1', 'p7')],
    labtop=['c2', 'c7'],
)

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'P0-overview.bpmn')
    open(out, 'w', encoding='utf-8').write(g.build(M))
    print('wrote', out)
