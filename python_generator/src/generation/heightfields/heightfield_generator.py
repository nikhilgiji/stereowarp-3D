import numpy as np

class HeightFieldGenerator:

    def __init__(self, bed_size, resolution):

        self.bed_x = bed_size[0]
        self.bed_y = bed_size[1]

        self.res_x = resolution[0]
        self.res_y = resolution[1]

        x = np.linspace(-self.bed_x/2, self.bed_x/2, self.res_x)
        y = np.linspace(-self.bed_y/2, self.bed_y/2, self.res_y)

        self.X, self.Y = np.meshgrid(x,y)

    def generate_nominal(self, footprint, t, delta_h):

        h = t * delta_h

        return footprint * h

    def generate_warp(self, cx, cy, sigma, alpha):

        dx = self.X - cx
        dy = self.Y - cy

        dist2 = dx**2 + dy**2

        warp = alpha * np.exp(-dist2/(2*sigma**2))

        return warp

    def build_heightfield(self, footprint, warp, nominal):

        return nominal + warp * footprint