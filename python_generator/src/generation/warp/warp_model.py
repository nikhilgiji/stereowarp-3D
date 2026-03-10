import random

class WarpModel:

    def __init__(self, sigma_range, alpha_range, start_range):

        self.sigma_range = sigma_range
        self.alpha_range = alpha_range
        self.start_range = start_range

    def sample_parameters(self, frames):

        sigma = random.uniform(*self.sigma_range)

        alpha_max = random.uniform(*self.alpha_range)

        t0 = random.randint(*self.start_range)

        return sigma, alpha_max, t0

    def alpha(self, t, t0, T, alpha_max):

        if t < t0:
            return 0

        return alpha_max * (t - t0) / (T - t0)