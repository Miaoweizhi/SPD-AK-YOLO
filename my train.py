from ultralytics import YOLO
from ultralytics.utils.loss import BboxLoss
if __name__ == '__main__':
    model = YOLO('yolov10n_SPD_AKC1.yaml')
    model.train(data='KITTI.yaml', epochs=300,batch=64,)
# DIoU