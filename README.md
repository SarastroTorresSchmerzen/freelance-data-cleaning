
# Freelance Data Cleaning

**A data cleaning and quality assessment project using Python and Pandas.**

**Un proyecto de limpieza y evaluación de calidad de datos utilizando Python y Pandas.**

---

## 1. Project Overview | Descripción del proyecto

This project demonstrates a practical data cleaning workflow applied to a simulated sales transactions dataset.

El proyecto demuestra un flujo de trabajo práctico de limpieza de datos aplicado a un conjunto de datos simulado de transacciones comerciales.

**Main objectives | Objetivos principales:**
- Inspect and understand raw datasets. | Revisar y comprender los conjuntos de datos sin procesar.
- Identify missing, invalid and inconsistent values. | Identificar valores faltantes, inválidos e inconsistentes.
- Standardize text, numerical and date formats. | Estandarizar los formatos de texto, numéricos y de fecha.
- Detect potential duplicate records. | Detectar posibles registros duplicados.
- Generate quality flags for manual review. | Generar marcas de calidad para su revisión manual.
- Export cleaned datasets and a quality report. | Exportar los conjuntos de datos depurados y un informe de calidad.

## 2. Tools & Technologies | Herramientas y tecnologías

**Core technologies used | Tecnologías principales utilizadas**
- Python 3
- Pandas
- Jupyter Notebook
- Pytest

**Development tools | Herramientas de desarrollo**
- Visual Studio Code
- Git and GitHub
- Python virtual environment (`.venv`)

## 3. Project Structure | Estructura del proyecto

```text
freelance-data-cleaning/
│
├── data/
│   ├── raw/
│   │   └── sales_raw.csv
│   └── processed/
│       ├── sales_cleaned.csv
│       └── sales_quality_review.csv
│
├── notebooks/
│   └── 01_inspection.ipynb
│
├── reports/
│   └── cleaning_report.md
│
├── src/
│   ├── cleaning.py
│   ├── quality_checks.py
│   ├── pipeline.py
│   └── export.py
│
├── tests/
│   └── test_cleaning.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

### Directory overview | Descripción de directorios

- **`data/raw/`**: original, unmodified input data. | datos de entrada originales, sin modificar.
- **`data/processed/`**: cleaned dataset and data quality review file. | conjunto de datos depurado y archivo de revisión de la calidad de los datos.
- **`notebooks/`**: data inspection and exploratory work. | inspección de datos y trabajo exploratorio.
- **`reports/`**: documentation of cleaning operations and results. | documentación de las operaciones de limpieza y sus resultados.
- **`src/`**: reusable Python modules for cleaning, quality checks, pipeline execution and exports. | módulos reutilizables de Python para la limpieza de datos, los controles de calidad, la ejecución de flujos de trabajo y las exportaciones.
- **`tests/`**: automated tests using Pytest. | pruebas automatizadas con Pytest.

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

- Standardized text capitalization and whitespace. | Se estandarizó el uso de mayúsculas y los espacios en blanco en el texto.
- Converted prices to numeric values. | Se convirtieron los precios a valores numéricos.
- Parsed dates using explicit formats. | Se analizaron las fechas utilizando formatos explícitos.
- Identified missing and invalid values. | Se identificaron los valores faltantes e inválidos.
- Created quality flags for manual review. | Se crearon indicadores de calidad para su revisión manual.
- Preserved all original records. | Se conservaron todos los registros originales.

## 6. Deliverables | Entregables

| File | Description |
|---|---|
| `sales_raw.csv` | Original dataset |
| `sales_quality_review.csv` | Dataset with quality flags |
| `sales_cleaned.csv` | Processed dataset |
| `cleaning_report.md` | Data cleaning report |

## 7. How to Run | Cómo ejecutar

### 1. Clone the repository | Clonar el repositorio

```bash
git clone https://github.com/SarastroTorresSchmerzen/freelance-data-cleaning.git
cd freelance-data-cleaning
```

### 2. Create a virtual environment | Crear un entorno virtual

**Windows (CMD):**

```bash
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies | Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the notebook | Ejecutar el notebook

```bash
jupyter notebook
```

Open `notebooks/01_inspection.ipynb` and run the cells sequentially.

Abre `notebooks/01_inspection.ipynb` y ejecuta las celdas en orden.

### 5. Run automated tests | Ejecutar las pruebas automatizadas

```bash
python -m pytest
```

The project includes seven automated tests covering cleaning operations, data quality checks, pipeline execution and CSV exports.

El proyecto incluye siete pruebas automatizadas que verifican las operaciones de limpieza, los controles de calidad, la ejecución del pipeline y la exportación de archivos CSV.

### Automated Testing

- Text normalization.
- Numeric conversion.
- Date parsing.
- Data quality flag generation.
- Identification of records requiring review.
- Complete cleaning pipeline execution.
- CSV export validation.

All 7 tests pass successfully.

### Pruebas automatizadas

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
