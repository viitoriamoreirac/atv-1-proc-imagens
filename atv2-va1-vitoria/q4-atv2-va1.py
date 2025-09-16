import numpy as np
import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
resultados_dir = os.path.join(base_dir, 'resultados')
os.makedirs(resultados_dir, exist_ok=True)

# Cria uma imagem onde cada coluna tem valor de 0 a 127
linha = np.arange(128, dtype=np.uint8) // 2
imagem = np.tile(linha, (128, 1))

cv2.imwrite(os.path.join(resultados_dir, 'atv2-va1-q4.png'), imagem)
