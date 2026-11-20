
# Freelance Data Cleaning

**A data cleaning and quality assessment project using Python and Pandas.**

**Un proyecto de limpieza y evaluación de calidad de datos utilizando Python y Pandas.**

---

## 1. Project Overview | Descripción del proyecto

This project demonstrates a practical data cleaning workflow applied to a simulated sales transactions dataset.

El proyecto demuestra un flujo de trabajo práctico de limpieza de datos aplicado a un conjunto de datos simulado de transacciones comerciales.

**Main objectives | Objetivos principales:**
- Inspect and understand raw datasets. | - Revisar y comprender los conjuntos de datos sin procesar.
- Identify missing, invalid and inconsistent values. | - Identificar valores faltantes, inválidos e inconsistentes.
- Standardize text, numerical and date formats. | - Estandarizar los formatos de texto, numéricos y de fecha.
- Detect potential duplicate records. | - Detectar posibles registros duplicados.
- Generate quality flags for manual review. | - Generar marcas de calidad para su revisión manual.
- Export cleaned datasets and a quality report. | - Exportar los conjuntos de datos depurados y un informe de calidad.

## 2. Tools & Technologies | Herramientas

- Python
- Pandas
- Jupyter Notebook
- Matplotlib
- Pytest

## 3. Project Structure | Estructura

```text
freelance-data-cleaning/
├── data/
│   ├── raw/
│   │   └── sales_raw.csv
│   └── processed/
│       ├── sales_cleaned.csv
│       └── sales_quality_review.csv
├── notebooks/
│   └── 01_inspection.ipynb
├── reports/
│   └── cleaning_report.md
├── src/
├── README.md
├── requirements.txt
└── .gitignore
```

## 4. Data Quality Findings | Hallazgos

The original dataset contains 12 records and 7 columns.

El conjunto de datos original contiene 12 registros y 7 columnas.

| Data quality issue | Records affected |
|---|---:|
| Missing customers | 1 |
| Missing products | 1 |
| Missing prices | 1 |
| Invalid quantities | 1 |
| Potential duplicate records | 4 |
| Records requiring review | 8 |

Potential duplicates were identified but not automatically removed.

Los posibles duplicados fueron identificados, pero no eliminados automáticamente.

## 5. Cleaning Operations | Operaciones realizadas

- Standardized text capitalization and whitespace. | - Se estandarizó el uso de mayúsculas y los espacios en blanco en el texto.
- Converted prices to numeric values. | - Se convirtieron los precios a valores numéricos. 
- Parsed dates using explicit formats. | - Se analizaron las fechas utilizando formatos explícitos. 
- Identified missing and invalid values. | - Se identificaron los valores faltantes e inválidos. 
- Created quality flags for manual review. | - Se crearon indicadores de calidad para su revisión manual. 
- Preserved all original records. | - Se conservaron todos los registros originales. 

## 6. Deliverables | Entregables

| File | Description |
|---|---|
| `sales_raw.csv` | Original dataset |
| `sales_quality_review.csv` | Dataset with quality flags |
| `sales_cleaned.csv` | Processed dataset |
| `cleaning_report.md` | Data cleaning report |

## 7. How to Run | Cómo ejecutar

Clone the repository and install the dependencies:
Clona el repositorio e instala las dependencias:

```bash
pip install -r requirements.txt
```

Open the notebook:
Abre el notebook:

```text
notebooks/01_inspection.ipynb
```

Run the notebook cells sequentially to reproduce the inspection and cleaning workflow.
Ejecuta las celdas del notebook de forma secuencial para reproducir el flujo de trabajo de inspección y limpieza.

### Automated Testing

This project includes automated tests using **pytest** to validate the data cleaning, quality assessment, pipeline integration, and CSV export functions.

To run the test suite:

```bash
python -m pytest
```

The test suite currently contains **7 automated tests** covering:

- Text normalization.
- Numeric conversion.
- Date parsing.
- Data quality flag generation.
- Identification of records requiring review.
- Complete cleaning pipeline execution.
- CSV export validation.

All 7 tests pass successfully.

### Pruebas automatizadas

Este proyecto incluye pruebas automatizadas mediante **pytest** para verificar las funciones de limpieza de datos, evaluación de calidad, integración del pipeline y exportación de archivos CSV.

Para ejecutar las pruebas:

```bash
python -m pytest
```

Actualmente, la suite contiene **7 pruebas automatizadas** que verifican:

- Normalización de texto.
- Conversión de valores numéricos.
- Conversión de fechas.
- Generación de indicadores de calidad.
- Identificación de registros que requieren revisión.
- Ejecución completa del pipeline.
- Validación de la exportación de archivos CSV.

Las 7 pruebas se ejecutan correctamente.

## 8. Data Retention Policy | Política de conservación

No records were automatically deleted.

Missing customer and product values were labeled as `Unknown`. Invalid prices were retained as missing values, and potential duplicates were preserved for manual review.

No se eliminaron registros automáticamente. Los valores faltantes y las anomalías se documentaron para permitir su revisión.

## 9. Project Status | Estado

**Completed:** Initial inspection, data cleaning, quality assessment, CSV exports and documentation. Inspección inicial, limpieza de datos, evaluación de calidad, exportaciones en formato CSV y documentación.

**Pending:** Further validation, automation and additional analytical features. Mayor validación, automatización y funciones analíticas adicionales.

---

*Portfolio project — Data Cleaning & Business Reporting.*
