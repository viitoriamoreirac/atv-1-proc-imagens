from PIL import Image
import cv2
import numpy as np
import os
from datetime import datetime

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    resultados_dir = os.path.join(base_dir, 'resultados')
    os.makedirs(resultados_dir, exist_ok=True)
    data_dir = os.path.join(base_dir, '..', 'data')

    imagens = [f for f in os.listdir(data_dir) if f.lower().endswith('.png')]
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    for nome_img in imagens:
        caminho_img = os.path.join(data_dir, nome_img)
        img_bgr = cv2.imread(caminho_img)
        if img_bgr is None:
            print(f'Erro ao ler {nome_img}')
            continue
        cv2.imwrite(os.path.join(resultados_dir, f'{nome_img[:-4]}_BGR_{timestamp}.png'), img_bgr)
        img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
        cv2.imwrite(os.path.join(resultados_dir, f'{nome_img[:-4]}_RGB_{timestamp}.png'), img_rgb)
        img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        cv2.imwrite(os.path.join(resultados_dir, f'{nome_img[:-4]}_GRAY_{timestamp}.png'), img_gray)
    print('Imagens processadas e salvas em resultados!')

if __name__ == '__main__':
    main()
