import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class WikipediaFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.FirefoxOptions()
        options.page_load_strategy = 'eager' 
        
        self.driver = webdriver.Firefox(options=options)
        self.driver.maximize_window()
        self.driver.set_page_load_timeout(15) # Таймаут 15 секунд
        self.wait = WebDriverWait(self.driver, 10)
        
        self.base_url = "https://ru.wikipedia.org/"
        self.driver.get(self.base_url)

    def tearDown(self):
        # Закрываем браузер после каждого теста
        self.driver.quit()

    # 1. Проверка заголовка страницы
    def test_01_page_title(self):
        self.assertIn("Википедия", self.driver.title, "Заголовок страницы не содержит 'Википедия'")

    # 2. Проверка видимости объектов (Логотип)
    def test_02_logo_is_visible(self):
        logo = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "mw-logo")))
        self.assertTrue(logo.is_displayed(), "Логотип сайта не отображается")

    # 3. Переход по ссылке (Клик по "Создать учётную запись" в шапке)
    def test_03_navigate_to_create_account(self):
        create_acc_link = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Создать учётную запись']")))
        create_acc_link.click()
        
        self.assertIn("auth.wikimedia.org", self.driver.current_url, "Переход на страницу регистрации не удался")

    # 4. Заполнение текстового поля (Поиск)
    def test_04_fill_search_input(self):
        search_input = self.wait.until(EC.presence_of_element_located((By.NAME, "search")))
        search_input.send_keys("Python (язык программирования)")
        self.assertEqual(search_input.get_attribute("value"), "Python (язык программирования)", "Текст в поле не совпадает")

    # 5. Эмуляция нажатия на кнопку (Искать)
    def test_05_click_search_button(self):
        search_input = self.wait.until(EC.presence_of_element_located((By.NAME, "search")))
        search_input.send_keys("Selenium")
        search_input.send_keys(Keys.RETURN)
        
        heading = self.wait.until(EC.visibility_of_element_located((By.ID, "firstHeading")))
        self.assertIn("Selenium", heading.text, "Статья про Selenium не открылась")

    # 6. Очистка текстового поля
    def test_06_clear_search_input(self):
        search_input = self.wait.until(EC.presence_of_element_located((By.NAME, "search")))
        search_input.send_keys("Ошибочный текст")
        search_input.clear() # Метод для очистки поля
        self.assertEqual(search_input.get_attribute("value"), "", "Поле поиска не очистилось")

    # 7. Переход на страницу авторизации
    def test_07_click_login_button(self):
        login_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Войти')]")))
        login_btn.click()
        self.assertIn("auth.wikimedia.org", self.driver.current_url, "Не перешли на страницу авторизации")

    # 8. Проверка видимости подвала (скроллинг)
    def test_08_footer_visibility(self):
        footer = self.wait.until(EC.presence_of_element_located((By.ID, "footer")))
        self.driver.execute_script("arguments[0].scrollIntoView();", footer)
        self.assertTrue(footer.is_displayed(), "Футер не виден на странице")

    # 9. Проверка наличия приветственного текста
    def test_09_welcome_text_exists(self):
        welcome_element = self.wait.until(EC.visibility_of_element_located((By.ID, "Добро_пожаловать_в_Википедию,")))
        self.assertTrue(welcome_element.is_displayed(), "Приветственный блок не найден")

    def test_10_navigate_to_privacy_policy(self):

        privacy_link = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Политика конфиденциальности")))
        
        self.driver.execute_script("arguments[0].scrollIntoView();", privacy_link)
        privacy_link.click()
        
        self.assertIn("privacy", self.driver.current_url.lower(), "Переход к политике конфиденциальности не удался")

if __name__ == "__main__":
    unittest.main()