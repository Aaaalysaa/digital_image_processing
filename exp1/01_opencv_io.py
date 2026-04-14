import cv2
import os

# 获取当前脚本所在目录，确保路径正确
base_path = os.path.dirname(__file__)
img_path = os.path.join(base_path, 'test.jpg')
save_path = os.path.join(base_path, 'output', 'res01_opencv.jpg')

# 1. 读取图像
# cv2.imread 参数: 0 为灰度，1 为彩色
img = cv2.imread(img_path)

if img is None:
    print("无法读取图像，请检查 test.jpg 是否在 exp1 目录下")
else:
    # 2. 显示图像
    # 创建窗口并显示
    cv2.imshow('OpenCV Read Window', img)
    
    # 3. 保存图像
    cv2.imwrite(save_path, img)
    print(f"图像已保存至: {save_path}")

    # 等待按键，0 表示无限等待，然后关闭所有窗口
    cv2.waitKey(0)
    cv2.destroyAllWindows()