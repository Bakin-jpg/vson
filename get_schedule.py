import requests
import json

url = "https://www.visionplus.id/api/v7/page/4030?page=1&page_size=12"
headers = {
    # Menambahkan lebih banyak header agar terlihat seperti browser asli
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.9,id;q=0.8',
    'Referer': 'https://www.visionplus.id/',
    'Origin': 'https://www.visionplus.id',
}

print(f"Mengambil data dari: {url}")

try:
    response = requests.get(url, headers=headers, timeout=10) # Menambahkan timeout
    response.raise_for_status()

    data = response.json()
    items = data.get('data', {}).get('items', [])

    if not items:
        print("Tidak ada item jadwal yang ditemukan. Mungkin struktur API telah berubah.")
    else:
        print("\n--- JADWAL DITEMUKAN ---\n")
        for item in items:
            title = item.get('name', 'Judul Tidak Tersedia')
            print(f"Judul Acara/Channel: {title}")
            print("-" * 20)

except requests.exceptions.RequestException as e:
    print(f"Gagal mengambil data dari web: {e}")
except json.JSONDecodeError:
    # BLOK INI YANG PALING PENTING UNTUK DEBUGGING
    print("Gagal mem-parsing respons JSON. Server tidak mengirim data JSON yang valid.")
    print("===================== RESPON MENTAH DARI SERVER =====================")
    print(response.text) # Cetak apa pun yang dikirim server
    print("=======================================================================")
