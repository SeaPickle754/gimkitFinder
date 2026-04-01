from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import json
import requests
from webdriver_manager.firefox import GeckoDriverManager

class FirefoxBot:
    def __init__(self, headless=False):
        self.headless = headless
        self.driver = self._init_driver()
        self.wait = WebDriverWait(self.driver, 10)

    def _init_driver(self):
        firefox_options = Options()

        if self.headless:
            firefox_options.add_argument("--headless")

        firefox_options.set_preference("dom.webdriver.enabled", False)
        firefox_options.set_preference("useAutomationExtension", False)

        service = Service(GeckoDriverManager().install())

        driver = webdriver.Firefox(service=service, options=firefox_options)
        driver.maximize_window()

        return driver

    def open(self, url):
        self.driver.get(url)

    def find(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def click(self, by, value):
        element = self.wait.until(EC.element_to_be_clickable((by, value)))
        element.click()

    def type(self, by, value, text, clear=True):
        element = self.find(by, value)
        if clear:
            element.clear()
        element.send_keys(text)

    def quit(self):
        self.driver.quit()


if __name__ == "__main__":
    bot = FirefoxBot(headless=False)
    # open the website
    bot.open("https://gimkit.com/join")
    try:
        for i in range(0, 200):
            while 1:
                elem = bot.find(By.CSS_SELECTOR, ".sc-dntSTA.eowPqe")
                if elem:
                    print("Found element")
                    break
            pin = random.randint(100_000, 1_000_000)
            print(f"Trying Pin: {pin}")
            """
            elem.send_keys(pin)
            elem.send_keys(Keys.RETURN)
            elem.send_keys(Keys.RETURN)
            time.sleep(0.3)  # short delay to avoid hammering
            """


            payload = {"code": str(pin)}

            response = requests.post(
                "https://www.gimkit.com/api/matchmaker/find-info-from-code",
                data=payload
            )

            data = response.json()

            # the api returns 404 if game doesnt exist
            if data.get("code") == 404:
                continue

            print(f"!!!! Valid PIN found: {pin} !!!")

            # Now use Selenium
            elem.clear()
            elem.send_keys(pin)
            elem.send_keys(Keys.RETURN)

            time.sleep(1)

            name_entries = bot.driver.find_elements(By.ID, "player-name-input")

            if name_entries:
                name_entries[0].send_keys("The Big Kirk")
                name_entries[0].send_keys(Keys.RETURN)
                input("Press ENTER to continue.")
            """
            if(elem):
                print(f"pin worked lol {pin}")
                elem.send_keys("mom")
                elem.send_keys(Keys.RETURN)
                elem.send_keys(Keys.RETURN)
                while(1):
                    pass
            else:
                del elem
            """
    except KeyboardInterrupt:
        bot.quit()
        quit()
    # Example usage:
    # bot.click(By.ID, "login")
    # bot.type(By.NAME, "username", "myuser")