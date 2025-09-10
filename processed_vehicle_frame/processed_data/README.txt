# processed_vehicle_frame 文件夹说明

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
