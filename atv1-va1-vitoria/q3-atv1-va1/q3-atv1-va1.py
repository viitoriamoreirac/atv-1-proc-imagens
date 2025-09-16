import cv2
import os
from datetime import datetime

def crop_image(img_path, largura, altura, x=0, y=0):
    img = cv2.imread(img_path)
    if img is None:
        print(f'Erro ao ler {img_path}')
        return None
    # Recorta a sub-região (x, y, largura, altura)
    cropped = img[y:y+altura, x:x+largura]
    return cropped

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    resultados_dir = os.path.join(base_dir, 'resultados')
    os.makedirs(resultados_dir, exist_ok=True)
    data_dir = os.path.join(base_dir, '..', 'data')
    imagens = [f for f in os.listdir(data_dir) if f.lower().endswith('.png')]
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    largura = 128
    altura = 128
    x = 0
    y = 0
    for nome_img in imagens:
        caminho_img = os.path.join(data_dir, nome_img)
        cropped = crop_image(caminho_img, largura, altura, x, y)
        if cropped is not None:
            cv2.imwrite(os.path.join(resultados_dir, f'{nome_img[:-4]}_crop_{largura}x{altura}_{timestamp}.png'), cropped)
    print('Recortes salvos em resultados!')

if __name__ == '__main__':
    main()
