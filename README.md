# 🎮 Game Torrent Downloader via Selenium

This project automates the process of searching and downloading a `.torrent` file for a game from [thelastgame.ru](https://thelastgame.ru/) using Selenium. Once downloaded, the torrent file is automatically opened using qBittorrent, and the download location is prepared ahead of time.

---

## 📁 Repository Structure

### the_last_game_ru.py 
* Main script to search & download the game torrent
### game_dir_prep.py
* Prepares the folder structure for game installation
### .env 
* Environment configuration file

---
## 🚀 Features

- Automatically:
  - Opens the website.
  - Searches for the desired game.
  - Clicks the download button.
  - Waits for the `.torrent` file to appear.
  - Opens the torrent file in qBittorrent.
- Prepares the installation folder based on environment configuration.

---

## ⚙️ Requirements

- Python 3.8+
- Google Chrome installed
- qBittorrent installed
- [ChromeDriver](https://sites.google.com/chromium.org/driver/) compatible with your Chrome version
- Python packages:
  - `selenium`
  - `python-dotenv`
  - `pyautogui`
  - `pywinauto`

## Instalation Guide  

Install dependencies:

```bash
pip install -r requirements.txt
```
## 📂 Folder Preparation

Before running the download script, run the folder preparation script:

```bash
python game_dir_prep.py
```
After that you can run:
```
python the_last_game_ru.py
```
