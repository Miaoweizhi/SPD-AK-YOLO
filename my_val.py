from ultralytics import YOLO
if __name__ == '__main__':
    model = YOLO(r'E:\czc\YOLOv10\ultralytics-main\runs\detect\train_v10n_0.849\weights\best.pt')
    model.val(data='KITTI.yaml',batch=16,)
