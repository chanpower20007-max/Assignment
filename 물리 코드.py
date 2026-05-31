import math

g = 9.81

print("===== Spinning Cylinder Analysis =====")

theta_deg = float(input("degree θ (deg): "))
omega = float(input("rotational speed Ω (rad/s): "))
R_cm = float(input("radius R (cm): "))
L_cm = float(input("length L (cm): "))
M_g = float(input("mass M (g): "))

# unit conversion
theta = math.radians(theta_deg)
R = R_cm / 100
L = L_cm / 100
M = M_g / 1000

# halflength
ell = L / 2

# Aspect ratio
aspect_ratio = ell / R

# Solid cylinder inertia
I3 = 0.5 * M * R**2
I1 = (1/12) * M * (3 * R**2 + L**2)

# Dimensionless speed
omega_tilde = omega / math.sqrt(M * g * R / I3)

# inside term
numerator = 1 - aspect_ratio * math.tan(theta)
denominator = (I1 / I3) - aspect_ratio * math.tan(theta)

print("\n===== Results =====")
print(f"Half length l = {ell:.4f} m")
print(f"Aspect ratio l3/R = {aspect_ratio:.3f}")

print(f"\nI1 = {I1:.6e} kg·m²")
print(f"I3 = {I3:.6e} kg·m²")

print(f"\nDimensionless speed Ω̃ = {omega_tilde:.3f}")

print("\nEquation Check")

print(f"Numerator     = {numerator:.4f}")
print(f"Denominator   = {denominator:.4f}")

if numerator > 0 and denominator > 0:

    omega_theory = math.sqrt(
        numerator / denominator
    ) * math.sin(theta)

    print(f"Theoretical Ω̃ = {omega_theory:.4f}")

    error = abs(omega_tilde - omega_theory) / omega_theory * 100

    print(f"Percent Error = {error:.2f}%")

else:
    print("No real theoretical solution.")
    print("This angle lies in the forbidden region.")

print("\nPhysical Interpretation")

if theta_deg > 25:
    print("- Cylinder is relatively flat.")
elif theta_deg > 10:
    print("- Intermediate tilted state.")
else:
    print("- Cylinder is close to upright configuration.")

if omega > 20:
    print("- High rotational speed.")
else:
    print("- Moderate rotational speed.")