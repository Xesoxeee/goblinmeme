import requests
import time
import datetime
import json

print("""

███████╗██████╗ ██╗  ██╗██╗███╗   ██╗██╗  ██╗
██╔════╝██╔══██╗██║  ██║██║████╗  ██║╚██╗██╔╝
███████╗██████╔╝███████║██║██╔██╗ ██║ ╚███╔╝ 
╚════██║██╔═══╝ ██╔══██║██║██║╚██╗██║ ██╔██╗ 
███████║██║     ██║  ██║██║██║ ╚████║██╔╝ ██╗
╚══════╝╚═╝     ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝
                                                                                          
    >>>>> GOBLIN MEME BOT by @Nobodyxore <<<<<
""")

BOX_ID = "685b8ec85d0d1a68533c21c2"
JEDA_JAM = 24

BASE_URL = "https://www.goblin.meme/api"
START_URL = f"{BASE_URL}/box/{BOX_ID}/start"
MISSION_URL = f"{BASE_URL}/box/{BOX_ID}/mission"
CLAIM_URL = f"{BASE_URL}/box/{BOX_ID}/claim"

MISSIONS = [
    {"url": "https://x.com/hiilink", "name": "Hiilink Twitter"},
    {"url": "https://x.com/GoblinMemeBNB", "name": "GoblinMemeBNB Twitter"},
    {"url": "https://t.me/GoblinMemeBNB", "name": "GoblinMemeBNB Telegram"}
]

def log(akun_idx, msg):
    print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] [Akun {akun_idx}] {msg}")

def send_request(url, headers, payload, action_name, akun_idx):
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        log(akun_idx, f"{action_name} -> Status: {response.status_code}")
        if response.status_code in [200, 201]:
            try:
                log(akun_idx, f"   -> Respons: {response.json()}")
                return True
            except json.JSONDecodeError:
                log(akun_idx, f"   -> Respons (bukan JSON): {response.text}")
                return True
        else:
            log(akun_idx, f"   -> Gagal. Respons: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        log(akun_idx, f"   -> Error koneksi saat {action_name}: {e}")
        return False

def start_box(cookie, akun_idx):
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json;charset=UTF-8",
        "Cookie": cookie,
        "Origin": "https://www.goblin.meme",
        "Referer": "https://www.goblin.meme/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
    }
    log(akun_idx, "Langkah 1: Memulai Timer Box...")
    send_request(START_URL, headers, {}, "START BOX", akun_idx)

def missions_and_claim(cookie, akun_idx):
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json;charset=UTF-8",
        "Cookie": cookie,
        "Origin": "https://www.goblin.meme",
        "Referer": "https://www.goblin.meme/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
    }

    # Jalankan misi
    log(akun_idx, "Langkah 2: Menyelesaikan Misi...")
    for mission in MISSIONS:
        log(akun_idx, f"Menyelesaikan misi: {mission['name']}...")
        payload = {"url": mission["url"]}
        send_request(MISSION_URL, headers, payload, "MISSION", akun_idx)
        time.sleep(3)

    # Claim
    log(akun_idx, "Langkah 3: Mencoba Klaim Box...")
    send_request(CLAIM_URL, headers, {}, "CLAIM BOX", akun_idx)

    # Start box baru
    log(akun_idx, "Langkah 4: Mulai Box baru...")
    send_request(START_URL, headers, {}, "START BOX", akun_idx)

def main():
    try:
        with open("goblin.txt", "r") as f:
            cookies = [line.strip() for line in f if line.strip()]
        if not cookies:
            print("File goblin.txt kosong atau tidak ditemukan. Harap isi dengan cookie Anda.")
            return
    except FileNotFoundError:
        print("ERROR: File goblin.txt tidak ditemukan. Harap buat file dan isi dengan cookie Anda.")
        return

    log(0, f"===== BOT GOBLIN MEME DIMULAI - Ditemukan {len(cookies)} Akun =====")

    while True:
        try:
            # Step 1: Semua akun Start Box
            for i, cookie in enumerate(cookies, 1):
                log(i, "--- Memulai siklus untuk akun ini ---")
                start_box(cookie, i)
                print("-" * 30)
                time.sleep(5)

            # Step 2: Tunggu 24 jam (hanya sekali, bukan per akun)
            wait_seconds = JEDA_JAM * 3600
            next_run_time = datetime.datetime.now() + datetime.timedelta(seconds=wait_seconds)
            log(0, f"Semua akun sudah Start Box. Menunggu {JEDA_JAM} jam...")
            log(0, f"Waktu eksekusi misi berikutnya: ~{next_run_time.strftime('%Y-%m-%d %H:%M:%S')}")
            time.sleep(wait_seconds)

            # Step 3: Semua akun Misi → Claim → Start Box lagi
            for i, cookie in enumerate(cookies, 1):
                missions_and_claim(cookie, i)
                print("-" * 30)
                time.sleep(5)

        except KeyboardInterrupt:
            log(0, "Skrip dihentikan oleh pengguna.")
            break
        except Exception as e:
            log(0, f"Terjadi error tak terduga di loop utama: {e}")
            log(0, "Mencoba lagi dalam 15 menit...")
            time.sleep(15 * 60)

if __name__ == "__main__":
    main()
