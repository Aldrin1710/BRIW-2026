# Netza-Search

## 1. Resumen de la aplicación

**Netza-Search** es un sistema de búsqueda y recuperación de información en español diseñado para rastrear, indexar y consultar páginas web y documentos locales.

**Stack tecnológico:**
- **Motor de búsqueda:** Apache Solr 9.7 (ejecutado en Docker) sobre Apache Lucene.
- **Backend y crawler:** Python 3, FastAPI, Uvicorn, Requests, BeautifulSoup4, `pypdf` y `python-docx`.
- **Interfaz web:** HTML5, CSS3 y JavaScript (sin frameworks externos).

---

## 2. Integrantes

**Asignatura:** Búsqueda y Recuperación de Información en la Web  
**Profesor:** Dr. Víctor Hugo Menéndez Domínguez

| Integrante (por apellido) | GitHub |
| :--- | :--- |
| Chan Torres, Giuseph Alexis | [@Giuseph-CT](https://github.com/Giuseph-CT) |
| Matos Uc, Eduardo José | [@EduardoMatos05](https://github.com/EduardoMatos05) |
| Novelo Góngora, Aldrin Enrique | [@Aldrin1710](https://github.com/Aldrin1710) |
| Vega Nolasco, Erick Ricardo | [@printerick3](https://github.com/printerick3) |

---

## 3. Funcionalidades

- **Rastreo web (Crawling HTML):** recolección automática de páginas en español desde una URL semilla con control de profundidad, limpieza de etiquetas HTML y extracción dinámica de categorías y año de publicación.
- **Preprocesamiento en español:** tokenización, conversión a minúsculas, normalización de acentos (`ASCIIFoldingFilter`), eliminación de *stopwords* y *stemming* (`SpanishLightStemFilter`).
- **Expansión por sinonimia:** diccionario de sinónimos en español integrado mediante `SynonymGraphFilter`.
- **Búsqueda booleana y por frases:** soporte para operadores `AND`, `OR`, `NOT`, agrupación con paréntesis y frases exactas con `eDisMax`.
- **Relevancia ponderada y ordenamiento:** ajuste dinámico de pesos por campo (`titulo`, `resumen`, `contenido`) mediante `qf`, operador `^` por término y ordenamiento por relevancia o año de publicación (*Más recientes* / *Más antiguos*).
- **Autocompletado:** sugerencias en tiempo real con `SuggestComponent` y prefijos del índice, navegables con teclado.
- **Corrección ortográfica:** sugerencias de consulta (*"¿Quizás quisiste decir...?"*) con `SpellCheckComponent`.
- **Búsqueda facetada y filtro por año:** filtrado interactivo por categoría, formato, fuente y año de publicación (por año exacto o rango validado `Desde`–`Hasta`).
- **Snippets resaltados:** fragmentos relevantes con términos coincidentes destacados mediante *Unified Highlighter*.
- **Importación de documentos:** carga, extracción de texto, indexación y descarga de archivos `.pdf` y `.docx`.
- **Inspector de análisis de texto:** visualización del flujo de filtros aplicados por Solr sobre una consulta.

---

## 4. Comandos para correr

1. **Levantar Apache Solr (requiere Docker Desktop activo):**
   ```bash
   cd entrega-final
   docker compose up -d
   ```

2. **Instalar dependencias de Python:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Iniciar la aplicación web:**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

4. **Accesos locales:**
   - Buscador web: `http://localhost:8000`
   - Panel de administración de Solr: `http://localhost:8983/solr/#/briw`

5. **Rastrear e indexar páginas:**
   - Desde la interfaz web, abre **Herramientas → Rastreo web (HTML)**, ingresa la URL semilla, el máximo de páginas y la profundidad, y haz clic en **Rastrear**.
   - *(Opcional por consola)*: `python crawler/crawler.py --seed "https://es.wikipedia.org/wiki/Inteligencia_artificial" --max-pages 35 --max-depth 2`

---

## 5. Evidencias

- [Crawling e indexación](#evidencia-crawling-e-indexación)
- [Preprocesamiento y sinonimia en español](#evidencia-preprocesamiento-y-sinonimia-en-español)
- [Búsqueda booleana](#evidencia-búsqueda-booleana)
- [Relevancia ponderada](#evidencia-relevancia-ponderada)
- [Corrección ortográfica](#evidencia-corrección-ortográfica)
- [Búsqueda facetada y snippets](#evidencia-búsqueda-facetada-y-snippets)
- [Importación de documentos PDF y DOCX](#evidencia-importación-de-documentos-pdf-y-docx)

---

### Evidencia: Crawling e indexación
![Crawling HTML e indexación en Solr](./data/evidence_images/crawling.png)

### Evidencia: Preprocesamiento y sinonimia en español
Búsqueda de `algoritmo` mostrando coincidencias por normalización y expansión de sinónimos (`algoritmo`, `método`, `procedimientos`):

![Preprocesamiento y sinonimia en español](./data/evidence_images/normal.png)

### Evidencia: Búsqueda booleana
![Búsqueda booleana 1](./data/evidence_images/boolean1.png)

![Búsqueda booleana 2](./data/evidence_images/boolean2.png)

### Evidencia: Relevancia ponderada
Ajuste de pesos por campo (`qf`):

![Control de pesos de relevancia](./data/evidence_images/pesos.png)

Prioridad en título (`Título: 10.0`, `Resumen: 1.0`, `Contenido: 0.5`):

![Relevancia ponderada con prioridad en título](./data/evidence_images/ponderada.png)

Prioridad en contenido (`Título: 0.5`, `Resumen: 1.0`, `Contenido: 10.0`):

![Relevancia ponderada con prioridad en contenido](./data/evidence_images/ponderada2.png)

Ponderación por término en la consulta (`algoritmo^1 robot^5`):

![Relevancia ponderada por término](./data/evidence_images/pesos2.png)

### Evidencia: Corrección ortográfica
![Sugerencias de corrección ortográfica](./data/evidence_images/quisiste-decir.png)

### Evidencia: Búsqueda facetada y snippets
![Búsqueda facetada por categorías](./data/evidence_images/categorias.png)

![Resultados con snippets resaltados](./data/evidence_images/snippets.png)

### Evidencia: Importación de documentos PDF y DOCX
![Importación de documentos PDF y DOCX](./data/evidence_images/importar-docs.png)
