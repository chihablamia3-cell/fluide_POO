import math


class Ecoulement:
    """Écoulement d'un fluide dans une conduite circulaire."""
    
    G = 9.81
    
    def __init__(self, rho, mu, D, L, Q):
        if rho <= 0: raise ValueError("ρ > 0")
        if mu < 0:   raise ValueError("μ >= 0")
        if D <= 0:   raise ValueError("D > 0")
        if L <= 0:   raise ValueError("L > 0")
        if Q < 0:    raise ValueError("Q >= 0")
        self.rho = rho
        self.mu = mu
        self.D = D
        self.L = L
        self.Q = Q

    @property
    def aire(self):
        return math.pi * self.D**2 / 4

    @property
    def vitesse(self):
        return self.Q / self.aire

    @property
    def reynolds(self):
        return self.rho * self.vitesse * self.D / self.mu

    @property
    def regime(self):
        Re = self.reynolds
        if Re < 2300: return "laminaire"
        if Re < 4000: return "transitionnel"
        return "turbulent"

    @property
    def facteur_friction(self):
        Re = self.reynolds
        if Re < 1e-6: return 0.0
        if Re < 2300: return 64.0 / Re
        if Re < 4000:
            f_lam = 64.0 / 2300
            f_turb = 0.316 / (4000 ** 0.25)
            return f_lam + (f_turb - f_lam) * (Re - 2300) / 1700
        return 0.316 / (Re ** 0.25)

    @property
    def pertes_pa(self):
        f = self.facteur_friction
        return f * (self.L / self.D) * (self.rho * self.vitesse**2 / 2)

    @property
    def charge_m(self):
        return self.pertes_pa / (self.rho * self.G)

    def __str__(self):
        return (f"Écoulement :\n"
                f"  v  = {self.vitesse:.3f} m/s\n"
                f"  Re = {self.reynolds:.0f} ({self.regime})\n"
                f"  f  = {self.facteur_friction:.5f}\n"
                f"  ΔP = {self.pertes_pa:.2f} Pa ({self.charge_m:.4f} mCE)")


# === Exemple ===
if __name__ == "__main__":
    eco = Ecoulement(rho=1000.0, mu=1.0e-3, D=0.05, L=10.0, Q=1.0e-3)
    print(eco)