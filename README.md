# penjadwalan-irigasi-otomatis

Simulasi neraca air tanah harian, evapotranspirasi Hargreaves, dan penjadwal irigasi otomatis berbasis ambang MAD untuk membandingkan stres air dengan tanpa irigasi.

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
