import cv2
import matplotlib.pyplot as plt
import os

base_path = os.path.dirname(__file__)
img = cv2.imread(os.path.join(base_path, 'test.jpg'))

# 重要：OpenCV 读入是 BGR 格式，Matplotlib 需要 RGB 格式
# 如果不转换，人脸会发蓝
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 1. 使用 Matplotlib 绘图
plt.figure(figsize=(10, 8))
plt.subplot(1, 2, 1)
plt.imshow(img) # 直接显示 BGR (颜色是错的)
plt.title('Incorrect (BGR)')

plt.subplot(1, 2, 2)
plt.imshow(img_rgb) # 显示转换后的 RGB (颜色正确)
plt.title('Correct (RGB)')

# 2. 保存 Matplotlib 结果
save_path = os.path.join(base_path, 'output', 'res03_matplotlib.png')
plt.savefig(save_path)
print(f"Matplotlib 结果已保存至: {save_path}")

plt.show()

# ----------------------
# 1. 创建画布
# ----------------------
fig, ax = plt.subplots(figsize=(6, 6), dpi=100)
ax.set_xlim(0, 500)
ax.set_ylim(0, 500)
ax.invert_yaxis()  # 让坐标和 OpenCV 一致（从上到下）

# ----------------------
# 2. 画绿色外圆
# ----------------------
circle = plt.Circle((250, 250), radius=200, color='g', linewidth=5, fill=False)
ax.add_patch(circle)

# ----------------------
# 3. 画蓝色矩形
# ----------------------
rect = plt.Rectangle((150, 100), 200, 300, color='b', linewidth=5, fill=False)
ax.add_patch(rect)

# ----------------------
# 4. 画红色对角线
# ----------------------
ax.plot([150, 350], [100, 400], color='r', linewidth=5)

# ----------------------
# 5. 画黄色对角线
# ----------------------
ax.plot([350, 150], [100, 400], color='gold', linewidth=5)

# ----------------------
# 6. 显示图像
# ----------------------
ax.set_aspect('equal')
plt.title('Matplotlib 绘制图像')
save_path = os.path.join(base_path, 'output', 'res04_matplotlib_drawing.png')
plt.savefig(save_path)
print(f"Matplotlib 结果已保存至: {save_path}")
plt.show()