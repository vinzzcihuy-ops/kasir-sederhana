"""Logika hitung kasir (tanpa tampilan) - mudah diuji.

Aturan sama dengan program Python tugas Proyek 3:
  - subtotal = harga x jumlah
  - total belanja = jumlah semua subtotal
  - diskon 10% jika total belanja >= Rp100.000, selain itu 0
  - kode promo UNDAR1965 = tambahan diskon 5% dari total belanja
  - total bayar = total belanja - diskon - diskon promo
  - kembalian = uang - total bayar
"""

import re
from dataclasses import dataclass

BATAS_DISKON = 100_000
PERSEN_DISKON = 10
KODE_PROMO = "UNDAR1965"
PERSEN_PROMO = 5
LEBAR_STRUK = 34
_POLA_ANGKA = re.compile(r"^(\d+|\d{1,3}(\.\d{3})+)$")


@dataclass
class Item:
    nama: str
    harga: int
    jumlah: int

    @property
    def subtotal(self) -> int:
        return self.harga * self.jumlah


@dataclass
class Ringkasan:
    total: int
    diskon: int
    diskon_promo: int
    total_bayar: int


def rupiah(angka: int) -> str:
    """40000 -> Rp40.000"""
    tanda = "-" if angka < 0 else ""
    return tanda + "Rp" + f"{abs(angka):,}".replace(",", ".")


def parse_angka(teks: str):
    """Ubah teks jadi bilangan bulat > 0. Mengembalikan None jika tidak valid."""
    bersih = (teks or "").strip()
    if _POLA_ANGKA.match(bersih):
        nilai = int(bersih.replace(".", ""))
        if nilai > 0:
            return nilai
    return None


def kode_promo_valid(kode: str) -> bool:
    return (kode or "").strip().upper() == KODE_PROMO


def hitung(items, promo_aktif: bool) -> Ringkasan:
    total = sum(item.subtotal for item in items)
    diskon = total * PERSEN_DISKON // 100 if total >= BATAS_DISKON else 0
    diskon_promo = total * PERSEN_PROMO // 100 if promo_aktif else 0
    return Ringkasan(total, diskon, diskon_promo, total - diskon - diskon_promo)


def kembalian(uang: int, total_bayar: int) -> int:
    return uang - total_bayar


def buat_struk(items, ringkasan: Ringkasan, uang: int, promo_aktif: bool) -> str:
    """Struk teks rata kanan, lebar tetap supaya rapi di layar HP."""
    w = LEBAR_STRUK

    def baris(kiri: str, kanan: str) -> str:
        return kiri + kanan.rjust(w - len(kiri))

    pesan = []
    pesan.append("=" * w)
    pesan.append("STRUK TRANSAKSI".center(w))
    pesan.append("=" * w)
    for item in items:
        pesan.append(item.nama[:w])
        pesan.append(baris(f"  {item.jumlah} x {rupiah(item.harga)}",
                           rupiah(item.subtotal)))
    pesan.append("-" * w)
    pesan.append(baris("Total belanja", rupiah(ringkasan.total)))
    persen = PERSEN_DISKON if ringkasan.diskon > 0 else 0
    pesan.append(baris(f"Diskon ({persen}%)", rupiah(ringkasan.diskon)))
    if promo_aktif:
        pesan.append(baris(f"Promo {KODE_PROMO}", rupiah(ringkasan.diskon_promo)))
    pesan.append(baris("TOTAL BAYAR", rupiah(ringkasan.total_bayar)))
    pesan.append(baris("Uang dibayarkan", rupiah(uang)))
    pesan.append("-" * w)
    pesan.append(baris("KEMBALIAN", rupiah(kembalian(uang, ringkasan.total_bayar))))
    pesan.append("=" * w)
    return "\n".join(pesan)
