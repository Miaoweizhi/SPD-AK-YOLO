# SPD-AK-YOLO

[English](README.md)

本仓库为 SPD-AK-YOLO 论文的公开源码，用于公开论文中的模型结构配置、核心模块实现、训练与验证入口，便于复现实验和查阅实现细节。

## 项目内容

- 主实验模型配置：`ultralytics/cfg/models/v10/yolov10n_SPD_AKC1.yaml`
- SPD 消融实验配置：`ultralytics/cfg/models/v10/yolov10n_SPD.yaml`
- AKConv 消融实验配置：`ultralytics/cfg/models/v10/yolov10n_AKConv.yaml`
- 其他消融实验配置：`ultralytics/cfg/models/v10/yolov10n_SWS.yaml`、`ultralytics/cfg/models/v10/yolov10n_SPPF_improve.yaml`
- 核心模块实现：`ultralytics/nn/modules/conv.py`、`ultralytics/nn/modules/block.py`
- 模块注册位置：`ultralytics/nn/modules/__init__.py`、`ultralytics/nn/tasks.py`
- 训练入口示例：`my train.py`
- 验证入口示例：`my_val.py`

论文主模型使用 `yolov10n_SPD_AKC1.yaml`，在 YOLOv10n 检测网络基础上引入 SPD/space-to-depth 特征重排和 AKConv 相关卷积模块，用于提升目标检测任务中的特征表达能力。

## 数据集

默认实验使用 KITTI 格式目标检测数据：

- 配置文件：`ultralytics/cfg/datasets/KITTI.yaml`
- 类别数量：3
- 类别名称：`Car`、`Cyclist`、`Pedestrian`

当前 `KITTI.yaml` 中的路径来自训练环境中的本地路径，复现实验前请替换为本机数据集路径，例如：

```yaml
train: /path/to/KITTI/train/images
val: /path/to/KITTI/valid/images
test: /path/to/KITTI/test/images

nc: 3
names: ["Car", "Cyclist", "Pedestrian"]
```

## 环境安装

在仓库根目录执行：

```bash
pip install -r requirement.txt
pip install -e .
```

## 训练

推荐使用命令行训练：

```bash
yolo detect train \
  model=ultralytics/cfg/models/v10/yolov10n_SPD_AKC1.yaml \
  data=ultralytics/cfg/datasets/KITTI.yaml \
  epochs=300 \
  batch=64
```

也可以使用仓库中的训练脚本：

```bash
python "my train.py"
```

运行前请确认 `KITTI.yaml` 中的数据集路径已经改成本机路径。

## 验证

使用训练得到的权重进行验证：

```bash
yolo detect val \
  model=runs/detect/train/weights/best.pt \
  data=ultralytics/cfg/datasets/KITTI.yaml \
  batch=16
```

`my_val.py` 中的权重路径需要根据本机训练结果自行修改。

## 复现说明

- 本仓库公开论文相关源码和配置文件，不包含数据集文件。
- 训练权重如未单独发布，需要按上述训练流程自行生成。
- 实验结果可能受数据划分、训练参数、随机种子、硬件环境和依赖版本影响。
- 仓库中的其他文件主要用于支撑代码运行，论文方法请以本文档列出的配置和模块为准。

## 引用

如果本仓库对你的研究有帮助，请引用与本公开源码对应的 SPD-AK-YOLO 论文。

## 许可证

使用、修改或分发本仓库代码时，请遵守仓库中的 [LICENSE](LICENSE) 许可证要求。
