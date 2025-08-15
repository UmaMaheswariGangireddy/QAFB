from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
serv_obj=Service(r"C:\Users\MAHI\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver=webdriver.Chrome(service=serv_obj)
driver.get("https://www.facebook.com/")
driver.find_element(By.NAME,"email").clear()
driver.find_element(By.NAME,"email").send_keys("umamaheswari06@gmail.com")
time.sleep(4)
driver.find_element(By.ID,"pass").clear()
driver.find_element(By.ID,"pass").send_keys("Uma2003$")
time.sleep(3)
# driver.find_element(By.NAME,"login").click()
# time.sleep(3)
driver.find_element(By.LINK_TEXT,"Forgotten password?").click()
time.sleep(3)
if "Forgotten" in driver.title:
    print("Test Case is Passed")
else:
    print("Test Case is Failed")
driver.close()