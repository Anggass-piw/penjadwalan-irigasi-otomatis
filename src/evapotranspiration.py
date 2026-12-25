"""Evapotranspirasi referensi (ETo) dengan metode Hargreaves-Samani berbasis data suhu."""
import numpy as np


def extraterrestrial_radiation(lat_deg, doy):
    """Radiasi ekstraterestrial (MJ/m2/hari)."""
    phi = np.radians(lat_deg)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    delta = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(delta), -1, 1))
    ra = (24 * 60 / np.pi) * 0.0820 * dr * (ws * np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta) * np.sin(ws))
    return ra


def hargreaves_eto(tmin, tmax, lat_deg, doy):
    tmean = (np.asarray(tmin) + np.asarray(tmax)) / 2.0
    ra = extraterrestrial_radiation(lat_deg, doy)
    eto = 0.0023 * (tmean + 17.8) * np.sqrt(np.maximum(np.asarray(tmax) - np.asarray(tmin), 0.1)) * ra * 0.408
    return np.maximum(eto, 0.0)


if __name__ == "__main__":
    print("ETo hari ini (mm/hari):", round(float(hargreaves_eto(24, 33, -6.9, 180)), 2))
