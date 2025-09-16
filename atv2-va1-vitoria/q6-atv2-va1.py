import numpy as np
import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
resultados_dir = os.path.join(base_dir, 'resultados')
os.makedirs(resultados_dir, exist_ok=True)

# Cria uma imagem RGB vermelha
imagem = np.zeros((128, 128, 3), dtype=np.uint8)
imagem[:, :, 2] = 255

cv2.imwrite(os.path.join(resultados_dir, 'atv2-va1-q6.png'), imagem)
