import numpy as np
from pathlib import Path

# 获取输入路径
script_path = Path(__file__).resolve()
print(f"脚本绝对路径：{script_path}")
script_dir = script_path.parent
print(f"脚本目录：{script_dir}")
project_root = script_dir.parent  # 向上一级到 online_3D_racing_line_planning
print(f"计算出的项目根目录：{project_root}")
input_dir = project_root / "data" / "gg_diagrams" / "dallaraAV21" / "vehicle_frame"
input_dir = project_root / "data" / "gg_diagrams" / "dallaraAV21" / "vehicle_frame"

# 检查输入路径是否存在
if not input_dir.exists():
    print(f"错误：输入路径 {input_dir} 不存在，请检查！")
    exit(1)

try:
    # 加载所有相关 .npy 文件
    v_list = np.load(input_dir / "v_list.npy")
    alpha_list = np.load(input_dir / "alpha_list.npy")
    rho = np.load(input_dir / "rho.npy")
    ax_max = np.load(input_dir / "ax_max.npy")
    g_list = np.load(input_dir / "g_list.npy")
    
    print(f"v_list 形状: {v_list.shape}")
    print(f"alpha_list 形状: {alpha_list.shape}")
    print(f"rho 形状: {rho.shape}")
    print(f"ax_max 形状: {ax_max.shape}")
    print(f"g_list 形状: {g_list.shape}")
    
    # 找到 alpha 最接近 pi 和 pi/2 的索引
    pi_index = np.argmin(np.abs(alpha_list - np.pi))
    pi_half_index = np.argmin(np.abs(alpha_list - np.pi/2))
    
    print(f"\nalpha_list 中最接近 π 的值: {alpha_list[pi_index]} (索引: {pi_index})")
    print(f"alpha_list 中最接近 π/2 的值: {alpha_list[pi_half_index]} (索引: {pi_half_index})")
    
    # 使用固定 g=9.81，它应该在 g_list[0] 中
    g_index = 0
    print(f"\n使用 g = {g_list[g_index]} (索引: {g_index})")
    
    print("\n验证 α = π 时的情况:")
    print("=" * 50)
    # 对于每个速度，检查 ax_max * arccos(alpha) 与 rho 的关系
    for v_idx in range(min(5, len(v_list))):  # 只检查前5个速度值以避免输出过多
        # 计算 ax_max * arccos(alpha) 的值
        # 注意: arccos(alpha) 需要 alpha 在 [-1, 1] 范围内，但这里 alpha 是角度值
        # 所以我们可能需要重新理解题目意思，可能应该是 cos(alpha)
        ax_max_val = ax_max[v_idx, g_index]
        alpha_val = alpha_list[pi_index]
        rho_val = rho[v_idx, g_index, pi_index]
        
        # 如果是验证 ax_max / cos(alpha)
        ax_cos_alpha = abs(ax_max_val / np.cos(alpha_val))
        
        print(f"速度索引 {v_idx}, V = {v_list[v_idx]:.2f} m/s:")
        print(f"  ax_max = {ax_max_val:.4f}")
        print(f"  alpha = {alpha_val:.4f} ({alpha_val/np.pi:.3f}π)")
        print(f"  rho = {rho_val:.4f}")
        print(f"  ax_max / cos(alpha) = {ax_cos_alpha:.4f}")
        print(f"  差值 = {abs(rho_val - ax_cos_alpha):.6f}")
        print()

    print("\n验证 α = π/2 时的情况:")
    print("=" * 50)
    for v_idx in range(min(5, len(v_list))):  # 只检查前5个速度值
        ax_max_val = ax_max[v_idx, g_index]
        alpha_val = alpha_list[pi_half_index]
        rho_val = rho[v_idx, g_index, pi_half_index]
        
        # 计算 ax_max * cos(alpha)
        ax_cos_alpha = abs(ax_max_val / np.cos(alpha_val))
        
        print(f"速度索引 {v_idx}, V = {v_list[v_idx]:.2f} m/s:")
        print(f"  ax_max = {ax_max_val:.4f}")
        print(f"  alpha = {alpha_val:.4f} ({alpha_val/np.pi:.3f}π)")
        print(f"  rho = {rho_val:.4f}")
        print(f"  ax_max / cos(alpha) = {ax_cos_alpha:.4f}")
        print(f"  差值 = {abs(rho_val - ax_cos_alpha):.6f}")
        print()
        
    # 检查所有速度下的平均差值
    print("\n所有速度下的平均差值统计:")
    print("=" * 50)
    
    # 对于 α = π
    pi_diffs = []
    for v_idx in range(len(v_list)):
        ax_cos_alpha = ax_max[v_idx, g_index] * np.cos(alpha_list[pi_index])
        rho_val = rho[v_idx, g_index, pi_index]
        pi_diffs.append(abs(rho_val - ax_cos_alpha))
    
    print(f"α = π 时，所有速度下的平均差值: {np.mean(pi_diffs):.6f}")
    print(f"α = π 时，所有速度下的最大差值: {np.max(pi_diffs):.6f}")
    
    # 对于 α = π/2
    pi_half_diffs = []
    for v_idx in range(len(v_list)):
        ax_cos_alpha = ax_max[v_idx, g_index] * np.cos(alpha_list[pi_half_index])
        rho_val = rho[v_idx, g_index, pi_half_index]
        pi_half_diffs.append(abs(rho_val - ax_cos_alpha))
    
    print(f"α = π/2 时，所有速度下的平均差值: {np.mean(pi_half_diffs):.6f}")
    print(f"α = π/2 时，所有速度下的最大差值: {np.max(pi_half_diffs):.6f}")

except FileNotFoundError as e:
    print(f"错误：找不到文件 {e.filename}，请检查路径！")
except Exception as e:
    print(f"处理数据时出错：{str(e)}")