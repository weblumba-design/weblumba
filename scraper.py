from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_price_trendyol(url):
    options = Options()
    options.headless = True        # Tarayıcı görünmez
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    
    try:
        driver.get(url)
        price_elem = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.discounted"))
        )
        price = price_elem.text.replace("TL","").replace(".","").replace(",","." ).strip()
        return float(price)
    except:
        return None
    finally:
        driver.quit()
