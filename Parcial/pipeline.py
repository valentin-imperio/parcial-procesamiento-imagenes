from PIL import Image, ImageEnhance, ImageFilter
import cv2
import numpy as np

class Pipeline:
    """
    Clase base unificar la manipulacion de imágenes.

    Atributos:
        _image (PIL.Image.Image): imagen cargada en memoria.
    """

    def __init__(self, url: str):
        """
        Carga una imagen desde disco.

        errores posibles:
            FileNotFoundError: si la imagen no existe.
            OSError: si el archivo no es una imagen válida.
        """
        self._image = Image.open(url)

    def save(self, new_url: str):
        """
        Guarda la imagen actual en disco.

        """
        self._image.save(new_url)
        return self


class Tono(Pipeline):
    """
    Módulo de ajustes de tono de imagen (brillo y contraste).
    """

    def brillo(self, factor: float = 1.0):
        """
        Ajusta el brillo de la imagen.

        Args:
            factor (float): intensidad del brillo (>1 aumenta, <1 reduce).

        Returns:
            imagen con brillo modificado
        """
        self._image = ImageEnhance.Brightness(self._image).enhance(factor)
        return self

    def contraste(self, factor: float = 1.0):
        """
        Ajusta el contraste de la imagen.

        Args:
            factor (float): nivel de contraste.(>1 aumenta, <1 reduce).

        Returns:
            imagen con contraste modificado
        """
        self._image = ImageEnhance.Contrast(self._image).enhance(factor)
        return self


class Filtros(Pipeline):
    """
    Módulo de filtros visuales sobre la imagen.
    """

    def blur(self):
        """
        Aplica filtro de desenfoque (blur).

        Returns:
            Imagen con blur
        """
        self._image = self._image.filter(ImageFilter.BLUR)
        return self


class Deteccion(Pipeline):
    """
    Módulo de detección de bordes usando OpenCV.
    """

    def canny(self, low: int = 100, high: int = 200):
        """
        Aplica detección de bordes con el algoritmo de Canny.

        Args:
            low (int): umbral inferior de histéresis.
            high (int): umbral superior de histéresis.

        Returns:
            Deteccion: instancia actual con bordes detectados.
        """

        # Convierte la imagen a escala de grises
        imagen_gris = self._image.convert("L")

        # Convierte la imagen PIL a un array NumPy
        img = np.array(imagen_gris)

        # Detecta bordes usando OpenCV
        bordes = cv2.Canny(img, low, high)

        # Convierte el resultado nuevamente a imagen PIL
        self._image = Image.fromarray(bordes)

        return self


class Rotacion(Pipeline):
    """
    Módulo de rotación de imágenes.
    """

    def rotar(self, grados: int = 90):
        """
        Rota la imagen.

        Args:
            grados (int): ángulo de rotación en grados.

        Returns:
            Imagen rotada
        """
        self._image = self._image.rotate(grados)
        return self


class Editor(Tono, Filtros, Deteccion, Rotacion):
    """
    Editor principal de imágenes.

    Combina todas las funcionalidades de:
    - ajuste de tono
    - filtros
    - detección de bordes
    - rotación
    """
    pass