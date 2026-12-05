# Bitácora de la práctica U-Net

Registro breve del trabajo y de las decisiones para preparar después la memoria de entrega.

## Objetivo del enunciado

1. Entrenar y evaluar la U-Net base.
2. Reducir progresivamente los canales y observar cuándo empeoran los resultados.
3. Quitar progresivamente las conexiones *skip* y estudiar su efecto.

El cuaderno `nb-09-U-net.ipynb` del profesor se mantiene como referencia de arquitectura y entrenamiento.

## Datos

- Entrenamiento: `money_001`–`money_004` (4 imágenes).
- Test: `money_005`–`money_008` (4 imágenes originales).
- Las etiquetas marcan monedas en blanco y fondo en negro.
- La máscara inicial de `money_008` solo etiquetaba dos monedas, aunque la imagen muestra varias más. Se ha corregido y vuelve a formar parte de las métricas.
- El conjunto es pequeño. Los resultados sirven para este estudio exploratorio, no para afirmar una generalización amplia.

## Entorno

- Python 3.11.9.
- PyTorch 2.15.0 y Torchvision 0.29.2.
- La torre detecta una NVIDIA GeForce RTX 2060 y `torch.cuda.is_available()` devuelve `True` en el entorno CUDA.
- Se fijaron dependencias en `requirements.txt`; `.venv` no se versiona. El entorno de cada colaborador se crea localmente siguiendo `README.md`.

## Ejecuciones y resultados

### Primera ejecución de prueba

- Se entrenaron 200 épocas con `MSELoss` y Adam. La pérdida de entrenamiento terminó alrededor de 0,0008, pero las predicciones binarias tenían muchos falsos positivos.
- Causa identificada: se entrenaba la salida directa para aproximar etiquetas 0/1 y después se umbralizaba la sigmoide a 0,5. Esto equivale a umbralizar la salida original a 0, no a 0,5.
- La superposición también coloreaba el fondo porque los valores cero del mapa `Reds` no eran transparentes.
- Esa pérdida baja era de entrenamiento y no demostraba por sí sola que el modelo generalizara.

### Ejecución corregida en GPU

- Se conservó la salida directa y `MSELoss` del código de referencia; la predicción ahora aplica umbral 0,5 a la salida directa.
- Dispositivo: CUDA en NVIDIA GeForce RTX 2060. Parámetros de la U-Net base: 31.043.521.
- Primera ejecución tras corregir `money_008`: Dice/IoU global 0,9756/0,9524.
- Reejecución de referencia: `money_005` 0,9801/0,9610; `money_006` 0,9925/0,9851; `money_007` 0,9936/0,9873; `money_008` 0,9758/0,9527. Global: 0,9825/0,9655.
- La reejecución completó 200 épocas y terminó con pérdida train 0,000731. La segmentación es buena y consistente en las cuatro muestras.
- La superposición corregida dibuja únicamente los píxeles positivos.
- No se añade early stopping por ahora: no hay un conjunto de validación suficiente y usar test para detener el entrenamiento contaminaría la comparación.

## Datasets adicionales investigados

- [Labeled Images of Sand and Coins v2](https://doi.org/10.5281/zenodo.6232246): 179 imágenes con máscaras binarias listas, licencia CC BY 4.0; fondo de arena.
- [Brazilian Coin Detection Dataset](https://ieee-dataport.org/open-access/brazilian-coin-detection-dataset): hasta 6.021 imágenes con círculos y polígonos convertibles a máscaras, licencia CC BY 4.0; requiere cuenta y tiene fondo blanco controlado.
- Decisión: no incorporar datos externos todavía. El siguiente objetivo es el estudio de canales y *skip connections* del enunciado; las imágenes actuales bastan para una comparación exploratoria, aunque el conjunto sea pequeño.

## Cambios actuales en el cuaderno

- Se mantuvo la estructura del profesor: bloques de dos convoluciones, *encoder*, *decoder*, *skip connections* y convolución final de un canal.
- Se usa vecino más cercano al redimensionar máscaras, para mantener las etiquetas binarias.
- El cuaderno imprime el número de parámetros y calcula Dice e IoU por imagen y globales.
- El cuaderno no contiene comentarios dentro del código; las explicaciones están en celdas Markdown.
- El punto 2 prueba escalas 0,75, 0,5 y 0,25 en una celda; conserva `model` y crea los modelos reducidos en `model_reducido`, sin reiniciar el kernel ni las semillas.
- El punto 3 parte de la base con cuatro conexiones y evalúa variantes con 3, 2, 1 y 0 conexiones activas. La celda conserva `model` y no reinicia el kernel ni las semillas.
- Se retiraron las salidas antiguas de instalación y el checkpoint `.pth`; los pesos no son necesarios para reproducir el entrenamiento.
- `README.md` describe el entorno de forma genérica para los colaboradores, con instalación CPU o CUDA.

## Registro de experimentos

| Experimento | Escala/canales | Skip connections | Parámetros | Dice test | IoU test | Observaciones |
|---|---|---|---:|---:|---:|---|
| U-Net base corregida | 1.0 / 64-128-256-512-1024 | Todas | 31.043.521 | 0,9825 | 0,9655 | 200 épocas; pérdida train 0,000731 |
| Reducción de canales | 0.75 / 48-96-192-384-768 | Todas | 17.465.809 | 0,9838 | 0,9682 | Pendiente de comparar visualmente |
| Reducción de canales | 0.5 / 32-64-128-256-512 | Todas | 7.765.985 | 0,9600 | 0,9231 | Pendiente de comparar visualmente |
| Reducción de canales | 0.25 / 16-32-64-128-256 | Todas | 1.944.049 | 0,9854 | 0,9712 | Mejor global de esta tanda |
| Reducción de canales | 0.125 / 8-16-32-64-128 | Todas | 487.289 | 0,9111 | 0,8367 | Degradación visible en métricas |
| Reducción de canales | 0.0625 / 4-8-16-32-64 | Todas | 122.461 | 0,9508 | 0,9062 | Resultado no monótono |
| Reducción de canales | 0.03125 / 2-4-8-16-32 | Todas | 30.935 | 0,9202 | 0,8521 | Resultado no monótono |
| Reducción de canales | 0.015625 / 1-2-4-8-16 | Todas | 7.894 | 0,2418 | 0,1375 | Colapso de rendimiento |
| Reducción de canales | 0.0078125 / 1-1-2-4-8 | Todas | 2.108 | 0,5236 | 0,3547 | Resultado no monótono |
| Reducción de canales | 0.00390625 / 1-1-1-2-4 | Todas | 670 | 0,7647 | 0,6190 | Resultado no monótono |
| Reducción de canales | 0.001953125 / 1-1-1-1-2 | Todas | 338 | 0,2418 | 0,1375 | Colapso de rendimiento |
| Ablación *skip* | 1.0 | 3 conexiones | Pendiente | Pendiente | Pendiente | Pendiente |
| Ablación *skip* | 1.0 | 2 conexiones | Pendiente | Pendiente | Pendiente | Pendiente |
| Ablación *skip* | 1.0 | 1 conexión | Pendiente | Pendiente | Pendiente | Pendiente |
| Ablación *skip* | 1.0 | 0 conexiones | Pendiente | Pendiente | Pendiente | Pendiente |

## Próximos pasos

1. Entrenar los cuatro modelos del punto 3, quitando `d4`, luego `d3`, `d2` y finalmente `d1`.
2. Comparar Dice/IoU y la gráfica con la base; anotar resultados y número de parámetros.
3. Comparar resultados cuantitativos y visuales, e identificar la reducción máxima que conserva una segmentación aceptable.
4. Valorar más datos solo si hace falta reforzar la evaluación; por ahora, priorizar el estudio pedido en el enunciado.
