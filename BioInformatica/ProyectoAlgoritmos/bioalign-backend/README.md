# BioAlign-Sys Backend

Backend del sistema BioAlign-Sys construido con FastAPI.

## Características Implementadas (Sesión 1)

✅ **Algoritmos de Alineamiento:**
- Needleman-Wunsch (alineamiento global)
- Smith-Waterman (alineamiento local)
- Batch pairwise alignment

✅ **Matrices de Sustitución:**
- BLOSUM62 (proteínas, general)
- PAM250 (secuencias distantes)
- IDENTITY (matriz simple)

✅ **Secuencias de Prueba:**
- Hemoglobinas (Human, Chimpanzee)
- Cytochrome C (Human, Horse, Chicken)
- Insulinas (Human, Dog)

## Instalación

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Copiar archivo de configuración
cp .env.example .env
```

## Ejecución

```bash
# Desarrollo
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# O usando Python directamente
python -m app.main
```

## Endpoints

### Base URL: `http://localhost:8000/api/v1`

#### Needleman-Wunsch (Alineamiento Global)
```bash
POST /align/needleman-wunsch
Content-Type: application/json

{
  "sequence_a": "MVHLTPEEKSAVTALWGKVNVDEV",
  "sequence_b": "MVHLTPEEKALVTALWGKVNVDEA",
  "matrix": "BLOSUM62",
  "gap_open": -10,
  "gap_extend": -1
}
```

#### Smith-Waterman (Alineamiento Local)
```bash
POST /align/smith-waterman
Content-Type: application/json

{
  "sequence_a": "XXXABCDEFXXX",
  "sequence_b": "YYYABCDEFYYY",
  "matrix": "IDENTITY",
  "gap_open": -5,
  "gap_extend": -1
}
```

## Tests

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Ejecutar tests específicos
pytest tests/test_alignment_engine.py -v

# Con cobertura
pytest tests/ --cov=app --cov-report=html
```

## Estructura del Proyecto

```
bioalign-backend/
├── app/
│   ├── main.py              # Aplicación FastAPI
│   ├── config.py            # Configuración
│   ├── routers/
│   │   └── alignments.py    # Endpoints de alineamiento
│   ├── schemas/
│   │   ├── alignment.py     # Schemas de alineamiento
│   │   └── common.py        # Schemas comunes
│   ├── services/
│   │   ├── alignment_engine.py   # ⭐ Algoritmos NW y SW
│   │   └── sequence_parser.py    # Parser FASTA
│   └── utils/
│       └── substitution_matrices.py  # ⭐ BLOSUM62, PAM250
├── data/
│   └── test_sequences/      # Secuencias FASTA de prueba
├── tests/
│   └── test_alignment_engine.py
├── requirements.txt
└── README.md
```

## Documentación API

Una vez ejecutando el servidor:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Casos de Uso Demo

### 1. Hemoglobinas (Human vs Chimp)
```python
# Esperado: ~98-99% identidad
curl -X POST http://localhost:8000/api/v1/align/needleman-wunsch \
  -H "Content-Type: application/json" \
  -d @examples/hemoglobin_request.json
```

### 2. Cytochrome C (Human vs Horse)
```python
# Esperado: ~85% identidad
curl -X POST http://localhost:8000/api/v1/align/needleman-wunsch \
  -H "Content-Type: application/json" \
  -d @examples/cytochrome_request.json
```

## Próximas Fases

**Sesión 2:**
- Frontend React con Vite
- Visualización de alineamientos
- Panel de configuración

**Sesión 3:**
- Algoritmos UPGMA y Neighbor-Joining
- Construcción de árboles filogenéticos
- Visualización D3.js

**Fase 4:**
- Base de datos PostgreSQL
- Autenticación JWT
- Integración NCBI

## Tecnologías

- **Framework:** FastAPI 0.110.0
- **Procesamiento:** NumPy 1.26.4
- **Biología:** Biopython 1.83
- **Validación:** Pydantic 2.6.1
- **Testing:** pytest 8.0.0

## Licencia

MIT
