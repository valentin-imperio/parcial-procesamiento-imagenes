
import argparse
from procesamiento import procesar_imagen


def parse_args():
    """
    Parsea los argumentos de línea de comandos del programa.

    Esta función define la interfaz CLI del editor de imágenes,
    permitiendo al usuario especificar la imagen de entrada y
    los parámetros de transformación.

    Returns:
        argparse.Namespace: Objeto con los argumentos parseados.
            Contiene:
                - input (str): Ruta de la imagen de entrada.
                - brillo (float): Factor de ajuste de brillo.
                - contraste (float): Factor de ajuste de contraste.
                - grises (bool): Indica si se convierte a escala de grises.
                - rotar (int): Ángulo de rotación en grados.

    Raises:
        SystemExit: Puede lanzarse automáticamente si los argumentos
                   son inválidos o faltan parámetros requeridos.
    """
    parser = argparse.ArgumentParser(description="Editor de imágenes con Pillow")

    parser.add_argument("input", type=str, help="Ruta de la imagen de entrada")

    parser.add_argument("--brillo", type=float, default=1.0)
    parser.add_argument("--contraste", type=float, default=1.0)
    parser.add_argument("--rotar", type=int, default=0)
    parser.add_argument("--canny", action="store_true", help="Aplica detección de bordes con OpenCV")
    parser.add_argument("--blur", action="store_true", help="Aplica desenfoque simple")

    return parser.parse_args()


def main():
    """
    Punto de entrada principal del programa.

    Esta función coordina el flujo general del sistema:
    - Obtiene los argumentos del usuario
    - Ejecuta el pipeline de procesamiento de imagen
    - Guarda el resultado final en disco

    Returns:
        None: No devuelve valor, solo ejecuta el flujo del programa.

    Raises:
        FileNotFoundError: Si la imagen de entrada no existe.
        OSError: Si la imagen no puede abrirse o guardarse.
    """
    args = parse_args()

    img = procesar_imagen(args)

    nombre_salida = "resultado"

    if args.canny:
        nombre_salida += "_canny"

    if args.brillo != 1.0:
        nombre_salida += "_brillo"

    if args.contraste != 1.0:
        nombre_salida += "_contraste"

    if args.blur:
        nombre_salida += "_blur"

    if args.rotar != 0:
        nombre_salida += "_rotada"

    nombre_salida += ".jpg"

    img.save(nombre_salida)

    print(f"Imagen guardada como {nombre_salida}")



if __name__ == "__main__":
    main()