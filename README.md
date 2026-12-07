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

Ejecuta `python run_notebook.py` para ejecutar `primera_parte-dataset_original.ipynb` en orden y guardar el cuaderno después de cada celda de código. La segunda parte se ejecuta con `python run_notebook.py segunda_parte-dataset_ampliado.ipynb`, y el cuaderno breve con `python run_notebook.py evaluacion_modelo_base.ipynb`. `codigo_referencia.ipynb` conserva el cuaderno del profesor. La memoria está en `memoria_practica3.tex` y su PDF en `memoria_practica3.pdf`.

Para regenerar el PDF con Tectonic disponible en `PATH`: `tectonic memoria_practica3.tex`. En este equipo se instaló Tectonic 0.17.0 en `%LOCALAPPDATA%\Programs\Tectonic`; en PowerShell se puede ejecutar con `& "$env:LOCALAPPDATA\Programs\Tectonic\tectonic.exe" memoria_practica3.tex`.

## Dataset externo

La segunda parte usa [Labeled Images of Sand and Coins v2](https://doi.org/10.5281/zenodo.6232246), con licencia CC BY 4.0. El dataset no se versiona. Descarga `images.zip` y `masks.zip` desde Zenodo y extráelos en `data/sand_coins_v2/images/` y `data/sand_coins_v2/masks/`. El cuaderno toma de esas carpetas solo los nombres de `data/sand_coins_v2_selection.txt`, usa una partición fija 80/20 y evalúa siete variantes seleccionadas en la primera parte a 256 × 256.

El cuaderno `primera_parte-dataset_original.ipynb` reduce los canales hasta la primera configuración con Dice global cero y prueba las 16 combinaciones de `d1`, `d2`, `d3` y `d4`; el punto 4 compara una reducción, una ablación *skip* y su combinación. El cuaderno `segunda_parte-dataset_ampliado.ipynb` evalúa siete variantes en un subconjunto del dataset externo.

La primera parte evalúa las cuatro imágenes de test originales, incluida `money_008.png`, cuya máscara ya se ha corregido.
