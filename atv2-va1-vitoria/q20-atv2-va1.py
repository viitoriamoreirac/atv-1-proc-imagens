import numpy as np
import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
resultados_dir = os.path.join(base_dir, 'resultados')
os.makedirs(resultados_dir, exist_ok=True)

img = np.random.randint(0, 256, (128, 128), dtype=np.uint8)
img_norm = img.astype(np.float32) / 255.0

np.save(os.path.join(resultados_dir, 'atv2-va1-q20.npy'), img_norm)

img_to_show = (img_norm * 255).astype(np.uint8)
cv2.imwrite(os.path.join(resultados_dir, 'atv2-va1-q20.png'), img_to_show)
