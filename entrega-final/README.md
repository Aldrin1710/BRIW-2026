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

- **Rastreo web (Crawling HTML):** recolección automática de páginas en español desde una URL semilla con control de profundidad, limpieza de etiquetas HTML y extracción dinámica de categorías.
- **Preprocesamiento en español:** tokenización, conversión a minúsculas, normalización de acentos (`ASCIIFoldingFilter`), eliminación de *stopwords* y *stemming* (`SpanishLightStemFilter`).
- **Expansión por sinonimia:** diccionario de sinónimos en español integrado mediante `SynonymGraphFilter`.
- **Búsqueda booleana y por frases:** soporte para operadores `AND`, `OR`, `NOT`, agrupación con paréntesis y frases exactas con `eDisMax`.
- **Relevancia ponderada:** ajuste dinámico de pesos por campo (`titulo`, `resumen`, `contenido`) mediante el parámetro `qf`.
- **Autocompletado:** sugerencias en tiempo real con `SuggestComponent` y prefijos del índice, navegables con teclado.
- **Corrección ortográfica:** sugerencias de consulta (*"¿Quizás quisiste decir...?"*) con `SpellCheckComponent`.
- **Búsqueda facetada:** filtrado interactivo por categoría, formato y fuente con conteo de documentos.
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

3. **Ejecutar el crawler e indexar páginas (opcional si ya existen documentos indexados):**
   ```bash
   python crawler/crawler.py --seed "https://es.wikipedia.org/wiki/Inteligencia_artificial" --max-pages 35 --max-depth 2
   ```

4. **Iniciar la aplicación web:**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

5. **Accesos locales:**
   - Buscador web: `http://localhost:8000`
   - Panel de administración de Solr: `http://localhost:8983/solr/#/briw`

---

## 5. Evidencias

- [Crawling e indexación](#evidencia-crawling)
- [Preprocesamiento y sinonimia en español](#evidencia-preprocesamiento)
- [Búsqueda booleana y relevancia ponderada](#evidencia-busqueda)
- [Autocompletado y corrección ortográfica](#evidencia-sugerencias)
- [Búsqueda facetada y snippets](#evidencia-facetas)
- [Importación de documentos PDF y DOCX](#evidencia-documentos)

---

### Evidencia: Crawling e indexación {#evidencia-crawling}
<!-- Agregar capturas aquí -->

### Evidencia: Preprocesamiento y sinonimia en español {#evidencia-preprocesamiento}
<!-- Agregar capturas aquí -->

### Evidencia: Búsqueda booleana y relevancia ponderada {#evidencia-busqueda}
<!-- Agregar capturas aquí -->

### Evidencia: Autocompletado y corrección ortográfica {#evidencia-sugerencias}
<!-- Agregar capturas aquí -->

### Evidencia: Búsqueda facetada y snippets {#evidencia-facetas}
<!-- Agregar capturas aquí -->

### Evidencia: Importación de documentos PDF y DOCX {#evidencia-documentos}
<!-- Agregar capturas aquí -->
