import time
from contextlib import closing

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


def log(message: str) -> None:
    print(f"[LOG] {message}")


def wait_and_click(driver, wait, by, value) -> None:
    element = wait.until(EC.element_to_be_clickable((by, value)))
    element.click()


def wait_and_type(driver, wait, by, value, text: str) -> None:
    element = wait.until(EC.visibility_of_element_located((by, value)))
    element.clear()
    element.send_keys(text)


def login(driver, wait) -> None:
    log("=== Вхід на сайт ===")
    driver.get(BASE_URL)
    log("Відкрито сайт SauceDemo")

    wait_and_type(driver, wait, By.ID, "user-name", "standard_user")
    log("Введено username")

    wait_and_type(driver, wait, By.ID, "password", "secret_sauce")
    log("Введено password")

    wait_and_click(driver, wait, By.ID, "login-button")
    log("Натиснуто кнопку Login")

    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    log(f"Поточна сторінка: {title}")
    print()


def view_each_product(driver, wait) -> None:
    log("=== Перегляд кожного товару ===")

    items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
    total_items = len(items)
    log(f"Знайдено товарів: {total_items}")

    for i in range(total_items):
        items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
        product_name = items[i].text
        log(f"Відкриваємо товар #{i + 1}: {product_name}")

        items[i].click()

        detail_title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_details_name"))
        ).text
        log(f"Відкрито сторінку товару: {detail_title}")

        time.sleep(1)
        wait_and_click(driver, wait, By.ID, "back-to-products")
        log("Повернулись до списку товарів")

    print()


def add_two_products(driver, wait) -> None:
    log("=== Додавання двох товарів у кошик ===")

    wait_and_click(driver, wait, By.ID, "add-to-cart-sauce-labs-backpack")
    log("Додано товар: Sauce Labs Backpack")

    wait_and_click(driver, wait, By.ID, "add-to-cart-sauce-labs-bike-light")
    log("Додано товар: Sauce Labs Bike Light")

    cart_badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
    log(f"Кількість товарів у кошику: {cart_badge}")
    print()


def open_cart(driver, wait) -> None:
    log("=== Перехід до кошика ===")
    wait_and_click(driver, wait, By.CLASS_NAME, "shopping_cart_link")
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    log(f"Поточна сторінка: {title}")
    print()


def remove_one_product(driver, wait) -> None:
    log("=== Видалення одного товару з кошика ===")

    wait_and_click(driver, wait, By.ID, "remove-sauce-labs-bike-light")
    log("Видалено товар: Sauce Labs Bike Light")

    cart_items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item")))
    log(f"Товарів залишилось у кошику: {len(cart_items)}")
    print()


def checkout_remaining_product(driver, wait) -> None:
    log("=== Оформлення і підтвердження замовлення ===")

    wait_and_click(driver, wait, By.ID, "checkout")
    log("Натиснуто Checkout")

    wait_and_type(driver, wait, By.ID, "first-name", "Yaroslav")
    log("Введено First Name")

    wait_and_type(driver, wait, By.ID, "last-name", "Fashevskyi")
    log("Введено Last Name")

    wait_and_type(driver, wait, By.ID, "postal-code", "76000")
    log("Введено Postal Code")

    wait_and_click(driver, wait, By.ID, "continue")
    log("Натиснуто Continue")

    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    log(f"Поточна сторінка: {title}")

    wait_and_click(driver, wait, By.ID, "finish")
    log("Натиснуто Finish")

    complete_header = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    ).text
    log(f"Підтвердження замовлення: {complete_header}")
    print()


def back_to_home(driver, wait) -> None:
    log("=== Перехід на головну сторінку ===")
    wait_and_click(driver, wait, By.ID, "back-to-products")
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    log(f"Поточна сторінка: {title}")
    print()


def logout(driver, wait) -> None:
    log("=== Вихід із сайту через Logout ===")

    wait_and_click(driver, wait, By.ID, "react-burger-menu-btn")
    log("Відкрито бокове меню")

    wait_and_click(driver, wait, By.ID, "logout_sidebar_link")
    log("Натиснуто Logout")

    wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
    log("Успішний вихід, знову відкрита сторінка логіну")
    print()


def main() -> None:
    log("Запуск практичної роботи №8")

    with closing(webdriver.Chrome()) as driver:
        driver.implicitly_wait(3)
        driver.maximize_window()
        wait = WebDriverWait(driver, 10)

        login(driver, wait)
        view_each_product(driver, wait)
        add_two_products(driver, wait)
        open_cart(driver, wait)
        remove_one_product(driver, wait)
        checkout_remaining_product(driver, wait)
        back_to_home(driver, wait)
        logout(driver, wait)

    log("Усі етапи виконано. Браузер закрито автоматично.")


if __name__ == "__main__":
    main()