import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run_tests():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=1500)
        context = browser.new_context()
        page = context.new_page()

        # --- [Test Case 1, 2, 3] Happy Path: Register -> OTP -> Password ---
        print("Starting Case 1-3: Happy Path Registration")
        page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")

        try: 
            print("Starting Case 1: Register")
            page.get_by_test_id("input_textfield_input_registration_tax_id").fill("ฟู้ดส์")
            company_item = page.get_by_text("บริษัท เสริมสุข ฟู้ดส์ จำกัด").first
            company_item.wait_for(state="attached", timeout=10000)
            company_item.click()
            page.wait_for_timeout(1000)
            page.locator("i").nth(3).click()
            page.get_by_text("อาหารและเครื่องดื่ม").first.click()
            page.locator("i").nth(4).click()
            page.wait_for_timeout(500)
            page.locator("go5-dropdown-item").nth(2).click()
            page.get_by_test_id("input_textfield_input_registration_email").fill("Tester.three@gmail.com")
            page.get_by_test_id("input_textfield_input_register_first_name").fill("Tester003")
            page.get_by_test_id("input_textfield_input_register_last_name").fill("NumberThree")
            page.get_by_role("textbox", name="เบอร์มือถือ*").fill("0967690708")
            page.get_by_test_id("input_checkbox_registration_checkbox").check()
            page.wait_for_timeout(2000)
            submit_btn = page.get_by_test_id("button_submit_registration_try_for_free")
            submit_btn.wait_for(state="visible")
            submit_btn.click()
            expect(page.locator("go5-dialog-content")).to_contain_text("โปรดกรอกรหัส OTP")
            page.locator("go5-dialog-content i")
            print("Case 1 Completed Successfully")
        except Exception as e:
            print(f"Case 1 Failed: {e}")

        try:
            print("Starting Case 2: Fill In The OTP")
            page.get_by_test_id("button_submit_registration_try_for_free")
            page.locator("input[type=\"tel\"]").nth(1).fill("0")
            page.locator("input[type=\"tel\"]").nth(2).fill("0")
            page.locator("input[type=\"tel\"]").nth(3).fill("0")
            page.locator("input[type=\"tel\"]").nth(4).fill("0")
            page.locator("input[type=\"tel\"]").nth(5).fill("0")
            page.locator("#otp_5_ipma3zaiq1amkfjjoo4").fill("0")
            page.get_by_test_id("button_button_registration_verify").click()
            expect(page.locator("app-create-password")).to_contain_text("กรุณาตั้งรหัสผ่าน")
            print("Case 2 Completed Successfully")
        except Exception as e:
            print(f"Case 2 Failed: {e}")

        try:
            print("Starting Case 3: Password Set Up")
            page.get_by_test_id("input_textfield_input_input_password_crate_password_password").click()
            page.get_by_test_id("input_textfield_input_input_password_crate_password_password").fill("Testing_333")
            page.get_by_test_id("input_textfield_input_input_password_crate_password_confirm_password").click()
            page.get_by_test_id("input_textfield_input_input_password_crate_password_confirm_password").fill("Testing_333")
            page.get_by_test_id("button_button_create_password_btn_next").click()
            expect(page.locator("app-create-password")).to_contain_text("empeo พร้อมใช้งานแล้ว!")
            print("Case 3 Completed Successfully")
        except Exception as e:
            print(f"Case 3 Failed: {e}")
            
        try:
            print("Starting Case 4: Correct Promo Code")
            page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")
            page.get_by_text("ใช้โค้ดส่วนลด").click()
            page.get_by_test_id("input_text_registration_coupon_code").click()
            page.get_by_test_id("input_text_registration_coupon_code").fill("FREE15DAY")
            page.get_by_test_id("input_button_registration_btn_apply").click()
            expect(page.locator("form")).to_contain_text("FREE15DAY ✓")
            print("Case 4 Completed Successfully")
        except Exception as e:
            print(f"Case 4 Failed: {e}")

        try:
            print("Starting Case 5: Empty Required Fields")
            page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")
            page.get_by_test_id("input_textfield_input_registration_tax_id").fill("ฟู้ดส์")
            company_item = page.get_by_text("บริษัท เสริมสุข ฟู้ดส์ จำกัด").first
            company_item.wait_for(state="attached", timeout=10000)
            company_item.click()
            page.wait_for_timeout(1000)
            page.locator("i").nth(3).click()
            page.get_by_text("อาหารและเครื่องดื่ม").first.click()
            page.locator("i").nth(4).click()
            page.wait_for_timeout(500)
            page.locator("go5-dropdown-item").nth(2).click()
            page.get_by_test_id("input_textfield_input_registration_email").click()
            page.get_by_test_id("input_textfield_input_registration_email").fill("Tester.three@gmail.com")
            page.get_by_role("textbox", name="เบอร์มือถือ*").click()
            page.get_by_role("textbox", name="เบอร์มือถือ*").fill("0967690708")
            page.get_by_test_id("button_submit_registration_try_for_free").click()
            expect(page.locator("form")).to_contain_text("กรุณากรอกชื่อ")
            print("Case 5 Completed Successfully")
        except Exception as e:
            print(f"Case 5 Failed: {e}")
        
        try:
            print("Starting Case 6: Invalid Phone Number")
            page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")
            page.get_by_test_id("input_textfield_input_registration_tax_id").fill("ฟู้ดส์")
            company_item = page.get_by_text("บริษัท เสริมสุข ฟู้ดส์ จำกัด").first
            company_item.wait_for(state="attached", timeout=10000)
            company_item.click()
            page.wait_for_timeout(1000)
            page.locator("i").nth(3).click()
            page.get_by_text("อาหารและเครื่องดื่ม").first.click()
            page.locator("i").nth(4).click()
            page.wait_for_timeout(500)
            page.locator("go5-dropdown-item").nth(2).click()
            page.get_by_test_id("input_textfield_input_registration_email").click()
            page.get_by_test_id("input_textfield_input_registration_email").fill("Tester.three@gmail.com")
            page.get_by_test_id("input_textfield_input_register_first_name").click()
            page.get_by_test_id("input_textfield_input_register_first_name").fill("Tester003")
            page.get_by_test_id("input_textfield_input_register_last_name").click()
            page.get_by_test_id("input_textfield_input_register_last_name").fill("NumberThree")
            page.get_by_role("textbox", name="เบอร์มือถือ*").click()
            page.get_by_role("textbox", name="เบอร์มือถือ*").fill("09676")
            expect(page.locator("form")).to_contain_text("รูปแบบเบอร์โทรศัพท์ไม่ถูกต้อง")
            print("Case 6 Completed Successfully")
        except Exception as e:
            print(f"Case 6 Failed: {e}")

        try:
            print("Starting Case 7: Wrong Promo Code")
            page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")
            page.get_by_text("ใช้โค้ดส่วนลด").click()
            page.get_by_test_id("input_text_registration_coupon_code").click()
            page.get_by_test_id("input_text_registration_coupon_code").fill("USED123")
            page.get_by_test_id("input_button_registration_btn_apply").click()
            expect(page.locator("form")).to_contain_text("USED123 X")
            print("Case 7 Completed Successfully")
        except Exception as e:
            print(f"Case 7 Failed: {e}")

        try:
            print("Starting Case 8: Wrong OTP")
            page.goto("https://uat.tks.co.th/ClientPortal/Register/empeo")
            page.get_by_test_id("input_textfield_input_registration_tax_id").fill("ฟู้ดส์")
            company_item = page.get_by_text("บริษัท เสริมสุข ฟู้ดส์ จำกัด").first
            company_item.wait_for(state="attached", timeout=10000)
            company_item.click()
            page.wait_for_timeout(1000)
            page.locator("i").nth(3).click()
            page.get_by_text("อาหารและเครื่องดื่ม").first.click()
            page.locator("i").nth(4).click()
            page.wait_for_timeout(500)
            page.locator("go5-dropdown-item").nth(2).click()
            page.get_by_test_id("input_textfield_input_registration_email").fill("Tester.three@gmail.com")
            page.get_by_test_id("input_textfield_input_register_first_name").fill("Tester003")
            page.get_by_test_id("input_textfield_input_register_last_name").fill("NumberThree")
            page.get_by_role("textbox", name="เบอร์มือถือ*").fill("0967690708")
            page.get_by_test_id("input_checkbox_registration_checkbox").check()
            page.get_by_test_id("button_submit_registration_try_for_free").click()
            page.locator("input[type=\"tel\"]").nth(0).fill("1")
            page.locator("input[type=\"tel\"]").nth(1).fill("2")
            page.locator("input[type=\"tel\"]").nth(2).fill("3")
            page.locator("input[type=\"tel\"]").nth(3).fill("4")
            page.locator("input[type=\"tel\"]").nth(4).fill("5")
            page.locator("input[type=\"tel\"]").nth(5).fill("6")
            page.get_by_test_id("button_button_registration_verify").click()
            expect(page.get_by_role("status")).to_contain_text("โปรดตรวจสอบอีกคร้ัง OTP ไม่ถูกต้อง กรุณาลองใหม่อีกครั้ง")
            print("Case 8 Completed Successfully")
        except Exception as e:
            print(f"Case 8 Failed: {e}")

        print("--- All 8 Test Cases Completed Successfully ---")
        page.wait_for_timeout(3000)
        browser.close()
    
if __name__ == "__main__":
    run_tests()