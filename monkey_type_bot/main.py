'''MONKEYTYPE BOT USING SELENIUM'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pyautogui
import time


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException



pyautogui.FAILSAFE = True
WPM = 244
OVERHEAD = 0.00336 #this is the extra delay that comes from the python script (i calculated)
DELAY = max(0, 12 / WPM - OVERHEAD)

options = webdriver.ChromeOptions()
options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=options)
driver.get('https://monkeytype.com')
driver.maximize_window()


try:
    cookie_button = WebDriverWait(driver,3).until(EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space(.)='reject non-essential']")
    ))
    cookie_button.click()
except TimeoutException:
    print("BUTTON NOT FOUND")

width, height = pyautogui.size()
pyautogui.click(width//2, height//2) #click in the centre
time.sleep(1)


button = driver.find_element(
    By.XPATH, "//button[@data-ui-variant='text' and normalize-space(.)='15']"
) #gpt helped me with finding the xpath
button.click()
time.sleep(3)

while True:
    letters = driver.find_elements(By.CSS_SELECTOR, '.word.active letter') #each individual letter
    word = ''.join(letter.get_attribute('data-char') for letter in letters)
    if not word:
        break

    pyautogui.write(word + ' ', interval=DELAY)
    
