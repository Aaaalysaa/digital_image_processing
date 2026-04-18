import os
import cv2
import numpy as np

base_path = os.path.dirname(__file__)
# 1. 创建空白画布（白底）
height, width = 500, 500
img = np.ones((height, width, 3), dtype=np.uint8) * 255  # 白色背景

# 2. 定义关键位置
# 蓝色矩形的四个角（OpenCV坐标(x,y)）
rect_top_left = (150, 100)
rect_bottom_right = (350, 400)

# 矩形对角线端点
red_line_p1 = (150, 100)
red_line_p2 = (350, 400)
yellow_line_p1 = (350, 100)
yellow_line_p2 = (150, 400)

# 外圆的圆心和半径
circle_center = (250, 250)
circle_radius = 200

# 3. 绘制绿色外圆
cv2.circle(
    img,
    center=circle_center,
    radius=circle_radius,
    color=(0, 255, 0),  # BGR 绿色
    thickness=5
)

# 4. 绘制蓝色矩形边框
cv2.rectangle(
    img,
    pt1=rect_top_left,
    pt2=rect_bottom_right,
    color=(255, 0, 0),  # BGR 蓝色
    thickness=5
)

# 5. 绘制红色对角线
cv2.line(
    img,
    pt1=red_line_p1,
    pt2=red_line_p2,
    color=(0, 0, 255),  # BGR 红色
    thickness=5
)

# 6. 绘制黄色对角线
cv2.line(
    img,
    pt1=yellow_line_p1,
    pt2=yellow_line_p2,
    color=(0, 255, 255),  # BGR 黄色
    thickness=5
)

# 保存图片（关键修改）
output_dir = os.path.join(base_path, "output")
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

save_path = os.path.join(output_dir, "my_drawing.png")
cv2.imwrite(save_path, img)
print("✅ 图片已成功保存到：", save_path)

cv2.waitKey(0)
cv2.destroyAllWindows()