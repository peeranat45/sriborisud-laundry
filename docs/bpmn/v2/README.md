# BPMN 2.0 · As-Is / To-Be (ฉบับสัญลักษณ์เต็ม)

ไฟล์ `.bpmn` มาตรฐาน BPMN 2.0 (OMG / ISO 19510) เปิดได้ด้วย bpmn.io, Camunda Modeler, Visual Paradigm และเครื่องมือที่รองรับ BPMN 2.0 XML

| ไฟล์ | กระบวนการ |
|---|---|
| P0-to-be.bpmn | ลงทะเบียน / ผูก LINE (กระบวนการใหม่) |
| P1-as-is.bpmn · P1-to-be.bpmn | รับผ้าเข้า |
| P2-as-is.bpmn · P2-to-be.bpmn | ซักและตาก |
| P3-as-is.bpmn · P3-to-be.bpmn | ตรวจแห้ง รีด และจัดเก็บ |
| P4-as-is.bpmn · P4-to-be.bpmn | แจ้งลูกค้าและนัดรับ |
| P5-as-is.bpmn · P5-to-be.bpmn | ส่งมอบและชำระเงิน |
| P6-as-is.bpmn · P6-to-be.bpmn | ตอบคำถามสถานะผ้า |
| P7-as-is.bpmn · P7-to-be.bpmn | คิดค่าแรง |

เปิด `viewer.html` ในเบราว์เซอร์เพื่อดูทุกแผนภาพ (ไม่ต้องต่ออินเทอร์เน็ต)

**สัญลักษณ์ที่ใช้** pool ลูกค้าแยกจาก pool ร้าน · lane ตามบทบาท · message flow · timer / message event · exclusive gateway · manual / user / service / business rule task · data object · data store · text annotation

**สี** As-Is: เทา = ทำด้วยมือ · แดง = ปัญหา | To-Be: เทา = ไม่เปลี่ยน · ฟ้า = ปรับปรุง · เขียว = ระบบทำแทน · เหลือง = ใหม่ · ขอบเขียวเข้ม = ผ่าน LINE (สีใช้ส่วนขยาย bioc / BPMN color ของ bpmn.io)
