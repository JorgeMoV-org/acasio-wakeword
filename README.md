# acasio-wakeword

Wake word **«Acasio»** en espanol para microWakeWord (ESPHome), para el altavoz Acasio.

- `acasio_colab.ipynb` — notebook de entrenamiento (Colab, GPU T4 recomendado). Adaptado del
  notebook oficial de kahrendt/microWakeWord; usa muestras positivas propias (edge-tts espanol).
- `acasio_samples.zip` — 165 wav 16 kHz mono de «Acasio» en 14 voces espanolas.
- `make_samples.py` — script que genero las muestras (edge-tts).

Uso: abrir el notebook en Colab, activar GPU, ejecutar las celdas en orden. La ultima celda
imprime el `.tflite` (streaming quantized) en base64. Licencias de los datasets de aumento
(AudioSet, FMA, MIT RIR): uso personal/no comercial.
