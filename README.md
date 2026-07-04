# SPD-AK-YOLO

[简体中文](README.zh-CN.md)

This repository provides the public source code for the SPD-AK-YOLO paper. It releases the paper-related model configurations, core module implementations, training entry points, and validation entry points for experiment reproduction and implementation reference.

## Contents

- Main experiment model config: `ultralytics/cfg/models/v10/yolov10n_SPD_AKC1.yaml`
- SPD ablation config: `ultralytics/cfg/models/v10/yolov10n_SPD.yaml`
- AKConv ablation config: `ultralytics/cfg/models/v10/yolov10n_AKConv.yaml`
- Other ablation configs: `ultralytics/cfg/models/v10/yolov10n_SWS.yaml`, `ultralytics/cfg/models/v10/yolov10n_SPPF_improve.yaml`
- Core module implementations: `ultralytics/nn/modules/conv.py`, `ultralytics/nn/modules/block.py`
- Module registration files: `ultralytics/nn/modules/__init__.py`, `ultralytics/nn/tasks.py`
- Training example: `my train.py`
- Validation example: `my_val.py`

The main paper model uses `yolov10n_SPD_AKC1.yaml`, which introduces SPD/space-to-depth feature rearrangement and AKConv-related convolution modules into a YOLOv10n detection network to improve feature representation for object detection.

## Dataset

The default experiment uses KITTI-format object detection data:

- Config file: `ultralytics/cfg/datasets/KITTI.yaml`
- Number of classes: 3
- Class names: `Car`, `Cyclist`, `Pedestrian`

The paths in `KITTI.yaml` come from the training environment. Replace them with local dataset paths before reproducing experiments, for example:

```yaml
train: /path/to/KITTI/train/images
val: /path/to/KITTI/valid/images
test: /path/to/KITTI/test/images

nc: 3
names: ["Car", "Cyclist", "Pedestrian"]
```

## Installation

Run from the repository root:

```bash
pip install -r requirement.txt
pip install -e .
```

## Training

Recommended command:

```bash
yolo detect train \
  model=ultralytics/cfg/models/v10/yolov10n_SPD_AKC1.yaml \
  data=ultralytics/cfg/datasets/KITTI.yaml \
  epochs=300 \
  batch=64
```

You can also use the included training script:

```bash
python "my train.py"
```

Before running, make sure `KITTI.yaml` points to valid local dataset paths.

## Validation

Validate with your trained checkpoint:

```bash
yolo detect val \
  model=runs/detect/train/weights/best.pt \
  data=ultralytics/cfg/datasets/KITTI.yaml \
  batch=16
```

Update the checkpoint path in `my_val.py` according to your own training output before using it.

## Reproduction Notes

- This repository releases paper-related source code and configuration files, not dataset files.
- If trained weights are not released separately, generate them with the training process above.
- Results may vary with dataset splits, training parameters, random seeds, hardware, and dependency versions.
- Other files in the repository support code execution; use the configurations and modules listed in this README as the paper-specific reference.

## Citation

If this repository is useful for your research, please cite the SPD-AK-YOLO paper corresponding to this public source code.

## License

Use, modification, and redistribution of this repository must follow the [LICENSE](LICENSE) terms.
