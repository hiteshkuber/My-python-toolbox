import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# -----------------------------
# CONFIGURATION
# -----------------------------
DASHBOARD_URL = "https://hiteshkub.grafana.net/d/c1385932-e8b5-481e-a999-f716359f8cf2/overview-celsius?orgId=1"
PANELS = [2, 4, 5]  # <-- replace with your real numerical panel IDs (not names!)
CHROME_PROFILE_PATH = r"D:/Projects/py-chrome-profile"
PROFILE_DIR = "Default"
DOWNLOAD_DIR = os.path.abspath("grafana_csv")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# -----------------------------
# CHROME OPTIONS
# -----------------------------
options = Options()
options.add_argument(f"--user-data-dir={CHROME_PROFILE_PATH}")
options.add_argument(f"--profile-directory={PROFILE_DIR}")
# REMOVE 'headless' for debugging visually
# options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
prefs = {
    "download.default_directory": DOWNLOAD_DIR,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
options.add_experimental_option("prefs", prefs)

# -----------------------------
# START DRIVER
# -----------------------------
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 30)
actions = ActionChains(driver)

try:
    for panel_id in PANELS:
        panel_url = f"{DASHBOARD_URL}&viewPanel={panel_id}"
        driver.get(panel_url)
        
        # Wait for the panel itself: look for data-panelid, which is robust across Grafana versions
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, f"div[data-panelid='{panel_id}']")))

        # PANEL MENU: Usually with aria-label 'Panel menu'
        menu_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Panel menu']"))
        )
        actions.move_to_element(menu_btn).perform()
        menu_btn.click()
        
        # Click 'Inspect'
        inspect_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Inspect')]"))
        )
        inspect_btn.click()
        
        # Click 'Data' tab
        data_tab = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Data')]"))
        )
        data_tab.click()
        
        # Click 'Download CSV'
        csv_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Download CSV')]"))
        )
        csv_btn.click()

        # Optionally check for file download completion instead of sleep
        time.sleep(5)
        print(f"CSV for panel {panel_id} should be in: {DOWNLOAD_DIR}")

finally:
    driver.quit()
