from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from contextlib import closing
import time

with closing(webdriver.Chrome()) as driver:
    print("Відкриваємо сторінку Drag and Drop...")
    driver.get("https://the-internet.herokuapp.com/drag_and_drop")
    driver.implicitly_wait(3)

    print("Знаходимо елементи A і B...")
    column_a = driver.find_element(By.ID, "column-a")
    column_b = driver.find_element(By.ID, "column-b")

    print("Поточний текст елементів:")
    print("A:", column_a.text)
    print("B:", column_b.text)

    print("Виконуємо drag and drop...")
    actions = ActionChains(driver)
    actions.drag_and_drop(column_a, column_b).perform()

    time.sleep(2)

    print("Перевіряємо результат...")
    column_a = driver.find_element(By.ID, "column-a")
    column_b = driver.find_element(By.ID, "column-b")

    print("Новий текст елементів:")
    print("A:", column_a.text)
    print("B:", column_b.text)

    print("Готово.")