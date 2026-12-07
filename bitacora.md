# Bitácora de la práctica U-Net

Registro breve del trabajo y de las decisiones para preparar después la memoria de entrega.

## Objetivo del enunciado

1. Entrenar y evaluar la U-Net base.
2. Reducir progresivamente los canales y observar cuándo empeoran los resultados.
3. Quitar progresivamente las conexiones *skip* y estudiar su efecto.

El cuaderno `codigo_referencia.ipynb` conserva la referencia del profesor para arquitectura y entrenamiento.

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
- Última reejecución de referencia: `money_005` 0,9872/0,9747; `money_006` 0,9962/0,9924; `money_007` 0,9964/0,9928; `money_008` 0,9788/0,9585. Global: 0,9862/0,9728.
- La reejecución completó 200 épocas y terminó con pérdida train 0,000731. La segmentación es buena y consistente en las cuatro muestras.
- La superposición corregida dibuja únicamente los píxeles positivos.
- No se añade early stopping por ahora: no hay un conjunto de validación suficiente y usar test para detener el entrenamiento contaminaría la comparación.
- Las métricas de reducción y de *skip* no son estrictamente monótonas. Cada variante se entrenó una vez, con inicializaciones y orden de lotes distintos; con cuatro imágenes por partición, las diferencias pequeñas son ruidosas.
- El IoU cero de la base en la gráfica de *skip* era un error de variable compartida: el bucle de anotación de la gráfica de canales sobrescribía `iou` con el IoU de la última reducción. Se conserva `base_iou` y se usan nombres distintos en la gráfica.
- La gráfica de canales ahora incluye la base y ordena de más a menos parámetros; la de *skip* ordena desde cero conexiones eliminadas hasta todas eliminadas.

## Datasets adicionales investigados

- [Labeled Images of Sand and Coins v2](https://doi.org/10.5281/zenodo.6232246): 179 imágenes JPEG y 179 máscaras binarias JPEG listas, licencia CC BY 4.0; fondo de arena. Los archivos ZIP originales pesan 472.196.110 y 2.975.280 bytes. Las máscaras usan blanco para moneda y negro para fondo; por la compresión JPEG se umbralizan a 128.
- [Brazilian Coin Detection Dataset](https://ieee-dataport.org/open-access/brazilian-coin-detection-dataset): hasta 6.021 imágenes con círculos y polígonos convertibles a máscaras, licencia CC BY 4.0; requiere cuenta y tiene fondo blanco controlado.
- Decisión inicial: no incorporar datos externos durante la primera parte. Para la segunda se elige `Labeled Images of Sand and Coins v2`, por incluir máscaras listas y no requerir cuenta. Se mantiene separado del conjunto original para no mezclar dominios.
- Cita: Buscombe, D. (2022). *Labeled Images of Sand and Coins v2*. Zenodo. https://doi.org/10.5281/zenodo.6232246

## Cambios actuales en el cuaderno

- Se conserva la estructura del cuaderno del profesor: bloques de dos convoluciones, *encoder*, *decoder*, *skip connections* y salida de un canal. La normalización por lotes sigue presente.
- Las máscaras se redimensionan con vecino más cercano. El cuaderno calcula Dice e IoU por muestra y globales, y conserva las visualizaciones de imágenes reales y predicciones.
- El punto 2 reduce canales y expresa el porcentaje respecto a la base. El código corregido detiene la siguiente ejecución cuando no se predice ningún píxel positivo.
- El punto 3 presenta las 16 combinaciones de `d1`, `d2`, `d3` y `d4`; la base `(1, 1, 1, 1)` se reutiliza como referencia.
- El punto 4 compara la base, la configuración elegida de canales, la configuración elegida de *skips* y ambas juntas. Para elegir variantes se usa una tolerancia de 0,02 en Dice e IoU respecto a la base.
- `run_notebook.py` ejecuta las celdas en orden y guarda el cuaderno tras cada celda de código. Las celdas de entrenamiento de la primera parte usan 200 épocas.
- El cuaderno no contiene comentarios en el código; las explicaciones y decisiones están en celdas Markdown.
- `evaluacion_modelo_base.ipynb` es el cuaderno breve para explicar la arquitectura y evaluar la U-Net base. Expone las tuplas `CHANNELS` y `SKIP_CONNECTIONS`, entrena 200 épocas y reproduce Dice/IoU global de 0,9862/0,9728 en el conjunto original.

## Resultados de la ejecución completa

Las salidas de las 37 celdas de código quedaron guardadas en el commit `4d71662` (`Conserva ejecución completa exploratoria`). La base se entrenó durante 200 épocas en CUDA sobre una NVIDIA GeForce RTX 2060; terminó con pérdida de entrenamiento 0,000945. Su resultado global fue Dice 0,9862 e IoU 0,9728.

### Reducción de canales

| Canales respecto a la base | Canales por etapa | Parámetros | Dice test | IoU test | Interpretación |
|---:|---|---:|---:|---:|---|
| 100 % | 64-128-256-512-1024 | 31.043.521 | 0,9862 | 0,9728 | Base |
| 75 % | 48-96-192-384-768 | 17.465.809 | 0,5702 | 0,3988 | Resultado atípicamente bajo |
| 50 % | 32-64-128-256-512 | 7.765.985 | 0,9756 | 0,9524 | — |
| 25 % | 16-32-64-128-256 | 1.944.049 | 0,9715 | 0,9446 | — |
| 12,5 % | 8-16-32-64-128 | 487.289 | 0,9855 | 0,9713 | Mantiene puntuaciones cercanas a la base con cerca del 1,6 % de sus parámetros |
| 6,25 % | 4-8-16-32-64 | 122.461 | 0,9454 | 0,8965 | — |
| 3,125 % | 2-4-8-16-32 | 30.935 | 0,0000 | 0,0000 | Primera configuración sin píxeles positivos predichos; es el límite válido solicitado |

Por un error en la condición de parada de esa ejecución, también se entrenaron escalas menores. Se registran para mantener trazabilidad, pero **se excluyen del análisis y de la conclusión sobre la reducción progresiva**:

| Escala ejecutada después del límite | Canales | Dice test | IoU test | Nota |
|---:|---|---:|---:|---|
| 1,5625 % | 1-2-4-8-16 | 0,0000 | 0,0000 | Sin píxeles positivos |
| 0,78125 % | 1-1-2-4-8 | 0,9433 | 0,8927 | Recuperación no monótona; fuera del análisis |
| 0,390625 % | 1-1-1-2-4 | 0,3588 | 0,2186 | Fuera del análisis |
| 0,1953125 % | 1-1-1-1-2 | 0,0000 | 0,0000 | Sin píxeles positivos; fuera del análisis |

La condición se corrigió después para comprobar que la suma de píxeles predichos sea cero. Por eso las salidas guardadas todavía incluyen las cuatro escalas accidentales, aunque el código actual ya tiene el corte corregido.

### Combinaciones de conexiones *skip*

El orden de bits es `d1`, `d2`, `d3`, `d4`. Cada configuración se entrenó una vez; `(1, 1, 1, 1)` corresponde a la base.

| Configuración | Dice test | IoU test |
|---|---:|---:|
| `(1, 1, 1, 1)` | 0,9862 | 0,9728 |
| `(1, 1, 1, 0)` | 0,9853 | 0,9710 |
| `(1, 1, 0, 1)` | 0,9883 | 0,9768 |
| `(1, 1, 0, 0)` | 0,9754 | 0,9519 |
| `(1, 0, 1, 1)` | 0,9822 | 0,9651 |
| `(1, 0, 1, 0)` | 0,9891 | 0,9784 |
| `(1, 0, 0, 1)` | 0,9613 | 0,9255 |
| `(1, 0, 0, 0)` | 0,9394 | 0,8856 |
| `(0, 1, 1, 1)` | 0,9858 | 0,9719 |
| `(0, 1, 1, 0)` | 0,9824 | 0,9654 |
| `(0, 1, 0, 1)` | 0,9900 | 0,9802 |
| `(0, 1, 0, 0)` | 0,9876 | 0,9754 |
| `(0, 0, 1, 1)` | 0,8094 | 0,6799 |
| `(0, 0, 1, 0)` | 0,9869 | 0,9742 |
| `(0, 0, 0, 1)` | 0,9809 | 0,9626 |
| `(0, 0, 0, 0)` | 0,9696 | 0,9410 |

La mejor puntuación de esta ejecución fue `(0, 1, 0, 1)` y la más baja `(0, 0, 1, 1)`. La diferencia pequeña entre la mejor configuración y la base no es suficiente para afirmar que sea una mejora reproducible.

### Estudio conjunto

La regla de selección aceptó una caída máxima de 0,02 en ambas métricas. Eligió canales `(8, 16, 32, 64, 128)` y *skips* `(0, 1, 0, 0)`:

| Variante | Canales | *Skip* | Dice test | IoU test |
|---|---|---|---:|---:|
| Base | 64-128-256-512-1024 | `(1, 1, 1, 1)` | 0,9862 | 0,9728 |
| Canales | 8-16-32-64-128 | `(1, 1, 1, 1)` | 0,9855 | 0,9713 |
| *Skip* | 64-128-256-512-1024 | `(0, 1, 0, 0)` | 0,9876 | 0,9754 |
| Canales + *skip* | 8-16-32-64-128 | `(0, 1, 0, 0)` | 0,2485 | 0,1419 |

La combinación empeoró mucho respecto a cada cambio aislado. Es un resultado que conviene analizar visualmente, no una prueba concluyente: cada configuración se entrenó una vez y el conjunto solo tiene cuatro imágenes de test. Las puntuaciones no son monótonas y las diferencias pequeñas son especialmente inciertas.

## Cierre de la primera parte

La primera parte queda cerrada como estudio exploratorio del conjunto original de ocho imágenes: se entrenó la base, se redujeron canales hasta la primera predicción vacía, se evaluaron las 16 combinaciones *skip* y se comparó una combinación de ambas simplificaciones. No se extraen conclusiones generales por el tamaño del conjunto y por haberse entrenado cada variante una sola vez. Las cuatro escalas que se entrenaron por error después del primer caso vacío se mantienen documentadas, pero excluidas del análisis.

En la primera parte, la gráfica guardada todavía muestra las cuatro escalas ejecutadas por error después del primer caso vacío; el código corregido ya detiene la reducción. En la memoria esas cuatro escalas se excluyen del análisis. No es necesario volver a entrenar toda la primera parte.

## Inicio de la segunda parte

La segunda parte usa el dataset externo por separado, sin añadirlo a `images/` ni a `test/`. Los datos se guardan en `data/sand_coins_v2/`, carpeta excluida de Git. Se verificaron los MD5 de Zenodo. El usuario seleccionó 56 imágenes visualmente similares; sus nombres quedan en `data/sand_coins_v2_selection.txt`. Se eliminaron del directorio extraído las 123 máscaras sin imagen correspondiente. Los ZIP originales permanecen intactos para poder recuperar el dataset completo.

- Partición determinista 80/20 con semilla 42: 44 imágenes de entrenamiento y 12 de test. Las configuraciones quedan fijadas antes de consultar el test; no se usa el test para parar entrenamiento ni elegir hiperparámetros.
- Las imágenes y máscaras se redimensionan a 256 × 256 para mantener manejable el tiempo de ejecución. Todas las variantes de la segunda parte usan la misma resolución. Las máscaras JPEG se umbralizan a 128 para recuperar las etiquetas binarias.
- Se mantienen MSE, Adam, tamaño de lote 2 y 100 épocas para cada configuración. No se añade aumento de datos para que la comparación siga siendo sencilla.
- Se comparan siete variantes: base; canales al 12,5 %; canales al 3,125 % (límite fallido observado en la primera parte); mejor y peor configuración *skip* observadas; configuración *skip* usada en la combinación seleccionada; y esa combinación de canales y *skip*.
- La segunda parte se ejecuta en `segunda_parte-dataset_ampliado.ipynb`; las salidas se guardan al terminar cada celda. Si los resultados siguen siendo ambiguos, se considerará ampliar el barrido o repetir semillas.

### Ejecución

Se ejecutaron las 19 celdas del cuaderno nuevo; las siete configuraciones completaron 100 épocas y no hubo errores. El gráfico y tres comparaciones visuales de los mismos ejemplos de test quedaron guardados en el cuaderno.

### Resultados de la segunda parte

La ejecución completa terminó las siete configuraciones a 100 épocas; todas las celdas guardaron salida y no hubo errores. El test fijo tiene 12 imágenes.

| Variante | Canales | *Skip* (`d1`–`d4`) | Parámetros | Pérdida train final | Dice test | IoU test |
|---|---|---|---:|---:|---:|---:|
| Base | 64-128-256-512-1024 | `(1, 1, 1, 1)` | 31.043.521 | 0,005483 | 0,8833 | 0,7909 |
| Canales 12,5 % | 8-16-32-64-128 | `(1, 1, 1, 1)` | 487.289 | 0,010139 | 0,6267 | 0,4564 |
| Canales 3,125 % | 2-4-8-16-32 | `(1, 1, 1, 1)` | 30.935 | 0,005716 | 0,6413 | 0,4720 |
| Mejor *skip* de primera parte | 64-128-256-512-1024 | `(0, 1, 0, 1)` | 28.536.769 | 0,005117 | 0,6786 | 0,5136 |
| Peor *skip* de primera parte | 64-128-256-512-1024 | `(0, 0, 1, 1)` | 28.094.401 | 0,004000 | 0,8431 | 0,7288 |
| *Skip* elegido para combinación | 64-128-256-512-1024 | `(0, 1, 0, 0)` | 28.499.905 | 0,002593 | 0,8087 | 0,6788 |
| Canales 12,5 % + *skip* | 8-16-32-64-128 | `(0, 1, 0, 0)` | 447.545 | 0,002316 | **0,8868** | **0,7967** |

La combinación compacta quedó cerca de la base y obtuvo la puntuación más alta de esta tanda, con alrededor del 1,4 % de los parámetros base. Las dos reducciones de canales aisladas rindieron peor; los resultados *skip* mejores y peores de la primera parte no conservaron ese orden. Es una inversión respecto a la primera parte, por lo que las conclusiones siguen siendo exploratorias: son 12 imágenes de test, una ejecución por variante y un subconjunto filtrado por similitud visual por el usuario.
