import time
import re
from unicodedata import name


from playwright.sync_api import Page, expect, sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://mscs-qa.mckesson.com/CustomerCenter/MckessonWebStore.html?customerType=ONCL")
    page.get_by_label('Username').fill("AUTO_TST01")
    # page.wait_for_timeout(5000)
    page.get_by_role('button', name='Next').click()
    # page.wait_for_timeout(5000)
    page.get_by_label('Password').fill("Mck@2026")
    page.get_by_role('button', name='Sign In').click()
    page.wait_for_timeout(20000)
    a=page.locator('//div[@class="GCBJD-JDOUD GCBJD-JDPUD"]').inner_text()
    page.locator('//div[@class="GCBJD-JDOUD GCBJD-JDPUD"]').click()
    page.locator('//div[@id="0010102174"]').click()
    page.get_by_text('Select', exact=True).click()
    page.wait_for_timeout(5000)
    expect(page.locator('//div[@class="GCBJD-JDOUD GCBJD-JDPUD"]')).to_have_text("0010102174")
    print("Account is", a )
    print("Updated Account is", page.locator('//div[@class="GCBJD-JDOUD GCBJD-JDPUD"]').inner_text())
    page.get_by_role('textbox', name='Search Products/NDC #/UDI #').fill("5502210")
    page.locator('.GCBJD-JDKUD.icon-margin-n-align.GCBJD-JDKUD-up').click()
    page.locator('//tr[td[normalize-space()="5502210"]]//input[@type="text"]').fill("2")
    page.locator('(//span[text()="Add to Cart"])[2]').click()
    page.get_by_text('Proceed to Checkout', exact=True).click()
    page.locator("div[class='pymnt-pnl'] div[class='GCBJD-JDA-D'] input[type='text']").fill("20260406PO")
    page.locator("div[class='GCBJD-JDA-D GCBJD-JDF-D'] input[type='text']").fill("20260406POS")
    page.locator("button[class='ord-ckout-btn']").click()
    page.locator("button[class='ord-ckout-btn']").click()
    page.get_by_role("button", name="Yes, Confirm").click()
    SalesOrder=page.locator("#order_confirmation_id").inner_text()
    print("Sales Order is", SalesOrder)
    page.wait_for_timeout(5000)

    # expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()

