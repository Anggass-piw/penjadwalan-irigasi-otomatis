"""Simulasi satu musim tanam: membandingkan irigasi terjadwal vs tanpa irigasi."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from evapotranspiration import hargreaves_eto
from soil_moisture_balance import SoilMoistureBalance
from scheduler import IrrigationScheduler

ROOT = Path(__file__).resolve().parents[1]


def run(seed=42, days=120, auto=True):
    cfg = json.loads((ROOT / "configs/field_params.json").read_text())
    rng = np.random.default_rng(seed)
    doy = np.arange(cfg["start_doy"], cfg["start_doy"] + days)
    tmin = 23 + rng.normal(0, 1.0, days); tmax = 32 + rng.normal(0, 1.2, days)
    eto = hargreaves_eto(tmin, tmax, cfg["lat"], doy)
    rain = np.where(rng.random(days) < cfg["rain_prob"], rng.gamma(2, 8, days), 0.0)
    bal = SoilMoistureBalance(cfg["field_capacity"], cfg["wilting_point"], cfg["root_depth_m"], cfg["mad"])
    sch = IrrigationScheduler(bal, cfg["pump_flow_m3h"], cfg["area_ha"])
    kc_curve = np.interp(np.arange(days), [0, 20, 45, 80, days], [0.4, 0.8, 1.15, 1.0, 0.7])
    moisture = []
    for d in range(days):
        irrig = sch.decide(d, rain[d]) if auto else 0.0
        m = bal.update(eto[d], kc_curve[d], rain_mm=rain[d], irrigation_mm=irrig)
        moisture.append(m)
    return {"moisture": moisture, "balance": bal, "scheduler": sch, "rain_total_mm": float(rain.sum()),
            "irrigated_mm": bal.irrigated_mm, "stress_days": bal.stress_days, "eto_total_mm": float(eto.sum()), "eto": eto, "rain": rain}


def main():
    auto = run(auto=True); manual = run(auto=False)
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(auto["moisture"], label="irigasi otomatis", color="#1565c0")
    ax.plot(manual["moisture"], label="tanpa irigasi", color="#c62828", ls="--")
    ax.axhline(auto["balance"].threshold_mm(), color="gray", ls=":", label="ambang MAD")
    ax.set_xlabel("Hari"); ax.set_ylabel("Air tanah tersedia (mm)"); ax.set_title("Simulasi Neraca Air dan Jadwal Irigasi")
    ax.legend(); ax.grid(alpha=0.3); fig.tight_layout(); out = ROOT / "irigasi.png"; fig.savefig(out, dpi=120); plt.close(fig)
    print("Irigasi otomatis: stres", auto["stress_days"], "hari | air irigasi", round(auto["irrigated_mm"], 1), "mm | pompa", round(sum(e["jam_pompa"] for e in auto["scheduler"].events), 1), "jam")
    print("Tanpa irigasi   : stres", manual["stress_days"], "hari | hujan", round(auto["rain_total_mm"], 1), "mm | ETo total", round(auto["eto_total_mm"], 1), "mm")
    print("grafik:", out)


if __name__ == "__main__":
    main()
