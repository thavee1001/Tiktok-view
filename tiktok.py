from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# === CONFIG ===
bot_accounts = [
    {"username": "@diyakywtkif", "password": "Thaveesha@123,,,"},
]
video_link = "https://vt.tiktok.com/ZSUenM4PX/"

# === FUNCTIONS ===
def get_driver():
    print("[+] Launching Chrome...")
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    # DO NOT use headless while debugging
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def login_tiktok(driver, username, password):
    print(f"[+] Opening TikTok login page for {username} ...")
    driver.get("https://www.tiktok.com/login")

    # Wait for login page load
    time.sleep(5)
    print("[+] Page title:", driver.title)

    # Many login methods are inside iframes → show available iframes
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    print(f"[DEBUG] Found {len(iframes)} iframes on page.")

    # If login fields are not visible, show warning
    try:
        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        login_button = driver.find_element(By.XPATH, '//button[@type="submit"]')
        username_field.send_keys(username)
        password_field.send_keys(password)
        login_button.click()
        print("[+] Login button clicked.")
    except Exception as e:
        print("[!] Could not find login fields directly:", e)
        print("[!] You may need to select 'Use phone/email/username' manually.")
        input(">>> Press Enter after logging in manually...")

    # Wait to confirm login
    try:
        WebDriverWait(driver, 15).until(EC.url_contains("feed"))
        print(f"[✅] Successfully logged in as {username}")
        return True
    except:
        print("[❌] Login not detected. Maybe TikTok requires manual verification or captcha.")
        return False

def view_video(driver, video_link):
    print(f"[+] Opening video: {video_link}")
    driver.get(video_link)
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "video")))
        print("[🎥] Video element loaded. Watching for 6 seconds...")
        time.sleep(6)
        print("[✅] View complete.")
    except Exception as e:
        print("[!] Could not find video element:", e)

def main():
    for account in bot_accounts:
        print("="*50)
        print(f"[START] Using account: {account['username']}")
        driver = get_driver()
        try:
            if login_tiktok(driver, account["username"], account["password"]):
                view_video(driver, video_link)
            else:
                print("[!] Login failed — skipping view.")
        finally:
            print("[*] Closing browser...")
            driver.quit()
        print("="*50)

if __name__ == "__main__":
    main()
