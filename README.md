# Empeo Registration Automation Testing 🚀

โปรเจกต์ทดสอบระบบลงทะเบียนอัตโนมัติ (Automated Testing) ของเว็บไซต์ Empeo (UAT Environment) โดยใช้ **Playwright** และ **Python** ครอบคลุมทั้งหมด 8 Scenarios

## 📋 รายละเอียดของ Test Cases
1. **Case 1-3 (Happy Path):** ทดสอบการลงทะเบียนข้อมูลบริษัทจนถึงการตั้งรหัสผ่านสำเร็จ
2. **Case 4:** ทดสอบการใช้ Promo Code ที่ถูกต้อง (`FREE15DAY`)
3. **Case 5:** ทดสอบกรณีไม่กรอกข้อมูลในช่องที่จำเป็น (Field Validation)
4. **Case 6:** ทดสอบกรณีกรอกเบอร์โทรศัพท์ในรูปแบบที่ไม่ถูกต้อง
5. **Case 7:** ทดสอบการใช้ Promo Code ที่ไม่ถูกต้องหรือหมดอายุ
6. **Case 8:** ทดสอบกรณีกรอกรหัส OTP ผิด

## 🛠 เครื่องมือที่ใช้ (Tech Stack)
* **Language:** Python 3.14
* **Framework:** Playwright (Python Sync API)
* **Browser:** Chromium (Google Chrome)

## 🚀 วิธีการติดตั้งและรันโปรเจกต์

### 1. ติดตั้ง Library ที่จำเป็น
เปิด Terminal แล้วพิมพ์คำสั่ง:
```bash
pip install playwright
playwright install chromium

### 2. วิธีรันการทดสอบ
พิมพ์คำสั่งใน Terminal: python test_empeo.py
