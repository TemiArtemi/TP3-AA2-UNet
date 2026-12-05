# Práctica 3: U-Net

## Preparar el entorno

El proyecto usa Python 3.11.9 y fija las versiones de las dependencias en `requirements.txt`. En Windows, desde la carpeta del proyecto:

```powershell
uv python install 3.11.9
uv venv --python 3.11.9 .venv
.\.venv\Scripts\Activate.ps1
```

Instala PyTorch 2.15.0 y Torchvision 0.29.2 según el equipo:

```powershell
python -m pip install torch==2.15.0 torchvision==0.29.2 --index-url https://download.pytorch.org/whl/cu132
```

El comando anterior es para equipos con GPU NVIDIA compatible con CUDA. Para equipos sin GPU NVIDIA, utiliza:

```powershell
python -m pip install torch==2.15.0 torchvision==0.29.2 --index-url https://download.pytorch.org/whl/cpu
```

Después, instala las demás dependencias y registra el kernel de Jupyter:

```powershell
python -m pip install -r requirements.txt
python -m ipykernel install --user --name tp3-unet --display-name "TP3 U-Net"
```

Selecciona el kernel `TP3 U-Net`. La primera celda del cuaderno muestra Python, PyTorch y el dispositivo elegido.

## Ejecutar la práctica

Abre `practica3_unet.ipynb` y ejecuta las celdas en orden. La celda de entrenamiento queda para ejecución manual. El enunciado y el cuaderno `nb-09-U-net.ipynb` del profesor se conservan como referencia.

El punto 2 entrena seguidas tres redes con escalas `0.75`, `0.5` y `0.25`, e imprime parámetros, Dice e IoU por muestra y globales. La variable `model` conserva la U-Net base; cada variante se crea en `model_reducido`. El kernel y las semillas no se reinician. Después, para el punto 3, vuelve a usar los canales base y cambia progresivamente `SKIP_CONNECTIONS`, cuyos valores corresponden a `d1`, `d2`, `d3` y `d4`: `(True, True, True, True)`, `(True, True, True, False)`, `(True, True, False, False)`, `(True, False, False, False)` y `(False, False, False, False)`.

El cuaderno evalúa las cuatro imágenes de test, incluida `money_008.png`, cuya máscara ya se ha corregido.
