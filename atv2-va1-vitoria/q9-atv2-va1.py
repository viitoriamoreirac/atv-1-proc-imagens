import numpy as np
import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
resultados_dir = os.path.join(base_dir, 'resultados')
os.makedirs(resultados_dir, exist_ok=True)

imagem = np.zeros((128, 128, 3), dtype=np.uint8)

# Quadrantes: superior esquerdo (vermelho), superior direito (verde),
# inferior esquerdo (azul), inferior direito (preto)

# Superior esquerdo - vermelho
imagem[0:64, 0:64, 2] = 255
# Superior direito - verde
imagem[0:64, 64:128, 1] = 255
# Inferior esquerdo - azul
imagem[64:128, 0:64, 0] = 255
# Inferior direito - preto (já está zerado)

cv2.imwrite(os.path.join(resultados_dir, 'atv2-va1-q9.png'), imagem)
