data_panen = {
    "lokasi1": {
        "nama_lokasi": "Kebun A",
        "hasil_panen": {
            "padi": 1200,
            "jagung": 800,
            "kedelai": 500
        }
    },
    "lokasi2": {
        "nama_lokasi": "Kebun B",
        "hasil_panen": {
            "padi": 1500,
            "jagung": 900,
            "kedelai": 450
        }
    },
    "lokasi3": {
        "nama_lokasi": "Kebun C",
        "hasil_panen": {
            "padi": 1100,
            "jagung": 750,
            "kedelai": 600
        }
    },
    "lokasi4": {
        "nama_lokasi": "Kebun D",
        "hasil_panen": {
            "padi": 1300,
            "jagung": 850,
            "kedelai": 550
        }
    },
    "lokasi5": {
        "nama_lokasi": "Kebun E",
        "hasil_panen": {
            "padi": 1400,
            "jagung": 950,
            "kedelai": 480
        }
    }
}

# Tampilkan seluruh data dari data_panen 
# termasuk nama lokasi dan hasil panen masing-masing.
print("DATA HASIL PANEN KESELURUHAN")
print("Jumlah lokasi panen:", len(data_panen))
print()

for kode_lokasi, data in data_panen.items():
    print(
        "Kode:", kode_lokasi,
        "| Lokasi:", data["nama_lokasi"],
        "| Padi:", data["hasil_panen"]["padi"],
        "| Jagung:", data["hasil_panen"]["jagung"],
        "| Kedelai:", data["hasil_panen"]["kedelai"]
    )

print("----------")

# Tampilkan jumlah hasil panen jagung dari lokasi2.
print("HASIL PANEN JAGUNG LOKASI 2")
jagung_lokasi2 = data_panen["lokasi2"]["hasil_panen"]["jagung"]
print(
    "Nama Lokasi :", data_panen["lokasi2"]["nama_lokasi"],
    "| Hasil Panen Jagung :", jagung_lokasi2
)

print("----------")

# Tampilkan nama lokasi dari lokasi3.
print("NAMA LOKASI 3")
nama_lokasi3 = data_panen["lokasi3"]["nama_lokasi"]
print("Nama Lokasi :", nama_lokasi3)

print("----------")

# Penyimpanan Data ke Dalam Variabel
print("PENYIMPANAN DATA PANEN KE DALAM VARIABEL")

hasil_padi = {}
hasil_kedelai = {}

for kode_lokasi, data in data_panen.items():
    hasil_padi[kode_lokasi] = data["hasil_panen"]["padi"]
    hasil_kedelai[kode_lokasi] = data["hasil_panen"]["kedelai"]

    print(
        "Kode Lokasi:", kode_lokasi,
        "| Padi:", hasil_padi[kode_lokasi],
        "| Kedelai:", hasil_kedelai[kode_lokasi]
    )

print("----------------")

print("KONDISI SETIAP LOKASI PANEN")
for kode_lokasi, data in data_panen.items():
    nama_lokasi = data["nama_lokasi"]
    padi = data["hasil_panen"]["padi"]
    jagung = data["hasil_panen"]["jagung"]
    if padi > 1300 or jagung > 800:
        kondisi = "Memerlukan perhatian khusus"
    else:
        kondisi = "Kondisi baik"
    print(
        "Nama Lokasi:", nama_lokasi,
        "| Padi:", padi,
        "| Jagung:", jagung,
        "| Status:", kondisi
    )

print("Selesai")