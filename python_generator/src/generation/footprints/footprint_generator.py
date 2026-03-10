import numpy as np
import random

class FootprintGenerator:

    def __init__(self, X, Y):
        self.X = X
        self.Y = Y

    def rectangle(self):

        width = random.uniform(20,80)
        length = random.uniform(20,80)

        xc = random.uniform(-20,20)
        yc = random.uniform(-20,20)

        mask = (
            (np.abs(self.X-xc) < width/2) &
            (np.abs(self.Y-yc) < length/2)
        )

        corners = [
            (xc-width/2,yc-length/2),
            (xc-width/2,yc+length/2),
            (xc+width/2,yc-length/2),
            (xc+width/2,yc+length/2)
        ]

        return mask.astype(float), corners

    def circle(self):

        r = random.uniform(15,40)

        xc = random.uniform(-20,20)
        yc = random.uniform(-20,20)

        dist2 = (self.X-xc)**2 + (self.Y-yc)**2

        mask = dist2 < r*r

        return mask.astype(float), [(xc,yc)]