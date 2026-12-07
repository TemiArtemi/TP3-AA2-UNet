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

Ejecuta `python run_notebook.py` para ejecutar `practica3_unet.ipynb` en orden y guardar el cuaderno después de cada celda de código. La segunda parte se ejecuta con `python run_notebook.py practica3_unet_sand_coins.ipynb`. La memoria breve está en `memoria_practica3.tex`. El enunciado y el cuaderno `nb-09-U-net.ipynb` del profesor se conservan como referencia.

## Dataset externo

La segunda parte usa [Labeled Images of Sand and Coins v2](https://doi.org/10.5281/zenodo.6232246), con licencia CC BY 4.0. El dataset no se versiona. Descarga `images.zip` y `masks.zip` desde Zenodo y extráelos en `data/sand_coins_v2/images/` y `data/sand_coins_v2/masks/`. El cuaderno toma de esas carpetas solo los nombres de `data/sand_coins_v2_selection.txt`, usa una partición fija 80/20 y evalúa siete variantes seleccionadas en la primera parte a 256 × 256.

El punto 2 reduce los canales hasta la primera configuración con Dice global cero. La gráfica muestra el porcentaje entero de canales conservados respecto a la U-Net base. El punto 3 evalúa las 16 combinaciones de `d1`, `d2`, `d3` y `d4`; `(1, 1, 1, 1)` corresponde a la base, y el gráfico compara Dice e IoU con barras. El punto 4 combina la mayor reducción y la ablación de conexiones que mantienen ambas métricas a menos de 0,02 de la base, y las compara por separado y juntas. Las visualizaciones adicionales usan `money_008` para mostrar el mismo caso difícil en los modelos destacados.

El cuaderno evalúa las cuatro imágenes de test, incluida `money_008.png`, cuya máscara ya se ha corregido.
