from selenium import webdriver
from selenium.webdriver.common.by import By
import time, datetime, os

# Ambil user & pass dari Secrets GitHub
username = os.getenv("KAI_USER")
password = os.getenv("KAI_PASS")

options = webdriver.ChromeOptions()
options.add_argument("--headless")  # biar lebih cepat, tanpa UI
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

print("🚂 Bot mulai jalan...")

# Masuk ke website KAI (contoh: kai.id)
driver.get("https://www.kai.id/")

# Simulasi login (ID bisa beda di web asli KAI, ini hanya placeholder)
try:
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-btn").click()
    print("✅ Login berhasil (simulasi)")
except:
    print("⚠️ Form login tidak ditemukan, lanjut ke pencarian...")

# Tunggu jam war tiket (misalnya jam 00:00:00)
target_time = "00:00:00"
while True:
    now = datetime.datetime.now().strftime("%H:%M:%S")
    if now >= target_time:
        print("🔥 Waktunya war tiket!")
        try:
            driver.find_element(By.ID, "search-btn").click()
            print("✅ Tombol cari ditekan")
        except:
            print("⚠️ Tombol cari tidak ditemukan")
        break
    time.sleep(0.5)

print("🎉 Bot selesai jalan!")
driver.quit()
