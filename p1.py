import time
from contextlib import closing

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://the-internet.herokuapp.com"


def log(message: str) -> None:
    print(f"[LOG] {message}")


def task_1_context_menu(driver, wait) -> None:
    log("=== Завдання 1: Відкрити контекстне меню ===")
    driver.get(f"{BASE_URL}/context_menu")
    log("Відкрито сторінку Context Menu")

    box = wait.until(EC.presence_of_element_located((By.ID, "hot-spot")))
    log("Знайдено поле для правого кліку")

    ActionChains(driver).context_click(box).perform()
    log("Виконано правий клік по полю")

    alert = wait.until(EC.alert_is_present())
    alert_text = alert.text
    log(f"Знайдено alert з текстом: {alert_text}")

    alert.accept()
    log("Alert підтверджено")
    print()


def task_2_checkboxes(driver, wait) -> None:
    log("=== Завдання 2: Автоматизувати checkbox ===")
    driver.get(f"{BASE_URL}/checkboxes")
    log("Відкрито сторінку Checkboxes")

    checkboxes = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'input[type="checkbox"]'))
    )

    checkbox_1 = checkboxes[0]
    checkbox_2 = checkboxes[1]

    log(f"Початковий стан checkbox 1: {checkbox_1.is_selected()}")
    log(f"Початковий стан checkbox 2: {checkbox_2.is_selected()}")

    if not checkbox_1.is_selected():
        checkbox_1.click()
        log("Checkbox 1 був порожній -> активовано")

    if checkbox_2.is_selected():
        checkbox_2.click()
        log("Checkbox 2 був активний -> деактивовано")

    log(f"Кінцевий стан checkbox 1: {checkbox_1.is_selected()}")
    log(f"Кінцевий стан checkbox 2: {checkbox_2.is_selected()}")
    print()


def task_3_infinite_scroll(driver, wait) -> None:
    log("=== Завдання 3: Нескінченний скрол ===")
    driver.get(f"{BASE_URL}/infinite_scroll")
    log("Відкрито сторінку Infinite Scroll")

    last_height = driver.execute_script("return document.body.scrollHeight")
    log(f"Початкова висота сторінки: {last_height}")

    for i in range(1, 6):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        log(f"Прокрутка #{i} виконана")
        time.sleep(1)

        new_height = driver.execute_script("return document.body.scrollHeight")
        log(f"Висота після прокрутки #{i}: {new_height}")

        if new_height == last_height:
            log("Висота більше не змінюється, зупиняємо скрол")
            break

        last_height = new_height

    print()


def task_4_input_data(driver, wait) -> None:
    log("=== Завдання 4: Ввід даних ===")
    driver.get(f"{BASE_URL}/inputs")
    log("Відкрито сторінку Inputs")

    input_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="number"]'))
    )
    log("Знайдено поле вводу")

    input_field.send_keys("12345")
    log("Введено значення: 12345")

    time.sleep(1)
    current_value = input_field.get_attribute("value")
    log(f"Поточне значення в полі: {current_value}")

    input_field.send_keys(Keys.ARROW_UP)
    log("Натиснуто ARROW_UP")

    time.sleep(1)
    current_value = input_field.get_attribute("value")
    log(f"Значення після ARROW_UP: {current_value}")

    input_field.send_keys(Keys.ARROW_DOWN)
    log("Натиснуто ARROW_DOWN")

    time.sleep(1)
    current_value = input_field.get_attribute("value")
    log(f"Значення після ARROW_DOWN: {current_value}")

    print()


def task_5_dropdown(driver, wait) -> None:
    log("=== Завдання 5: Вибір елементів з випадаючого списку ===")
    driver.get(f"{BASE_URL}/dropdown")
    log("Відкрито сторінку Dropdown")

    dropdown_element = wait.until(
        EC.presence_of_element_located((By.ID, "dropdown"))
    )
    dropdown = Select(dropdown_element)
    log("Створено об'єкт Select для dropdown")

    dropdown.select_by_visible_text("Option 1")
    log("Обрано Option 1")
    time.sleep(1)
    log(f"Поточний обраний елемент: {dropdown.first_selected_option.text}")

    dropdown.select_by_visible_text("Option 2")
    log("Обрано Option 2")
    time.sleep(1)
    log(f"Поточний обраний елемент: {dropdown.first_selected_option.text}")

    print()


def main() -> None:

    with closing(webdriver.Chrome()) as driver:
        driver.implicitly_wait(3)
        driver.maximize_window()
        wait = WebDriverWait(driver, 10)

        task_1_context_menu(driver, wait)
        task_2_checkboxes(driver, wait)
        task_3_infinite_scroll(driver, wait)
        task_4_input_data(driver, wait)
        task_5_dropdown(driver, wait)

    log("done")


if __name__ == "__main__":
    main()