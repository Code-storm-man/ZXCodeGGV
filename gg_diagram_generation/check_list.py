import numpy as np
import os

# paths
dir_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(dir_path, 'data')
gg_path = os.path.join(data_path, 'gg_diagrams', 'dallaraAV21', 'velocity_frame')

# load data
alpha_list = np.load(os.path.join(gg_path, 'alpha_list.npy'))
rho_list = np.load(os.path.join(gg_path, 'rho.npy'))
ax_max_list = np.load(os.path.join(gg_path, 'ax_max.npy'))
ax_min_list = np.load(os.path.join(gg_path, 'ax_min.npy'))
ay_max_list = np.load(os.path.join(gg_path, 'ay_max.npy'))
v_list = np.load(os.path.join(gg_path, 'v_list.npy'))

print("Alpha list range:", alpha_list.min(), "to", alpha_list.max())
print("Alpha list length:", len(alpha_list))
print("Contains pi:", np.pi in alpha_list)
print("Contains -pi:", -np.pi in alpha_list)
print("Contains -pi/2:", -np.pi/2 in alpha_list)

# Find indices for specific angles
pi_index = np.argmin(np.abs(alpha_list - np.pi))
minus_pi_index = np.argmin(np.abs(alpha_list - (-np.pi)))
minus_pi_half_index = np.argmin(np.abs(alpha_list - (-np.pi/2)))

print("\nClosest alpha values to key angles:")
print("Index", pi_index, "for pi:", alpha_list[pi_index], "diff:", np.abs(alpha_list[pi_index] - np.pi))
print("Index", minus_pi_index, "for -pi:", alpha_list[minus_pi_index], "diff:", np.abs(alpha_list[minus_pi_index] - (-np.pi)))
print("Index", minus_pi_half_index, "for -pi/2:", alpha_list[minus_pi_half_index], "diff:", np.abs(alpha_list[minus_pi_half_index] - (-np.pi/2)))

# Check values for a specific velocity (e.g., index 5)
v_index = 5
g_index = 1  # Using fixed g=9.81 which should be at index 1 with the scaling used

print("\nFor V index", v_index, ", V =", v_list[v_index], "m/s:")
print("Rho at pi:", rho_list[v_index, g_index, pi_index])
print("ay_max:", ay_max_list[v_index, g_index])

print("\nFor V index", v_index, ", V =", v_list[v_index], "m/s:")
print("Rho at -pi/2:", rho_list[v_index, g_index, minus_pi_half_index])
print("abs(ax_min):", np.abs(ax_min_list[v_index, g_index]))

# Check if values are approximately equal
print("\nComparison (with small tolerance):")
print("Rho at pi ≈ ay_max:", np.isclose(rho_list[v_index, g_index, pi_index], ay_max_list[v_index, g_index]))
print("Rho at -pi/2 ≈ abs(ax_min):", np.isclose(rho_list[v_index, g_index, minus_pi_half_index], np.abs(ax_min_list[v_index, g_index])))

# Check for all velocities
print("\nChecking for all velocities:")
all_rho_pi_equals_ay_max = True
all_rho_minus_pi_half_equals_abs_ax_min = True

for v_idx in range(len(v_list)):
    if not np.isclose(rho_list[v_idx, g_index, pi_index], ay_max_list[v_idx, g_index], atol=1e-3):
        all_rho_pi_equals_ay_max = False
        print(f"V index {v_idx}: rho(pi)={rho_list[v_idx, g_index, pi_index]:.4f} != ay_max={ay_max_list[v_idx, g_index]:.4f}")
    
    if not np.isclose(rho_list[v_idx, g_index, minus_pi_half_index], np.abs(ax_min_list[v_idx, g_index]), atol=1e-3):
        all_rho_minus_pi_half_equals_abs_ax_min = False
        print(f"V index {v_idx}: rho(-pi/2)={rho_list[v_idx, g_index, minus_pi_half_index]:.4f} != abs(ax_min)={np.abs(ax_min_list[v_idx, g_index]):.4f}")

print(f"\nAll rho(pi) ≈ ay_max: {all_rho_pi_equals_ay_max}")
print(f"All rho(-pi/2) ≈ abs(ax_min): {all_rho_minus_pi_half_equals_abs_ax_min}")