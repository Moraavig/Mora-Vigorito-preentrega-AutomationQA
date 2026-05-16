from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def test_login( driver ):
    login(driver , "standard_user" , "secret_sauce")

    assert "inventory.html" in driver.current_url #espero que aparezca esta pág cuando inicio sesión

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

def test_catalogo_productos(driver):
    login(driver, "standard_user", "secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    #validamos productos
    productos = driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")
    assert len(productos) > 0

    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"


def test_agregar_al_carrito(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver , 10)

    nombre_producto = driver.find_element(By.CLASS_NAME,"inventory_item_name").text

    #se agrega el producto al carrito
    btn_add = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add to cart')]"))
    )
    btn_add.click()

    #se cuenta el producto en el carrito
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME,"shopping_cart_link").click()

    #se ve el producto en el carrito
    producto_carrito = driver.find_element(By.CLASS_NAME,"inventory_item_name").text
    assert producto_carrito == nombre_producto


