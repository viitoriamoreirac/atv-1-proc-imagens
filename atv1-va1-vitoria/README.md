# Processamento de Imagens - Atividade 1

## Estrutura do Projeto

```
├── data/
│   ├── imagens utilizadas
├── q1-atv1-va1/
│   ├── q1-atv1-va1.py
│   └── resultados/
├── q2-atv1-va1/
│   ├── q2-atv1-va1.py
│   └── resultados/
├── q3-atv1-va1/
│   ├── q3-atv1-va1.py
│   └── resultados/
└── README.md
```

## Instalação dos requisitos

O projeto utiliza Python 3 e as seguintes bibliotecas:
- Pillow
- OpenCV (opencv-python)
- numpy

Para instalar, execute:

```powershell
python -m venv venv
venv\Scripts\activate
pip install pillow opencv-python numpy
```

## Descrição dos arquivos

- **q1-atv1-va1/q1-atv1-va1.py**: Cria duas imagens: uma preta (28x28) e outra azul (256x256), salvando-as em `resultados`.
- **q2-atv1-va1/q2-atv1-va1.py**: Carrega todas as imagens da pasta `data` e salva versões em RGB, BGR e tons de cinza em `resultados`.
- **q3-atv1-va1/q3-atv1-va1.py**: Recorta uma sub-região de cada imagem da pasta `data` (padrão 128x128 pixels do canto superior esquerdo) e salva em `resultados`.

## Como executar os scripts

1. Ative o ambiente virtual:
   ```powershell
   venv\Scripts\activate
   ```
2. Execute o script desejado:
   ```powershell
   python q1-atv1-va1/q1-atv1-va1.py
   python q2-atv1-va1/q2-atv1-va1.py
   python q3-atv1-va1/q3-atv1-va1.py
   ```

Os resultados serão salvos nas respectivas pastas `resultados` de cada questão.
