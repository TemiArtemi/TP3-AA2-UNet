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
- Métricas corregidas de la última ejecución, facilitadas por el usuario: `money_005` Dice/IoU 0,9736/0,9486; `money_006` 0,9918/0,9838; `money_007` 0,9874/0,9751; `money_008` 0,9663/0,9348. Global: 0,9756/0,9524.
- La segmentación es buena y consistente en las cuatro muestras de test.
- Las cifras anteriores que aparecían en salidas antiguas del notebook eran obsoletas y quedan sustituidas por estas.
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
- El punto 3 quita las conexiones *skip* progresivamente mediante `SKIP_CONNECTIONS`.
- Se retiraron las salidas antiguas de instalación y el checkpoint `.pth`; los pesos no son necesarios para reproducir el entrenamiento.
- `README.md` describe el entorno de forma genérica para los colaboradores, con instalación CPU o CUDA.

## Registro de experimentos

| Experimento | Escala/canales | Skip connections | Parámetros | Dice test | IoU test | Observaciones |
|---|---|---|---:|---:|---:|---|
| U-Net base corregida | 1.0 / 64-128-256-512-1024 | Todas | 31.043.521 | 0,9756 | 0,9524 | Métricas actualizadas; buen resultado en las cuatro imágenes |
| Reducción de canales | 0.75 / 48-96-192-384-768 | Todas | 17.465.809 | Pendiente | Pendiente | Pendiente |
| Reducción de canales | 0.5 / 32-64-128-256-512 | Todas | 7.765.985 | Pendiente | Pendiente | Pendiente |
| Reducción de canales | 0.25 / 16-32-64-128-256 | Todas | 1.944.049 | Pendiente | Pendiente | Pendiente |
| Ablación *skip* | 1.0 | Pendiente por niveles | Pendiente | Pendiente | Pendiente | Pendiente |

## Próximos pasos

1. Ejecutar las tres reducciones de canales en la celda del punto 2; anotar métricas y número de parámetros.
2. Restaurar los canales base y eliminar una conexión *skip* cada vez. El orden de `SKIP_CONNECTIONS` es `d1`, `d2`, `d3`, `d4`.
3. Comparar resultados cuantitativos y visuales, e identificar la reducción máxima que conserva una segmentación aceptable.
4. Valorar más datos solo si hace falta reforzar la evaluación; por ahora, priorizar el estudio pedido en el enunciado.
