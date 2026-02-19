from selenium.webdriver import Chrome
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

user = "standard_user"
password = "secret_sauce"
name = "david"
last_name = "suarez"
zip_code = "1234"

def main():
    service = Service(ChromeDriverManager().install())
    option = webdriver.ChromeOptions()
    #option.add_argument("--headless")
    option.add_argument("--window-size=1280,720")
    driver = Chrome(service=service, options=option)    
    driver.get("https://www.saucedemo.com")
    
    #login
    user_input = driver.find_element(By.ID, "user-name")
    user_input.send_keys(user)

    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys(password)

    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    #buys
    button1 = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    button2 = driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light")
    button1.click()
    button2.click() 
    time.sleep(5)
    #buy car
    driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys(name)
    driver.find_element(By.ID, "last-name").send_keys(last_name)
    driver.find_element(By.ID, "postal-code").send_keys(zip_code)
    time.sleep(5)
    driver.find_element(By.ID, "continue").click()
    driver.find_element(By.ID, "finish").click()

    time.sleep(10)
    driver.quit()

if __name__ == "__main__":
    main()
