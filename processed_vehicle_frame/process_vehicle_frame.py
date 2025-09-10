import os
import numpy as np
import pandas as pd
from pathlib import Path

# 获取脚本所在目录并计算输入/输出路径
script_path = Path(__file__).resolve()
print(f"脚本绝对路径：{script_path}")
script_dir = script_path.parent
print(f"脚本目录：{script_dir}")
project_root = script_dir.parent  # 向上一级到 online_3D_racing_line_planning
print(f"计算出的项目根目录：{project_root}")
input_dir = project_root / "data" / "gg_diagrams" / "dallaraAV21" / "vehicle_frame"
print(f"输入路径：{input_dir}")
output_dir = script_dir / "processed_data"  # 输出到 processed_data 子文件夹

# 创建输出子文件夹，如果已存在则不报错
output_dir.mkdir(exist_ok=True)

# 检查输入路径是否存在
if not input_dir.exists():
    print(f"错误：输入路径 {input_dir} 不存在，请检查！")
    print(f"当前工作目录：{Path.cwd()}")
    exit(1)

# 说明文档内容，描述文件夹和文件的用途
readme_content = """# processed_vehicle_frame 文件夹说明

## 概述
`processed_vehicle_frame` 文件夹下的 `processed_data` 子文件夹包含从 `data/gg_diagrams/dallaraAV21/vehicle_frame` 目录中的 gg-diagram 数据转换而来的 CSV 文件。每个 CSV 文件对应一个原始的 `.npy` 文件。

## 文件列表
每个 .npy 文件都被转换为对应的 .csv 文件：
- [alpha_list.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/alpha_list.npy) -> `alpha_list.csv`
- [ax_max.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/ax_max.npy) -> `ax_max.csv`
- [ax_min.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/ax_min.npy) -> `ax_min.csv`
- [ay_max.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/ay_max.npy) -> `ay_max.csv`
- [g_list.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/g_list.npy) -> `g_list.csv`
- [gg_exponent.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/gg_exponent.npy) -> `gg_exponent.csv`
- [rho.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/rho.npy) -> `rho.csv`
- [v_list.npy](file:///home/a2rl/Desktop/online_3D_racing_line_planning/data/gg_diagrams/dallaraAV21/vehicle_frame/v_list.npy) -> `v_list.csv`

## 文件用途
这些 CSV 文件为车辆框架下的 gg-diagram 数据提供了结构化表示，适用于离线和在线赛车线规划。数据可用于：
- 在全局赛车线生成（[gen_global_racing_line.py](file:///home/a2rl/Desktop/online_3D_racing_line_planning/global_racing_line/gen_global_racing_line.py)）中定义车辆性能约束。
- 为局部赛车线生成（[sim_local_racing_line.py](file:///home/a2rl/Desktop/online_3D_racing_line_planning/local_racing_line/sim_local_racing_line.py)）提供查找表。
- 使用 [plot_gg_diagrams.py](file:///home/a2rl/Desktop/online_3D_racing_line_planning/gg_diagram_generation/plot_gg_diagrams.py) 等脚本可视化车辆性能边界。

## 注意事项
- 数据直接从 .npy 文件转换而来，未进行截断或对齐处理。
- 如果数据格式或内容不一致，请检查 `gg_diagram_generation` 中的生成脚本。
- 确保 Python 环境中包含所需包（`numpy`、`pandas`），如 [requirements.txt](file:///home/a2rl/Desktop/online_3D_racing_line_planning/requirements.txt) 中指定。

由 process_vehicle_frame.py 于 2025-09-06 生成。
"""

# 保存说明文档到输出子文件夹
readme_path = output_dir / "README.txt"
with open(readme_path, "w") as f:
    f.write(readme_content)

# 获取输入目录中的所有.npy文件
npy_files = list(input_dir.glob("*.npy"))
print(f"找到 {len(npy_files)} 个 .npy 文件")

# 逐个处理.npy文件并转换为.csv文件
converted_files = 0
for npy_file in npy_files:
    try:
        # 加载.npy文件
        data = np.load(npy_file)
        print(f"加载 {npy_file.name}，形状：{data.shape}")
        
        # 创建DataFrame
        if data.ndim == 1:
            # 一维数组
            df = pd.DataFrame({npy_file.stem: data})
        elif data.ndim == 2:
            # 二维数组，每列作为一个变量
            df = pd.DataFrame(data)
            # 重命名列
            df.columns = [f"{npy_file.stem}_col_{i}" for i in range(df.shape[1])]
        else:
            # 多维数组，展平处理
            flattened = data.flatten()
            df = pd.DataFrame({npy_file.stem: flattened})
        
        # 生成输出文件名
        csv_filename = npy_file.stem + ".csv"
        output_file = output_dir / csv_filename
        
        # 保存为CSV
        df.to_csv(output_file, index=False)
        print(f"生成 CSV 文件：{output_file}")
        
        if output_file.exists():
            print(f"验证：{output_file} 已成功生成，文件大小：{os.path.getsize(output_file)} 字节")
            converted_files += 1
        else:
            print(f"警告：{output_file} 未生成，请检查！")
            
    except FileNotFoundError as e:
        print(f"错误：找不到文件 {e.filename}，请检查路径！")
    except Exception as e:
        print(f"处理文件 {npy_file.name} 时出错：{str(e)}")

print(f"处理完成。成功转换 {converted_files}/{len(npy_files)} 个文件。")
print("请检查 'processed_vehicle_frame/processed_data' 文件夹中的 CSV 文件和 README.txt。")