from selenium import webdriver
from selenium.webdriver.common.by import By
from contextlib import closing

with closing(webdriver.Chrome()) as driver:
    print("Відкриваємо сторінку...")
    driver.get("https://the-internet.herokuapp.com/")
    driver.implicitly_wait(3)

    print("Шукаємо всі посилання <a>...")
    links = driver.find_elements(By.TAG_NAME, "a")

    print("\nСписок елементів:")
    for link in links:
        text = link.text.strip()
        href = link.get_attribute("href")

        if text and href:
            print(f"{text} - {href}")