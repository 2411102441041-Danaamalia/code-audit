def hitung_total(harga, diskon):
    return harga * diskon


def cek_kategori(total):
    if total > 50:
        return "besar"
    else:
        return "kecil"


def tampilkan_hasil(total, kategori):
    print("Total:", total)
    print("Kategori:", kategori)


harga_barang = 100
diskon_barang = 0.1

total_harga = hitung_total(harga_barang, diskon_barang)
kategori_total = cek_kategori(total_harga)

tampilkan_hasil(total_harga, kategori_total)