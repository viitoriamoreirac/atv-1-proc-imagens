import numpy as np
import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
resultados_dir = os.path.join(base_dir, 'resultados')
os.makedirs(resultados_dir, exist_ok=True)

img = np.random.randint(0, 201, (128, 128, 3), dtype=np.uint8)
img_plus = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(resultados_dir, 'atv2-va1-q19.png'), img_plus)
