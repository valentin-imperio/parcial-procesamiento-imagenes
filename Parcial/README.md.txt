# Editor de Imágenes con Pillow y OpenCV

## Integrantes del equipo

* Valentín Imperio

---

# Cómo ejecutar el proyecto

El programa se ejecuta desde la terminal utilizando `main.py`.

Antes de ejecutar el proyecto, instalar las dependencias necesarias:

```bash
pip install pillow opencv-python numpy
```

---

# Ejecución básica

```bash
python main.py imagen.jpg
```

Esto genera una imagen procesada llamada:

```bash
resultado.jpg
```

---

# Ejecución con parámetros opcionales

## Ajuste de brillo

```bash
python main.py imagen.jpg --brillo 1.5
```

---

## Ajuste de contraste

```bash
python main.py imagen.jpg --contraste 2
```

---

## Desenfoque (Blur)

```bash
python main.py imagen.jpg --blur
```

---

## Rotación

```bash
python main.py imagen.jpg --rotar 90
```

---

## Detección de bordes con OpenCV

```bash
python main.py imagen.jpg --canny
```

---

## Combinación de efectos

```bash
python main.py imagen.jpg --brillo 1.5 --contraste 2 --blur --canny
```

---

# Parámetros disponibles

* `input` (obligatorio): ruta de la imagen de entrada.
* `--brillo` (`float`): ajusta la intensidad de brillo de la imagen.
  Valor por defecto: `1.0`.
* `--contraste` (`float`): modifica el contraste de la imagen.
  Valor por defecto: `1.0`.
* `--blur`: aplica un filtro de desenfoque simple.
* `--rotar` (`int`): rota la imagen en grados.
  Valor por defecto: `0`.
* `--canny`: aplica detección de bordes utilizando OpenCV.

---

# Técnicas aplicadas y su efecto

## Brillo

Modifica la luminosidad general de la imagen.

* Valores mayores a `1` aumentan el brillo.
* Valores menores a `1` oscurecen la imagen.

---

## Contraste

Ajusta la diferencia entre zonas claras y oscuras.

* Valores altos generan una imagen más definida.
* Valores bajos producen una imagen más uniforme.

---

## Blur (Desenfoque)

Aplica un filtro de desenfoque simple sobre la imagen.

* Reduce detalles y suaviza la imagen.
* Puede utilizarse para disminuir ruido visual.

---

## Rotación

Rota la imagen según el ángulo especificado.

* Permite modificar la orientación de la imagen.

---

## Detección de bordes (Canny)

Detecta contornos y cambios bruscos de intensidad utilizando el algoritmo de Canny de OpenCV.

* Resalta bordes y formas presentes en la imagen.
* Es útil para análisis y procesamiento avanzado de imágenes.

---

# Decisiones técnicas tomadas

## Arquitectura modular

El proyecto se dividió en módulos separados según responsabilidad:

* `main.py`: punto de entrada del programa y manejo de argumentos CLI.
* `procesamiento.py`: orquesta el pipeline de transformaciones.
* `pipeline.py`: contiene las clases y métodos de procesamiento de imágenes.

Esto permite mantener una estructura clara, modular y extensible.

---

## Pipeline de procesamiento

Se implementó un sistema de procesamiento encadenable mediante clases y herencia.

Ejemplo conceptual:

```python
img.brillo(1.5).contraste(2).blur().rotar(90)
```

Esto facilita combinar múltiples transformaciones sobre una misma imagen.

---

## Uso de Pillow

La librería Pillow se utilizó para:

* manipulación básica de imágenes;
* ajustes de brillo y contraste;
* aplicación de filtros de desenfoque;
* transformaciones geométricas;
* guardado de resultados.

---

## Uso de OpenCV

OpenCV se utilizó para implementar detección de bordes mediante el algoritmo de Canny.

Esto permitió incorporar técnicas más avanzadas de análisis de imágenes.

---

## Uso de NumPy

NumPy se utilizó como intermediario entre Pillow y OpenCV.

Las imágenes de Pillow fueron convertidas a arrays NumPy para poder ser procesadas por OpenCV.

---

# Resultados generados

Las imágenes procesadas se guardan automáticamente con nombres descriptivos según las transformaciones aplicadas.

Ejemplos:

* `resultado_brillo.jpg`
* `resultado_contraste.jpg`
* `resultado_blur.jpg`
* `resultado_rotada.jpg`
* `resultado_canny.jpg`

---

# Conclusión

El proyecto implementa un editor de imágenes modular basado en pipeline, utilizando Pillow y OpenCV para aplicar transformaciones, filtros y detección de bordes desde línea de comandos de forma flexible y extensible.
