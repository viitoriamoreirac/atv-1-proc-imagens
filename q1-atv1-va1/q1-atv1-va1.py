from PIL import Image
import os
from datetime import datetime

def main():
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        resultados_dir = os.path.join(base_dir, 'resultados')
        os.makedirs(resultados_dir, exist_ok=True)

        img_black = Image.new('RGB', (28, 28), (0, 0, 0))
        img_blue = Image.new('RGB', (256, 256), (0, 0, 200))

        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        img_black.save(os.path.join(resultados_dir, f'black_img_{timestamp}.png'))
        img_blue.save(os.path.join(resultados_dir, f'blue_img_{timestamp}.png'))
        print('Imagens salvas em q1-atv1-va1/resultados!')
    except Exception as e:
        print(f'Erro ao salvar imagens: {e}')

if __name__ == '__main__':
    main()
