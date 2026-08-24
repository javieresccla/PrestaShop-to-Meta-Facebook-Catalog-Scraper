"""
Script de Web Scraping para generar un catálogo de Facebook en formato CSV.
Extrae información de productos (ID, título, descripción, precio, imagen, etc.)
de una tienda online utilizando Selenium.
"""

import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# ==========================================
# ⚙️ VARIABLES DE CONFIGURACIÓN A RELLENAR
# ==========================================

# 1. Rutas y Enlaces
TARGET_URL = ""
OUTPUT_CSV_FILE = "datos.csv"

# 2. Datos fijos del catálogo
BRAND_NAME = ""
AVAILABILITY = "in stock"
CONDITION = "new"

# 3. Tiempos de espera (en segundos)
WAIT_INITIAL_LOAD = 1.5
WAIT_AFTER_COOKIES = 1
WAIT_TABS_LOAD = 15
WAIT_SWITCH_TAB = 0.5

# 4. Selectores (CSS y XPath)
SEL_COOKIES = "#cookielaw-accept"
SEL_PRODUCTS = ".item a:has(.img-placeholder)"
XPATH_ID = '//*[@property="product:retailer_item_id"]'
SEL_TITLE = ".product_title"
XPATH_DESC = '//*[@name="description"]'
SEL_PRICE = ".current-price-value"
SEL_IMAGE = "img.img-loader.lazy-load.loaded"


# ==========================================
# 🚀 CÓDIGO PRINCIPAL
# ==========================================

def main():
    print("Iniciando el navegador Firefox...")
    # Creación de los objetos webdriver
    driver = webdriver.Firefox()

    try:
        # Introducir la URL que queremos navegar
        print(f"Accediendo a la URL: {TARGET_URL}")
        driver.get(TARGET_URL)
        time.sleep(WAIT_INITIAL_LOAD)

        # Encontrar el elemento de aceptar cookies y hacer clic en él
        try:
            cookies = driver.find_element(By.CSS_SELECTOR, SEL_COOKIES)
            cookies.click()
            print("✔️ Cookies aceptadas.")
        except Exception:
            print("⚠️ No se encontró el botón de cookies o ya estaban aceptadas.")
        
        time.sleep(WAIT_AFTER_COOKIES)

        # Obtener los enlaces de todos los productos
        productos = driver.find_elements(By.CSS_SELECTOR, SEL_PRODUCTS)
        print(f"📦 Se han encontrado {len(productos)} productos. Abriendo pestañas...")

        # Abrir cada producto en una nueva pestaña (Control + Click)
        for producto in productos:
            producto.send_keys(Keys.CONTROL + Keys.ENTER)

        # Manejo de pestañas (ventanas)
        chwd = driver.window_handles
        lista_total = []
        
        # Descartar la pestaña principal de la lista
        chwd.pop(0)

        print(f"⏳ Esperando {WAIT_TABS_LOAD} segundos para que carguen todas las pestañas...")
        time.sleep(WAIT_TABS_LOAD)

        # Recorrer cada pestaña hija
        for index, w in enumerate(chwd, start=1):
            # Cambiar el foco a la ventana/pestaña actual
            driver.switch_to.window(w)
            time.sleep(WAIT_SWITCH_TAB)

            try:
                # Extracción de datos
                product_id = driver.find_element(By.XPATH, XPATH_ID).get_attribute('content')
                title = driver.find_element(By.CSS_SELECTOR, SEL_TITLE).text
                description = driver.find_element(By.XPATH, XPATH_DESC).get_attribute('content')
                price = driver.find_element(By.CSS_SELECTOR, SEL_PRICE).get_attribute('content')
                image_link = driver.find_element(By.CSS_SELECTOR, SEL_IMAGE).get_attribute('src')

                # Añadir a la lista
                lista_total.append({
                    'id': product_id,
                    'title': title,
                    'description': description,
                    'availability': AVAILABILITY,
                    'condition': CONDITION,
                    'price': price,
                    'link': driver.current_url,
                    'image_link': image_link,
                    'brand': BRAND_NAME
                })
                print(f"  [{index}/{len(chwd)}] ✅ Extraído: {title}")

            except Exception as e:
                print(f"  [{index}/{len(chwd)}] ❌ Error en {driver.current_url}")
                print(f"      Detalle del error: {e}")
                continue

        # Generación del archivo CSV
        if lista_total:
            columns = lista_total[0].keys()
            df = pd.DataFrame(lista_total, columns=columns)
            df.to_csv(OUTPUT_CSV_FILE, index=False)
            print(f"\n🎉 ¡Proceso completado! Se han guardado {len(lista_total)} productos en '{OUTPUT_CSV_FILE}'.")
        else:
            print("\n⚠️ No se ha podido extraer la información de ningún producto.")

    finally:
        # Esto asegura que el navegador se cierre siempre, aunque haya un error crítico
        print("Cerrando el navegador...")
        driver.quit()


# Punto de entrada estándar de Python
if __name__ == "__main__":
    main()
