import requests
import json

# URL API yang berisi data jadwal
url = "https://www.visionplus.id/api/v7/page/4030?page=1&page_size=12"

# Header untuk menyamar sebagai browser
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

print(f"Mengambil data dari: {url}")

try:
    # Mengirim permintaan GET ke URL API
    response = requests.get(url, headers=headers)
    response.raise_for_status() # Memberi error jika request gagal

    # Mengubah respons JSON menjadi dictionary Python
    data = response.json()

    # Mengekstrak daftar item (channel/acara) dari data
    items = data.get('data', {}).get('items', [])

    if not items:
        print("Tidak ada item jadwal yang ditemukan. Mungkin struktur API telah berubah.")
    else:
        print("\n--- JADWAL DITEMUKAN ---\n")
        # Loop melalui setiap item dan cetak informasinya
        for item in items:
            title = item.get('name', 'Judul Tidak Tersedia')
            print(f"Judul Acara/Channel: {title}")
            print("-" * 20)

except requests.exceptions.RequestException as e:
    print(f"Gagal mengambil data dari web: {e}")
except json.JSONDecodeError:
    print("Gagal mem-parsing respons JSON. Mungkin halaman tidak mengembalikan data yang valid.")
except KeyError as e:
    print(f"Struktur data JSON tidak sesuai. Key yang tidak ditemukan: {e}")
