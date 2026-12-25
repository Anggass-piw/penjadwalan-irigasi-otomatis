# penjadwalan-irigasi-otomatis

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pertanian%20%26%20Pangan-84CC16?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi neraca air tanah harian, evapotranspirasi Hargreaves, dan penjadwal irigasi otomatis berbasis ambang MAD untuk membandingkan stres air dengan tanpa irigasi.

![Preview penjadwalan-irigasi-otomatis](assets/preview.png)

## Struktur Proyek

```
penjadwalan-irigasi-otomatis/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── field_params.json
├── src/
│   ├── evapotranspiration.py
│   ├── scheduler.py
│   ├── simulate_season.py
│   ├── soil_moisture_balance.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/simulate_season.py
```

Parameter lahan ada di `configs/field_params.json`; grafik di `irigasi.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
