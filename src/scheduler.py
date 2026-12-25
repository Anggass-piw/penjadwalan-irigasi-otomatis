"""Penjadwal irigasi otomatis berbasis ambang defisit air tanah (MAD)."""


class IrrigationScheduler:
    def __init__(self, balance, pump_flow_m3h, area_ha, efficiency=0.85):
        self.balance = balance
        self.pump_flow_m3h = pump_flow_m3h
        self.area_ha = area_ha
        self.efficiency = efficiency
        self.events = []

    def decide(self, day, rain_mm=0.0):
        need_mm = self.balance.refill_needed_mm() / self.efficiency
        if rain_mm > 0.6 * self.balance.refill_needed_mm() and self.balance.refill_needed_mm() > 0:
            return 0.0
        if need_mm <= 0:
            return 0.0
        volume_m3 = need_mm / 1000.0 * self.area_ha * 10000.0
        hours = volume_m3 / self.pump_flow_m3h
        self.events.append({"hari": day, "irigasi_mm": round(need_mm, 2), "volume_m3": round(volume_m3, 1), "jam_pompa": round(hours, 2)})
        return need_mm
