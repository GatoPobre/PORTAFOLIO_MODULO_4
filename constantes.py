from pathlib import Path

CATALOGO = f"{Path(__file__).parent.absolute()}/catalogo.txt"
BOLETA = f"{Path(__file__).parent.absolute()}/boleta.txt"
BOLETA_TEMP = f"{Path(__file__).parent.absolute()}/boleta_temp.txt" # Archivo temporal para la boleta en proceso si el cliente decide visualiazarla
CORRELATIVOS = f"{Path(__file__).parent.absolute()}/correlativos.txt"