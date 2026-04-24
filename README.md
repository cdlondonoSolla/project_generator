# Generador de Proyectos de Data Quality para Pipelines SAP

## Descripción General

Este proyecto implementa un framework de scaffolding que permite la generación automática de proyectos de data quality orientados a procesos SAP.

El objetivo principal es eliminar la necesidad de construir pipelines de datos desde cero, proporcionando una herramienta que crea en segundos un proyecto completo, con arquitectura definida, pipeline funcional y buenas prácticas incorporadas.

No se trata únicamente de un conjunto de scripts, sino de una base estandarizada que encapsula diseño de sistemas, modularidad, separación de responsabilidades y reutilización.

---

## Problema que Resuelve

En contextos de data quality, es común encontrar:

- Estructuras de proyectos inconsistentes
- Lógica duplicada entre implementaciones
- Alto acoplamiento y uso de valores hardcodeados
- Baja mantenibilidad y dificultad para escalar

Este framework soluciona estos problemas mediante:

- Estandarización de arquitectura
- Reutilización de pipelines
- Generación automática de proyectos
- Configuración desacoplada de la lógica

---

## Arquitectura del Proyecto

El repositorio está dividido en dos capas principales:

### 1. Generador (Framework)

Encargado de crear nuevos proyectos a partir de plantillas.

Funciones principales:

- Copia de estructura base
- Procesamiento de archivos `.tpl`
- Reemplazo de variables dinámicas
- Validación de consistencia

Estructura:

```bash
generator/
├── create_project.py
├── utils.py
└── __init__.py
```

### 2. Templates (Plantillas)

Definen la estructura y lógica del proyecto generado.

Incluyen:

- Organización de carpetas
- Pipeline de procesamiento de datos
- Configuración base

Estructura:

```bash
generator/
templates/sap_pipeline/
├── data/
├── src/
│   ├── ingestion/
│   ├── standardization/
│   ├── validation/
│   ├── classification/
│   ├── reporting/
│   └── export/
├── config/
├── rules/
├── notebooks/
└── main.py.tpl
```

## Pipeline Generado

Cada proyecto creado incluye un pipeline funcional con las siguientes etapas:

```bash
INGEST -> STANDARDIZE -> VALIDATE -> CLASSIFY -> REPORT -> EXPORT
```

### Descripción de Etapas

- **Ingestión:** Lectura de datos desde archivos CSV utilizando pandas.
- **Estandarización:** Limpieza y normalización de datos (trim, lowercase, eliminación de espacios).
- **Validación:** Aplicación de reglas mediante expresiones regulares y validaciones explícitas.
- **Clasificación:** Asignación de categorías de acción (AUTO_FIX,REVIEW,INVALID)
- **Reporte:** Generación de métricas agregadas (por ejemplo, conteos por categoría).
- **Exportación:** Persistencia de resultados en archivos CSV.

## Instalación

Clonar el repositorio:

```bash
git clone <repository-url>
cd <repository-name>
```

Crear entorno virtual (opcional pero recomendado):

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Uso

### 1. Configurar Ruta Base (Opcional)

Permite definir dónde se crearán los proyectos generados:

```bash
export BASE_PATH=/ruta/a/proyectos   # Linux/Mac
set BASE_PATH=C:\ruta\a\proyectos   # Windows
```

### 2. Crear un Proyecto

```bash
python create_project.py <nombre_proyecto>
```

Ejemplo:

```bash
python create_project.py sap_customer_dq
```

### 3. Resultado

Se genera automáticamente un proyecto con:

- Estructura completa de carpetas
- Pipeline listo para ejecución
- Configuración desacoplada
- Archivos procesados (sin .tpl)

### 4. Ejecutar el Proyecto Generado

```bash
cd <BASE_PATH>/<nombre_proyecto>
python main.py
```

## Sistema de Templates

Los archivos dentro de `templates` utilizan la extensión `.tpl`.

Durante la generación:

- Se elimina la extensión `.tpl`
- Se reemplazan variables como `{{PROJECT_NAME}}`
- Se generan archivos finales listos para ejecución

## Principios de Diseño

**Separación de Responsabilidades**

- El generador está desacoplado de la plantilla
- Cada módulo del pipeline cumple una única función

**Modularidad**

- División clara por etapas del pipeline

**Reutilización**

- Pipeline reutilizable en múltiples proyectos
- Variaciones controladas por configuración

**Desacoplamiento**

- Uso de archivos de configuración
- Eliminación de valores hardcodeados

**Idempotencia**

- Prevención de sobreescritura de proyectos existentes

**Portabilidad**

- Uso de rutas relativas
- Configuración mediante variables de entorno

**Estandarización**

- Convenciones de nombres
- Estructura fija
- Pipeline reproducible

## Extensibilidad

El framework puede evolucionar hacia:

- CLI completa (argumentos y flags)
- Soporte para múltiples plantillas
- Integración con Git (inicialización automática de repositorios)
- Manejo de entornos virtuales
- Integración con orquestadores (Airflow, Prefect)
- Soporte para múltiples fuentes de datos (APIs, bases de datos)

## Casos de Uso

Este framework es útil cuando:

- Se requieren múltiples pipelines de data quality
- Se busca estandarizar procesos de datos
- Se desea escalar soluciones de análisis de datos
- Se quiere reducir el tiempo de setup de nuevos proyectos

## Resumen

Este proyecto establece una base sólida para la construcción de sistemas de data quality, permitiendo pasar de:

- Scripts aislados → Pipelines estructurados
- Configuración manual → Generación automática
- Implementaciones repetitivas → Framework reutilizable

Representa un punto de partida para la construcción de soluciones escalables, mantenibles y estandarizadas en entornos de datos empresariales.

## Autoría

Desarrollado como parte de iniciativas de estandarización de procesos de data dentro del equipo de Datos Maestros.

## Propósito Organizacional

Este proyecto establece una base reutilizable para la construcción de pipelines de calidad de datos, con el objetivo de:

- Estandarizar la estructura de proyectos de data
- Reducir tiempos de implementación
- Asegurar consistencia en procesos y validaciones
- Facilitar la escalabilidad a nivel de equipo y organización
