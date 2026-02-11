from PIL import Image
import os
os.makedirs('assets', exist_ok=True)
Image.new('RGB', (80,80), 'red').save('assets/angolo_finestra.png')
print('Created assets/angolo_finestra.png')
