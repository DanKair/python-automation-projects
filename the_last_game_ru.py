# Main logic of the the script
# 1. go the url
# 2. go the search bar and type in the game name
# 3. handle game found logic
    # a. if found, go to the next step
    # b. return "Game Not Found" Error
# 4. scroll to the game download button
# 5. click the download button
import time, os, pyautogui
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from dotenv import load_dotenv

load_dotenv()

game_name = os.getenv("GAME_NAME")
GAME_FOLDER = os.getenv("GAME_FOLDER")
QBIT_PATH = os.getenv("QBIT_PATH")

# Set Chrome options
options = Options()
prefs = {
    "download.default_directory": GAME_FOLDER,
    "download.prompt_for_download": False,
    "directory_upgrade": True,
    "safebrowsing.enabled": True  # avoid blocking the download
}
options.add_experimental_option("prefs", prefs)

# create webdriver object
driver = webdriver.Chrome(options=options)
driver.get("https://thelastgame.ru/")
time.sleep(1)

# open to full screen to make search bar appearing, otherwise program would crash
pyautogui.hotkey("win", "up")
time.sleep(1)
# search the game in the search bar
input_element = driver.find_element(By.CLASS_NAME, "search")
# types the game name in address bar and hits the Enter key
input_element.send_keys(game_name, Keys.ENTER)
time.sleep(1)

# locate download button
download_btn = driver.find_element(By.CLASS_NAME, "btn_green")
# Create action chain object
action = ActionChains(driver)
# Scroll mouse down to 600 pixels
driver.execute_script("window.scrollBy(0, 1000)")
ActionChains(driver).move_to_element(download_btn).click().perform()
#action.click(on_element=download_btn)
time.sleep(5)

driver.quit()

# Verify the file download

import subprocess

# Launch Windows Explorer with the specified folder
subprocess.Popen(['explorer', GAME_FOLDER])


def wait_for_torrent(download_folder, timeout=30):
    for _ in range(timeout):
        for file in os.listdir(download_folder):
            if file.endswith(".torrent"):
                return os.path.join(download_folder, file)
        time.sleep(1)
    return None

torrent_path = wait_for_torrent(GAME_FOLDER)

if torrent_path:
    print(f"Found torrent file: {torrent_path}")
    # open the specified torrent file using installed qBittorent client
    subprocess.Popen([QBIT_PATH, torrent_path])
else:
    print("Torrent file not found in time.")


