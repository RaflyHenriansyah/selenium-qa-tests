import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By

@allure.feature('Authentication')
@allure.story('Login')
class TestLoginWithAllure:

    @allure.title('Login dengan kredensial valid')
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description('Verifikasi bahwa user dapat login dengan email dan password yang benar')
    def test_login_valid(self):
        
        # 1. ATUR OPTIONS BROWSER (Persis seperti Subbab 5.4 di PDF)
        options = webdriver.ChromeOptions()
        options.add_argument('--start-maximized')
        
        # PINTU OTOMATIS: Jika berjalan di server GitHub (CI), aktifkan Headless
        if os.getenv('CI'):
            options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-gpu')
        
        # Inisialisasi webdriver Chrome
        driver = webdriver.Chrome(options=options)
        
        try:
            # 2. JALANKAN SKENARIO PENGUJIAN
            with allure.step('Buka halaman login'):
                driver.get("https://www.saucedemo.com/")

            with allure.step('Masukkan kredensial valid'):
                driver.find_element(By.ID, "user-name").send_keys("standard_user")
                driver.find_element(By.ID, "password").send_keys("secret_sauce")

            with allure.step('Klik tombol Login'):
                driver.find_element(By.ID, "login-button").click()

            with allure.step('Verifikasi login berhasil'):
                product_title = driver.find_element(By.CLASS_NAME, "title").text
                assert product_title == "Products"
                
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name='login_success',
                    attachment_type=allure.attachment_type.PNG
                )
                
        finally:
            # Selesai pengujian, tutup browser (Sama seperti yield d & d.quit() di PDF)
            driver.quit()