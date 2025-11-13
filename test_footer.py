from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class TestFooter(unittest.TestCase):

    def setUp(self):
        service = Service(executable_path="geckodriver.exe")

        from selenium.webdriver.firefox.options import Options
        options = Options()
        options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"

        self.driver = webdriver.Firefox(service=service, options=options)
        self.driver.maximize_window()
        self.driver.get("https://only.digital/")

    def test_footer_existing(self):
        wait = WebDriverWait(self.driver, 10)

        ### Поиск футера
        footer = wait.until(EC.presence_of_element_located((By.TAG_NAME, "footer")))
        self.assertIsNotNone(footer, "Футер не найден на странице!")
        print("Футер найден.")

        ### Поиск email
        email = footer.find_elements(By.XPATH, ".//a[contains(@href, 'mailto:')]")
        ### Поиск телефона
        phone = footer.find_elements(By.XPATH, ".//a[contains(@href, 'tel:')]")

        has_contact = bool(email or phone)
        self.assertTrue(has_contact, "В футере не найдены контакты!")
        print("Контакты в футере найдены:")
        if email:
            print(f"{email[0].get_attribute('href')}")
        if phone:
            print(f"{phone[0].get_attribute('href')}")

        ###Поиск кнопки "Начать проект"
        start_project_btn = footer.find_elements(By.XPATH,
                                                     ".//a | .//button | .//input[@type='submit'] | .//*[contains(text(), 'Начать проект') or contains(text(), 'начать проект')]")
        self.assertTrue(start_project_btn, "Кнопка 'Начать проект' не найдена в футере!")
        print(f"Кнопка 'Начать проект' найдена")

    def tearDown(self):
        if hasattr(self, 'driver') and self.driver:
            try:
                self.driver.quit()
            except Exception as e:
                print(f"Ошибка при закрытии браузера: {e}")
            finally:
                import os
                import psutil
                for proc in psutil.process_iter(['pid', 'name']):
                    try:
                        if proc.name() in ['firefox.exe', 'geckodriver.exe']:
                            proc.terminate()
                            proc.wait(timeout=3)
                            print(f"Принудительно завершён: {proc.name()} (PID: {proc.pid})")
                    except (psutil.NoSuchProcess, psutil.TimeoutExpired):
                        pass


if __name__ == "__main__":
    unittest.main()