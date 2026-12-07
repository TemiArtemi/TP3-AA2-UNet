from pathlib import Path

import nbformat
from nbclient import NotebookClient


notebook_path = Path(__file__).with_name("practica3_unet.ipynb")
notebook = nbformat.read(notebook_path, as_version=4)


class SavingNotebookClient(NotebookClient):
    async def async_execute_cell(self, cell, cell_index, execution_count=None, store_history=True):
        print(f"Ejecutando celda {cell_index + 1}/{len(self.nb.cells)}", flush=True)
        try:
            return await super().async_execute_cell(cell, cell_index, execution_count, store_history)
        finally:
            nbformat.write(self.nb, notebook_path)


client = SavingNotebookClient(
    notebook,
    timeout=None,
    kernel_name="tp3-unet",
    resources={"metadata": {"path": str(notebook_path.parent)}},
)
client.execute()
