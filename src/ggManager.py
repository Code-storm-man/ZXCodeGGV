import numpy as np
import os.path
import casadi as ca

g_earth = 9.81

class GGManager():
    def __init__(
            self,
            gg_path: str,
            gg_margin: float = 0.05,
    ):
        self.gg_margin = gg_margin

        self.__load_gggv_data(gg_path)

        self.rho_interpolator_no_margin = self.__get_rho_interpolator(margin=False)
        self.rho_interpolator = self.__get_rho_interpolator(margin=True)
        
        self.gg_exponent_interpolator, self.ax_max_interpolator, self.ax_min_interpolator, self.ay_max_interpolator, self.acc_interpolator = \
            self.__get_diamond_interpolators()

    def __load_gggv_data(self, gggv_path):
        # Load original data
        V_list_orig = np.load(os.path.join(gggv_path, 'v_list.npy'))
        g_list_orig = np.load(os.path.join(gggv_path, 'g_list.npy'))
        alpha_list = np.load(os.path.join(gggv_path, 'alpha_list.npy'))
        rho_list_orig = np.load(os.path.join(gggv_path, 'rho.npy'))
        gg_exponent_list_orig = np.load(os.path.join(gggv_path, 'gg_exponent.npy'))
        ax_min_list_orig = np.load(os.path.join(gggv_path, 'ax_min.npy'))
        ax_max_list_orig = np.load(os.path.join(gggv_path, 'ax_max.npy'))
        ay_max_list_orig = np.load(os.path.join(gggv_path, 'ay_max.npy'))
        
        # Set up lists with added velocity = 0 and g = 0
        self.V_list = np.insert(V_list_orig, 0, 0.0)
        self.g_list = np.insert(g_list_orig, 0, 0.0)
        self.alpha_list = alpha_list
        self.V_max = self.V_list.max()
        self.g_max = self.g_list.max()
        
        # Process rho_list - create new array from scratch to avoid confusion
        orig_V, orig_g, orig_alpha = rho_list_orig.shape
        self.rho_list = np.zeros((orig_V + 1, 2, orig_alpha))  # +1 for V=0, 2 for g=0 and g=9.81
        # Copy original data for g=9.81 (index 1) and V>0 (indices 1:)
        self.rho_list[1:, 1, :] = rho_list_orig[:, 0, :]
        # Copy first V slice for V=0 (index 0) and g=9.81 (index 1) 
        self.rho_list[0, 1, :] = rho_list_orig[0, 0, :]
        # g=0 (index 0) remains zeros
            
        # Process gg_exponent_list
        orig_V, orig_g = gg_exponent_list_orig.shape
        self.gg_exponent_list = np.zeros((orig_V + 1, 2))  # +1 for V=0, 2 for g=0 and g=9.81
        # Copy original data for g=9.81 (index 1) and V>0 (indices 1:)
        self.gg_exponent_list[1:, 1] = gg_exponent_list_orig[:, 0]
        # Copy first V slice for V=0 (index 0) and g=9.81 (index 1)
        self.gg_exponent_list[0, 1] = gg_exponent_list_orig[0, 0]
        # g=0 (index 0) remains zeros
            
        # Process ax_min_list
        self.ax_min_list = np.zeros((orig_V + 1, 2))  # +1 for V=0, 2 for g=0 and g=9.81
        # Copy original data for g=9.81 (index 1) and V>0 (indices 1:)
        self.ax_min_list[1:, 1] = ax_min_list_orig[:, 0]
        # Copy first V slice for V=0 (index 0) and g=9.81 (index 1)
        self.ax_min_list[0, 1] = ax_min_list_orig[0, 0]
        # g=0 (index 0) remains zeros
            
        # Process ax_max_list
        self.ax_max_list = np.zeros((orig_V + 1, 2))  # +1 for V=0, 2 for g=0 and g=9.81
        # Copy original data for g=9.81 (index 1) and V>0 (indices 1:)
        self.ax_max_list[1:, 1] = ax_max_list_orig[:, 0]
        # Copy first V slice for V=0 (index 0) and g=9.81 (index 1)
        self.ax_max_list[0, 1] = ax_max_list_orig[0, 0]
        # g=0 (index 0) remains zeros
            
        # Process ay_max_list
        self.ay_max_list = np.zeros((orig_V + 1, 2))  # +1 for V=0, 2 for g=0 and g=9.81
        # Copy original data for g=9.81 (index 1) and V>0 (indices 1:)
        self.ay_max_list[1:, 1] = ay_max_list_orig[:, 0]
        # Copy first V slice for V=0 (index 0) and g=9.81 (index 1)
        self.ay_max_list[0, 1] = ay_max_list_orig[0, 0]
        # g=0 (index 0) remains zeros
            
        # Debug prints
        print(f"V_list shape: {self.V_list.shape}")
        print(f"g_list shape: {self.g_list.shape}")
        print(f"alpha_list shape: {self.alpha_list.shape}")
        print(f"rho_list shape: {self.rho_list.shape}")
        expected_elements = len(self.V_list) * len(self.g_list) * len(self.alpha_list)
        actual_elements = self.rho_list.size
        print(f"Expected elements: {expected_elements}")
        print(f"Actual elements in rho_list: {actual_elements}")

    def __get_diamond_interpolators(self):
        gg_exponent_interpolator = ca.interpolant(
            'gg_exponent_interpolator', 'linear', [self.V_list, self.g_list], self.gg_exponent_list.ravel(order='F')
        )
        ax_max_interpolator = ca.interpolant(
            'ax_max_interpolator', 'linear', [self.V_list, self.g_list], self.ax_max_list.ravel(order='F') * (1.0 - self.gg_margin)
        )
        ax_min_interpolator = ca.interpolant(
            'ax_min_interpolator', 'linear', [self.V_list, self.g_list], self.ax_min_list.ravel(order='F') * (1.0 - self.gg_margin)
        )
        ay_max_interpolator = ca.interpolant(
            'ay_max_interpolator', 'linear', [self.V_list, self.g_list], self.ay_max_list.ravel(order='F') * (1.0 - self.gg_margin)
        )

        acc_interpolator = ca.interpolant(
            'acc_interpolator', 'linear', [self.V_list, self.g_list],
            np.array([self.gg_exponent_list, self.ax_min_list * (1.0 - self.gg_margin), self.ax_max_list * (1.0 - self.gg_margin), self.ay_max_list * (1.0 - self.gg_margin)]).ravel(order='F')
        )
        return gg_exponent_interpolator, ax_max_interpolator, ax_min_interpolator, ay_max_interpolator, acc_interpolator

    def __get_rho_interpolator(self, margin: bool):
        # create interpolator
        factor = (1.0 - self.gg_margin) if margin else 1.0
        print(f"Creating interpolator with grid: V={len(self.V_list)}, g={len(self.g_list)}, alpha={len(self.alpha_list)}")
        print(f"Expected elements: {len(self.V_list) * len(self.g_list) * len(self.alpha_list)}")
        print(f"Data elements: {self.rho_list.ravel(order='F').size}")
        rho_interpolator = ca.interpolant(
            'rho_interpolator',
            'linear',
            [self.V_list, self.g_list, self.alpha_list],
            self.rho_list.ravel(order='F') * factor
        )
        return rho_interpolator