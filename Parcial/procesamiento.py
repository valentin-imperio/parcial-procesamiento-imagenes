
from pipeline import Editor


def procesar_imagen(args):
    """
    Aplica un pipeline de transformaciones sobre una imagen según parámetros CLI.

    Esta función actúa como capa de orquestación del sistema de procesamiento,
    creando un Editor y aplicando transformaciones como brillo, contraste,
    conversión a escala de grises y rotación según los argumentos recibidos.

   
    Returns:
        Editor: Instancia del editor con todas las transformaciones aplicadas.
            Contiene la imagen procesada lista para guardarse o seguir encadenando operaciones.

    Raises:
        FileNotFoundError: Si la ruta de la imagen de entrada no existe.
        OSError: Si el archivo no es una imagen válida o está corrupto.
    """

    img = Editor(args.input)


    if args.brillo != 1.0:
        img = img.brillo(args.brillo)

    if args.contraste != 1.0:
        img = img.contraste(args.contraste)

    if args.rotar != 0:
        img = img.rotar(args.rotar)

    if args.blur:
        img = img.blur()
    
    if args.canny:
        img = img.canny()

    return img