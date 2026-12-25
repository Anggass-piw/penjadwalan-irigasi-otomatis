"""Neraca air tanah harian (bucket model) untuk lahan pertanian."""
import numpy as np


class SoilMoistureBalance:
    def __init__(self, field_capacity, wilting_point, root_depth_m=0.6, mad=0.5):
        self.fc, self.wp, self.root_depth, self.mad = field_capacity, wilting_point, root_depth_m, mad
        self.taw = (field_capacity - wilting_point) * root_depth_m * 1000.0  # mm
        self.moisture = self.taw  # mm tersedia di zona akar
        self.stress_days = 0
        self.irrigated_mm = 0.0
        self.rain_mm = 0.0

    def threshold_mm(self):
        return self.taw * (1 - self.mad)

    def update(self, eto, kc, rain_mm=0.0, irrigation_mm=0.0):
        etc = float(eto * kc)
        self.moisture += rain_mm + irrigation_mm - etc
        self.rain_mm += rain_mm; self.irrigated_mm += irrigation_mm
        if self.moisture < 0:
            self.stress_days += 1
        self.moisture = float(np.clip(self.moisture, 0.0, self.taw))
        return self.moisture

    def refill_needed_mm(self):
        return max(0.0, self.taw - self.moisture) if self.moisture < self.threshold_mm() else 0.0
