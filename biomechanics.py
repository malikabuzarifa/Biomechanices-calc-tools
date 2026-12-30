import math

def calculate_force(mass_kg: float, acceleration_ms2: float) -> float:
    """Calculate linear force in Newtons (F = m * a)."""
    return mass_kg * acceleration_ms2

def calculate_torque(force_n: float, lever_arm_m: float, angle_deg: float = 90.0) -> float:
    """Calculate joint torque in Newton-meters (tau = F * r * sin(theta))."""
    angle_rad = math.radians(angle_deg)
    return force_n * lever_arm_m * math.sin(angle_rad)

def calculate_kinetic_energy(mass_kg: float, velocity_ms: float) -> float:
    """Calculate kinetic energy in Joules (KE = 0.5 * m * v^2)."""
    return 0.5 * mass_kg * (velocity_ms ** 2)

if __name__ == "__main__":
    print("Force (N):", calculate_force(75.0, 2.5))
    print("Torque (Nm):", round(calculate_torque(120.0, 0.35, 90.0), 2))
    print("Kinetic Energy (J):", calculate_kinetic_energy(75.0, 4.0))
