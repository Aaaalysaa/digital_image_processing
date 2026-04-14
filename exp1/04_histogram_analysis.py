import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# 1. 创建一个灰度画布 (0-255 范围)
canvas = np.zeros((300, 300), dtype="uint8")

# 2. 绘制几个不同灰度值的图形
# 绘制一个亮度为 100 的矩形
cv2.rectangle(canvas, (20, 50), (200, 250), 100, -1)
# 绘制一个亮度为 200 的圆
cv2.circle(canvas, (200, 150), 80, 200, -1)
# 绘制一些亮度为 255 的随机线条
cv2.line(canvas, (0, 280), (300, 280), 255, 5)

# 3. 计算直方图
hist = cv2.calcHist([canvas], [0], None, [256], [0, 256])

# 4. 显示结果（优化直方图样式）
plt.figure(figsize=(12, 5))

# 左侧显示图像
plt.subplot(1, 2, 1)
plt.imshow(canvas, cmap='gray')
plt.title('Generated Shapes')

# 右侧显示直方图
plt.subplot(1, 2, 2)
# 加宽 + 加高 + 醒目颜色
plt.plot(hist, color='blue', linewidth=3)  # 线更粗
plt.title('Grayscale Histogram', fontsize=12)
plt.xlabel('Pixel Intensity')
plt.ylabel('Pixel Count')
plt.xlim([0, 256])
plt.ylim([0, max(hist) * 1.2])  # 顶部留空，更美观
plt.grid(alpha=0.3)  # 加网格，更易看

# 自动调整布局
plt.tight_layout()

# 保存直方图结果
base_path = os.path.dirname(__file__)
save_path = os.path.join(base_path, 'output', 'res04_histogram.png')

plt.savefig(save_path, dpi=300, bbox_inches='tight')
plt.show()