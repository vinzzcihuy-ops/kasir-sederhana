"""Tes logika dan alur aplikasi (tanpa membuka layar).

Jalankan dari folder proyek:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest
from unittest.mock import MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import logic  # noqa: E402
from logic import Item, hitung, rupiah  # noqa: E402


class TestLogic(unittest.TestCase):
    def test_rupiah_dan_parse(self):
        self.assertEqual(rupiah(0), "Rp0")
        self.assertEqual(rupiah(1250000), "Rp1.250.000")
        self.assertEqual(logic.parse_angka("40000"), 40000)
        self.assertEqual(logic.parse_angka(" 40.000 "), 40000)
        for salah in ["", "abc", "0", "-5", "4.5", None]:
            self.assertIsNone(logic.parse_angka(salah))

    def test_data_uji_lembar_kerja(self):
        r = hitung([Item("Buku", 40000, 1)], False)
        self.assertEqual((r.total, r.diskon, r.total_bayar), (40000, 0, 40000))
        r = hitung([Item("Buku", 80000, 1), Item("Pulpen", 30000, 1)], False)
        self.assertEqual((r.total, r.diskon, r.total_bayar), (110000, 11000, 99000))
        r = hitung([Item("Tas", 150000, 1), Item("Buku", 50000, 1)], False)
        self.assertEqual((r.total, r.diskon, r.total_bayar), (200000, 20000, 180000))

    def test_batas_diskon(self):
        self.assertEqual(hitung([Item("A", 99999, 1)], False).diskon, 0)
        self.assertEqual(hitung([Item("A", 100000, 1)], False).diskon, 10000)

    def test_promo(self):
        r = hitung([Item("Tas", 150000, 1), Item("Buku", 50000, 1)], True)
        self.assertEqual((r.diskon, r.diskon_promo, r.total_bayar),
                         (20000, 10000, 170000))
        r = hitung([Item("Buku", 40000, 2)], True)
        self.assertEqual((r.diskon, r.diskon_promo, r.total_bayar),
                         (0, 4000, 76000))
        self.assertTrue(logic.kode_promo_valid(" undar1965 "))
        self.assertFalse(logic.kode_promo_valid("UNDAR"))

    def test_struk(self):
        items = [Item("Tas", 150000, 1), Item("Buku", 50000, 1)]
        r = hitung(items, True)
        s = logic.buat_struk(items, r, 200000, True)
        for teks in ["STRUK TRANSAKSI", "Rp150.000", "Promo UNDAR1965",
                     "Rp170.000", "KEMBALIAN", "Rp30.000"]:
            self.assertIn(teks, s)
        self.assertTrue(all(len(b) <= logic.LEBAR_STRUK for b in s.splitlines()))


class TestAlurAplikasi(unittest.TestCase):
    def setUp(self):
        from main import KasirApp
        self.page = MagicMock()
        self.app = KasirApp(self.page)

    def isi(self, nama, harga, jumlah="1"):
        self.app.in_nama.value = nama
        self.app.in_harga.value = harga
        self.app.in_jumlah.value = jumlah
        self.app.tambah()

    def test_tambah_dan_validasi(self):
        self.isi("", "1000")
        self.assertIn("Nama", self.app.pesan_barang.value)
        self.isi("Buku", "abc")
        self.assertIn("Harga", self.app.pesan_barang.value)
        self.isi("Buku", "1000", "0")
        self.assertIn("Jumlah", self.app.pesan_barang.value)
        self.assertEqual(self.app.items, [])
        self.isi("Buku", "40000", "2")
        self.assertEqual(len(self.app.items), 1)
        self.assertEqual(self.app.t_total.value, "Rp80.000")
        self.assertEqual(self.app.in_jumlah.value, "1")

    def test_hapus(self):
        self.isi("Buku", "40000")
        self.app.hapus(0)
        self.assertEqual(self.app.t_total.value, "Rp0")

    def test_diskon_otomatis_dan_promo(self):
        self.isi("Buku", "80000")
        self.isi("Pulpen", "30000")
        self.assertEqual(self.app.t_bayar.value, "Rp99.000")
        self.app.in_promo.value = "salah"
        self.app.pakai_promo()
        self.assertIn("tidak valid", self.app.pesan_promo.value)
        self.assertEqual(self.app.t_bayar.value, "Rp99.000")
        self.app.in_promo.value = "undar1965"
        self.app.pakai_promo()
        self.assertIn("diterima", self.app.pesan_promo.value)
        self.assertEqual(self.app.t_bayar.value, "Rp93.500")

    def test_bayar_kurang_lalu_cukup(self):
        self.isi("Buku", "40000")
        self.app.in_uang.value = "30000"
        self.app.bayar()
        self.assertIn("Uang kurang Rp10.000", self.app.pesan_bayar.value)
        self.page.show_dialog.assert_not_called()
        self.app.in_uang.value = "50000"
        self.app.bayar()
        self.page.show_dialog.assert_called_once()
        struk = self.app.dialog.content.value
        self.assertIn("KEMBALIAN", struk)
        self.assertIn("Rp10.000", struk)

    def test_bayar_keranjang_kosong_dan_transaksi_baru(self):
        self.app.in_uang.value = "1000"
        self.app.bayar()
        self.assertIn("kosong", self.app.pesan_bayar.value)
        self.isi("Buku", "40000")
        self.app.in_uang.value = "40000"
        self.app.bayar()
        self.app.transaksi_baru()
        self.assertEqual(self.app.items, [])
        self.assertEqual(self.app.t_bayar.value, "Rp0")


if __name__ == "__main__":
    unittest.main()
