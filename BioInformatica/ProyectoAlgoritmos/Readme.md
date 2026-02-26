# BioAlign-Sys — Sistema Integral de Análisis Evolutivo y Genómica Comparativa

**Versión:** 2.0 (Proyección Bioinformática Avanzada)  
**Fecha:** 26 de Febrero de 2026  
**Fase:** Especificación de Requisitos y Arquitectura Evolutiva  
**Autor:** Edmil — Ingeniería de Sistemas, UNSAAC

---

## 1. Introducción y Descripción del Sistema

BioAlign-Sys es una plataforma bioinformática integral diseñada para automatizar el alineamiento de secuencias biológicas y el análisis filogenético. El sistema interactúa programáticamente con el NCBI para evaluar distancias evolutivas mediante programación dinámica. Su proyección a largo plazo contempla análisis estructural de proteínas en 3D, integración de modelos predictivos de Inteligencia Artificial (AlphaFold), y procesamiento de Big Data genómico orientado a epidemiología y farmacogenómica.

El desarrollo está pensado para ejecutarse con Claude Code, por lo que cada módulo debe estar claramente delimitado entre responsabilidades de Backend y Frontend, facilitando la generación progresiva del código en sprints independientes.

---

## 2. Arquitectura General del Sistema

### 2.1 Diagrama de Capas

La arquitectura se organiza en cuatro capas principales:

- **Capa de Presentación (Frontend):** Interfaz web construida con React.js, encargada de la visualización de datos biológicos, árboles filogenéticos, estructuras 3D y paneles de configuración.
- **Capa de API Gateway (Backend):** Servicio central desarrollado con FastAPI que expone los endpoints REST, gestiona la autenticación y orquesta las peticiones entre el frontend y los servicios internos.
- **Capa de Procesamiento (Backend):** Workers distribuidos mediante Celery y Redis que ejecutan los algoritmos computacionalmente pesados (alineamientos, construcción de árboles, variant calling) de forma asíncrona.
- **Capa de Persistencia (Backend):** PostgreSQL para datos relacionales (usuarios, metadatos de experimentos, resultados) y Redis como caché de secuencias descargadas.

### 2.2 Flujo General de Datos

El usuario sube o selecciona secuencias desde el frontend. La API Gateway valida y sanitiza los inputs, luego encola la tarea de alineamiento en Celery. El worker descarga las secuencias del NCBI (si no están en caché Redis), ejecuta el algoritmo correspondiente, almacena los resultados en PostgreSQL y notifica al frontend vía WebSocket o polling que el resultado está listo para ser renderizado.

---

## 3. Tech Stack Detallado

### 3.1 Backend

| Componente | Tecnología | Propósito |
|---|---|---|
| Framework API | FastAPI (Python 3.11+) | Endpoints REST, validación con Pydantic, documentación automática OpenAPI |
| ORM | SQLAlchemy 2.0 + Alembic | Modelos de datos, migraciones de esquema |
| Base de datos relacional | PostgreSQL 16 | Usuarios, experimentos, resultados de alineamiento, auditoría |
| Caché y broker | Redis 7 | Caché de secuencias, broker de mensajería para Celery |
| Cola de tareas | Celery 5.x | Procesamiento asíncrono de alineamientos y tareas pesadas |
| Parseo biológico | Biopython 1.83+ | Lectura de formatos FASTA, GenBank, EMBL; interacción con NCBI Entrez |
| Cálculo matricial | NumPy | Vectorización de matrices de sustitución y scoring |
| Autenticación | JWT (PyJWT) + bcrypt | Tokens de acceso, hashing de contraseñas |
| Generación de reportes | ReportLab o WeasyPrint | Exportación de resultados a PDF |
| Testing | pytest + httpx (TestClient) | Pruebas unitarias y de integración |

### 3.2 Frontend

| Componente | Tecnología | Propósito |
|---|---|---|
| Framework UI | React.js 18+ (Vite) | SPA, gestión de estado con Zustand o Context API |
| Estilos | Tailwind CSS 3.x | Diseño responsivo y utilitario |
| Árboles filogenéticos | D3.js | Renderizado SVG interactivo de dendrogramas |
| Visualización 3D | Mol* Viewer | Visor WebGL de estructuras proteicas embebido |
| Visualización de secuencias | Componente custom con virtual scroll | Renderizado eficiente de alineamientos largos con colores por conservación |
| Peticiones HTTP | Axios o fetch nativo | Comunicación con la API Gateway |
| Notificaciones en tiempo real | WebSocket (Socket.IO client) | Notificación cuando las tareas asíncronas finalizan |
| Exportación | FileSaver.js | Descarga de archivos de alineamiento y CSV desde el navegador |

### 3.3 Infraestructura y DevOps

| Componente | Tecnología | Propósito |
|---|---|---|
| Contenedores | Docker + Docker Compose | Empaquetado de cada microservicio |
| Orquestación (proyección) | Kubernetes | Escalamiento horizontal para cargas pesadas |
| CI/CD | GitHub Actions | Tests automatizados, build y deploy en cada push |
| Nube | AWS EC2 / Google Cloud Run | Hosting de producción |
| Monitoreo (proyección) | Prometheus + Grafana | Métricas de rendimiento y alertas |

---

## 4. Modelo de Datos (Esquema de Base de Datos)

Este apartado es fundamental para que Claude Code pueda generar las migraciones y modelos del ORM correctamente.

### 4.1 Tablas Principales

**users**
- id (UUID, PK)
- email (VARCHAR, UNIQUE, NOT NULL)
- hashed_password (VARCHAR, NOT NULL)
- full_name (VARCHAR)
- role (ENUM: 'researcher', 'admin')
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

**study_groups**
- id (UUID, PK)
- name (VARCHAR, NOT NULL)
- description (TEXT)
- taxonomy_hint (VARCHAR) — referencia taxonómica para autocompletado
- owner_id (UUID, FK → users.id)
- created_at (TIMESTAMP)

**sequences**
- id (UUID, PK)
- accession_number (VARCHAR, UNIQUE) — identificador NCBI
- organism (VARCHAR)
- description (TEXT)
- sequence_type (ENUM: 'nucleotide', 'protein')
- raw_sequence (TEXT, NOT NULL)
- length (INTEGER)
- source_db (ENUM: 'ncbi', 'uniprot', 'manual')
- study_group_id (UUID, FK → study_groups.id)
- fetched_at (TIMESTAMP)

**alignments**
- id (UUID, PK)
- sequence_a_id (UUID, FK → sequences.id)
- sequence_b_id (UUID, FK → sequences.id)
- algorithm (ENUM: 'needleman_wunsch', 'smith_waterman')
- substitution_matrix (VARCHAR) — ej. BLOSUM62, PAM250
- gap_open_penalty (FLOAT)
- gap_extend_penalty (FLOAT)
- score (FLOAT)
- identity_percentage (FLOAT)
- aligned_sequence_a (TEXT)
- aligned_sequence_b (TEXT)
- study_group_id (UUID, FK → study_groups.id)
- executed_by (UUID, FK → users.id)
- created_at (TIMESTAMP)

**distance_matrices**
- id (UUID, PK)
- study_group_id (UUID, FK → study_groups.id)
- matrix_data (JSONB) — matriz serializada
- method (VARCHAR) — ej. 'identity', 'jukes_cantor'
- created_at (TIMESTAMP)

**phylogenetic_trees**
- id (UUID, PK)
- distance_matrix_id (UUID, FK → distance_matrices.id)
- algorithm (ENUM: 'upgma', 'neighbor_joining')
- newick_string (TEXT) — representación estándar del árbol
- study_group_id (UUID, FK → study_groups.id)
- created_at (TIMESTAMP)

**audit_logs**
- id (UUID, PK)
- user_id (UUID, FK → users.id)
- action (VARCHAR) — ej. 'alignment_executed', 'tree_generated'
- details (JSONB)
- ip_address (VARCHAR)
- created_at (TIMESTAMP)

### 4.2 Relaciones Clave

- Un usuario puede tener muchos grupos de estudio (1:N).
- Un grupo de estudio contiene muchas secuencias (1:N).
- Un alineamiento referencia exactamente dos secuencias y pertenece a un grupo de estudio.
- Una matriz de distancia se genera a partir de todos los alineamientos de un grupo de estudio.
- Un árbol filogenético se genera a partir de una matriz de distancia.

---

## 5. Especificación de Endpoints de la API (Backend)

### 5.1 Autenticación

| Método | Ruta | Descripción |
|---|---|---|
| POST | /api/v1/auth/register | Registro de nuevo usuario |
| POST | /api/v1/auth/login | Login, retorna access_token y refresh_token |
| POST | /api/v1/auth/refresh | Renovación del token de acceso |
| GET | /api/v1/auth/me | Datos del usuario autenticado |

### 5.2 Grupos de Estudio

| Método | Ruta | Descripción |
|---|---|---|
| GET | /api/v1/groups | Listar grupos del usuario autenticado |
| POST | /api/v1/groups | Crear nuevo grupo de estudio |
| GET | /api/v1/groups/{id} | Detalle de un grupo con sus secuencias |
| PUT | /api/v1/groups/{id} | Actualizar nombre o descripción |
| DELETE | /api/v1/groups/{id} | Eliminar grupo y sus datos asociados |

### 5.3 Secuencias

| Método | Ruta | Descripción |
|---|---|---|
| POST | /api/v1/groups/{id}/sequences/fetch | Descargar secuencia desde NCBI por accession number |
| POST | /api/v1/groups/{id}/sequences/upload | Subida manual de archivo FASTA/GenBank |
| GET | /api/v1/groups/{id}/sequences | Listar secuencias del grupo |
| GET | /api/v1/sequences/{id} | Detalle completo de una secuencia |
| DELETE | /api/v1/sequences/{id} | Eliminar secuencia del grupo |

### 5.4 Alineamientos

| Método | Ruta | Descripción |
|---|---|---|
| POST | /api/v1/alignments | Ejecutar alineamiento entre dos secuencias (retorna task_id) |
| POST | /api/v1/alignments/batch | Ejecutar alineamiento en lote para todas las combinaciones de un grupo |
| GET | /api/v1/alignments/{task_id}/status | Consultar estado de la tarea asíncrona |
| GET | /api/v1/alignments/{id} | Obtener resultado del alineamiento |
| GET | /api/v1/groups/{id}/alignments | Listar todos los alineamientos de un grupo |

### 5.5 Matrices de Distancia y Árboles Filogenéticos

| Método | Ruta | Descripción |
|---|---|---|
| POST | /api/v1/groups/{id}/distance-matrix | Generar matriz de distancia a partir de alineamientos del grupo |
| GET | /api/v1/distance-matrices/{id} | Obtener matriz calculada |
| POST | /api/v1/groups/{id}/phylogenetic-tree | Generar árbol filogenético a partir de la matriz de distancia |
| GET | /api/v1/phylogenetic-trees/{id} | Obtener árbol en formato Newick y metadatos |

### 5.6 Reportes y Exportación

| Método | Ruta | Descripción |
|---|---|---|
| GET | /api/v1/groups/{id}/export/pdf | Generar y descargar reporte PDF del grupo |
| GET | /api/v1/groups/{id}/export/csv | Exportar resultados de alineamiento en CSV |
| GET | /api/v1/groups/{id}/export/alignment | Exportar archivo de alineamiento múltiple (formato Clustal o FASTA alineado) |

### 5.7 Auditoría (Solo Admin)

| Método | Ruta | Descripción |
|---|---|---|
| GET | /api/v1/admin/audit-logs | Listar logs de auditoría con filtros por usuario y fecha |

---

## 6. Estructura de Directorios del Proyecto

### 6.1 Backend

```
bioalign-backend/
├── app/
│   ├── main.py                    # Punto de entrada FastAPI
│   ├── config.py                  # Variables de entorno y configuración
│   ├── database.py                # Conexión a PostgreSQL y sesión SQLAlchemy
│   ├── models/                    # Modelos ORM
│   │   ├── user.py
│   │   ├── study_group.py
│   │   ├── sequence.py
│   │   ├── alignment.py
│   │   ├── distance_matrix.py
│   │   ├── phylogenetic_tree.py
│   │   └── audit_log.py
│   ├── schemas/                   # Esquemas Pydantic (request/response)
│   │   ├── user.py
│   │   ├── study_group.py
│   │   ├── sequence.py
│   │   ├── alignment.py
│   │   └── common.py              # Esquemas compartidos (paginación, errores)
│   ├── routers/                   # Endpoints agrupados por recurso
│   │   ├── auth.py
│   │   ├── groups.py
│   │   ├── sequences.py
│   │   ├── alignments.py
│   │   ├── phylogenetics.py
│   │   ├── exports.py
│   │   └── admin.py
│   ├── services/                  # Lógica de negocio
│   │   ├── ncbi_client.py         # Cliente asíncrono para NCBI E-utilities
│   │   ├── sequence_parser.py     # Parseo de FASTA, GenBank, EMBL
│   │   ├── input_sanitizer.py     # Validación de caracteres biológicos
│   │   ├── alignment_engine.py    # Needleman-Wunsch y Smith-Waterman
│   │   ├── distance_calculator.py # Generación de matrices de distancia
│   │   ├── tree_builder.py        # UPGMA y Neighbor-Joining
│   │   ├── report_generator.py    # Generación de PDFs
│   │   └── cache_manager.py       # Gestión de caché Redis
│   ├── tasks/                     # Tareas asíncronas Celery
│   │   ├── celery_app.py          # Configuración de Celery
│   │   ├── alignment_tasks.py     # Tareas de alineamiento
│   │   └── batch_tasks.py         # Tareas de procesamiento en lote
│   ├── middleware/                 # Middlewares
│   │   ├── auth.py                # Verificación JWT
│   │   └── audit.py               # Registro automático de acciones
│   └── utils/                     # Utilidades comunes
│       ├── substitution_matrices.py  # BLOSUM62, PAM250, etc.
│       └── format_converters.py      # Conversiones entre formatos
├── migrations/                    # Migraciones Alembic
├── tests/                         # Pruebas unitarias y de integración
│   ├── test_alignment_engine.py
│   ├── test_ncbi_client.py
│   ├── test_routers/
│   └── conftest.py                # Fixtures compartidos
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

### 6.2 Frontend

```
bioalign-frontend/
├── public/
│   └── index.html
├── src/
│   ├── main.jsx                   # Punto de entrada React
│   ├── App.jsx                    # Rutas principales
│   ├── api/                       # Capa de comunicación con el backend
│   │   ├── client.js              # Instancia Axios con interceptores (JWT)
│   │   ├── authApi.js
│   │   ├── groupsApi.js
│   │   ├── sequencesApi.js
│   │   ├── alignmentsApi.js
│   │   ├── phylogeneticsApi.js
│   │   └── exportsApi.js
│   ├── store/                     # Estado global (Zustand)
│   │   ├── authStore.js
│   │   ├── groupStore.js
│   │   └── taskStore.js           # Estado de tareas asíncronas en progreso
│   ├── pages/                     # Vistas principales
│   │   ├── LoginPage.jsx
│   │   ├── RegisterPage.jsx
│   │   ├── DashboardPage.jsx      # Vista general con grupos del usuario
│   │   ├── GroupDetailPage.jsx    # Secuencias, alineamientos y árbol de un grupo
│   │   ├── AlignmentResultPage.jsx
│   │   ├── PhyloTreePage.jsx
│   │   └── AdminAuditPage.jsx
│   ├── components/                # Componentes reutilizables
│   │   ├── layout/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── PageWrapper.jsx
│   │   ├── sequences/
│   │   │   ├── SequenceUploader.jsx       # Subida de archivos FASTA
│   │   │   ├── NCBIFetcher.jsx            # Input para accession number
│   │   │   ├── SequenceList.jsx
│   │   │   └── SequenceViewer.jsx         # Visualización con scroll virtual
│   │   ├── alignment/
│   │   │   ├── AlignmentConfigPanel.jsx   # Selección de algoritmo, matriz, gaps
│   │   │   ├── AlignmentViewer.jsx        # Renderizado coloreado del alineamiento
│   │   │   └── TaskProgressBar.jsx        # Indicador de progreso de tareas
│   │   ├── phylogenetics/
│   │   │   ├── DistanceMatrixTable.jsx    # Tabla de la matriz de distancias
│   │   │   └── PhyloTreeD3.jsx            # Componente D3 para el árbol
│   │   ├── visualization/
│   │   │   └── MolstarViewer.jsx          # Visor 3D embebido (proyección Etapa 2)
│   │   └── common/
│   │       ├── LoadingSpinner.jsx
│   │       ├── ErrorAlert.jsx
│   │       ├── ConfirmModal.jsx
│   │       └── ExportDropdown.jsx
│   ├── hooks/                     # Custom hooks
│   │   ├── useAuth.js
│   │   ├── useTaskPolling.js      # Polling del estado de tareas asíncronas
│   │   └── useWebSocket.js        # Conexión WebSocket para notificaciones
│   ├── utils/
│   │   ├── colorSchemes.js        # Esquemas de color por aminoácido/nucleótido
│   │   └── formatters.js          # Formateo de scores, porcentajes, fechas
│   └── styles/
│       └── tailwind.css
├── Dockerfile
├── vite.config.js
├── tailwind.config.js
├── package.json
└── README.md
```

---

## 7. Planificación del Desarrollo por Etapas

### ETAPA 1 — Sistema Core (V1.0)

La primera etapa comprende la construcción completa del sistema funcional de inicio a fin. Cada sprint tiene responsabilidades claramente divididas entre backend y frontend.

---

#### Sprint 1.1: Arquitectura Base y Conectividad de Datos

**Backend:**
- Inicialización del proyecto FastAPI con estructura de carpetas definida en la sección 6.1.
- Configuración de SQLAlchemy 2.0 con PostgreSQL y creación de los modelos ORM para las tablas: users, study_groups, sequences.
- Configuración de Alembic para migraciones de esquema.
- Desarrollo del cliente asíncrono para NCBI E-utilities con las siguientes características: rate limiting de 3 peticiones por segundo (sin API key) o 10 por segundo (con API key), reintentos automáticos con backoff exponencial ante errores 429 o 500, y timeout configurable.
- Módulo de parseo para formatos FASTA, GenBank y EMBL utilizando Biopython, con extracción normalizada de accession, organismo, descripción y secuencia cruda.
- Integración de Redis como caché de secuencias: antes de consultar NCBI, el sistema verifica si la secuencia ya existe en caché (TTL de 24 horas configurable).
- Módulo de sanitización de inputs que valide que las secuencias solo contengan caracteres válidos (ATCGU para nucleótidos; aminoácidos estándar de 20 letras para proteínas) y que rechace secuencias vacías o con longitud fuera de rango.
- Configuración de variables de entorno mediante archivo .env con validación por Pydantic Settings.

**Frontend:**
- Inicialización del proyecto React con Vite y configuración de Tailwind CSS.
- Configuración de la instancia Axios con interceptores para inyección automática del token JWT en los headers y manejo global de errores HTTP (401 redirige a login, 500 muestra alerta).
- Creación de las páginas base: LoginPage, RegisterPage y DashboardPage (esqueleto inicial).
- Componente NCBIFetcher: campo de texto para ingresar accession numbers (individual o separados por coma) con botón de fetch.
- Componente SequenceUploader: drag-and-drop para archivos FASTA/GenBank con previsualización del nombre y tamaño del archivo antes de enviarlo.

---

#### Sprint 1.2: Motor Algorítmico y Procesamiento Paralelo

**Backend:**
- Implementación del algoritmo Needleman-Wunsch (alineamiento global) vectorizado con NumPy: construcción de la matriz de scoring y traceback para obtener el alineamiento óptimo.
- Implementación de Smith-Waterman (alineamiento local) para detección de subcadenas homólogas.
- Soporte para matrices de sustitución configurables: BLOSUM62, BLOSUM45, PAM250, PAM120, y una matriz de identidad simple. Las matrices se cargan como arrays de NumPy desde archivos estáticos.
- Parámetros configurables por ejecución: penalización de apertura de gap (gap_open), penalización de extensión de gap (gap_extend), tipo de algoritmo.
- Módulo de cálculo de métricas post-alineamiento: score total, porcentaje de identidad, porcentaje de gaps, porcentaje de mismatches y longitud del alineamiento.
- Pipeline de Batch Processing: dado un grupo de estudio con N secuencias, ejecutar todos los N*(N-1)/2 alineamientos por pares y almacenar los resultados.
- Cálculo automatizado de la matriz de distancia evolutiva a partir de los scores de identidad (transformación configurable: identidad simple o modelo de corrección Jukes-Cantor).
- Configuración de Celery con Redis como broker: las tareas de alineamiento individual y batch se ejecutan en workers independientes. Cada tarea reporta su estado (PENDING, STARTED, SUCCESS, FAILURE) consultable por el frontend.
- Endpoint de consulta de estado de tarea: GET /api/v1/alignments/{task_id}/status retorna el estado actual y, si finalizó, el ID del resultado.

**Frontend:**
- Componente AlignmentConfigPanel: formulario para seleccionar el algoritmo (Needleman-Wunsch o Smith-Waterman), la matriz de sustitución (desplegable), y los valores numéricos de penalización de gaps.
- Componente TaskProgressBar: indicador visual que consulta periódicamente (polling cada 2 segundos) el estado de la tarea asíncrona y muestra porcentaje estimado o estado textual.
- Integración inicial del hook useTaskPolling para gestionar el ciclo de vida de las tareas desde el frontend.

---

#### Sprint 1.3: Interfaz de Usuario Completa

**Backend:**
- CRUD completo de Grupos de Estudio con validaciones (nombre único por usuario, límite de 50 secuencias por grupo como valor por defecto configurable).
- Endpoint de autocompletado de taxonomías: GET /api/v1/taxonomy/search?q=homo que consulte una tabla local precargada o el Taxonomy DB de NCBI y retorne sugerencias.
- Endpoint de exportación de alineamientos a formatos estándar: FASTA alineado y formato Clustal. El backend genera el archivo en memoria y lo retorna como respuesta de descarga.
- Endpoint de exportación CSV con columnas: secuencia A, secuencia B, algoritmo, score, identidad (%), gaps (%), fecha de ejecución.

**Frontend:**
- Maquetación completa del Dashboard: listado de grupos de estudio como tarjetas con nombre, número de secuencias, fecha de última actividad y acciones rápidas (ver, editar, eliminar).
- Módulo gestor de Grupos de Estudio: modal de creación con campo de nombre, descripción y autocompletado de taxonomía.
- Página GroupDetailPage: vista dividida en pestañas (Secuencias, Alineamientos, Árbol Filogenético).
- Componente SequenceViewer: renderizado del alineamiento con scroll virtual (react-window o react-virtualized) para soportar secuencias de miles de caracteres. Cada posición se colorea según el esquema de conservación seleccionado (esquemas Clustal, Zappo, Taylor o personalizado).
- Componente SequenceList: tabla con columnas de accession, organismo, tipo, longitud y acciones (ver, eliminar). Incluye barra de búsqueda/filtro.
- Componente ExportDropdown: menú desplegable con opciones de descarga (PDF, CSV, FASTA alineado, Clustal).

---

#### Sprint 1.4: Análisis Filogenético y Seguridad

**Backend:**
- Módulo tree_builder con implementación de los algoritmos UPGMA (agrupamiento jerárquico) y Neighbor-Joining a partir de la matriz de distancias. Ambos algoritmos deben producir una cadena en formato Newick estándar como salida.
- Almacenamiento del árbol en la tabla phylogenetic_trees con referencia a la matriz de distancia utilizada y metadatos del algoritmo.
- Sistema de autenticación completo: registro con validación de email y contraseña (mínimo 8 caracteres, al menos una mayúscula y un número), login que retorna access_token (expiración 30 minutos) y refresh_token (expiración 7 días).
- Middleware de autorización por roles: los endpoints de administración (auditoría) solo son accesibles por usuarios con rol 'admin'.
- Middleware de auditoría: registra automáticamente en audit_logs cada ejecución de alineamiento, generación de árbol, exportación y acciones de administración, incluyendo user_id, tipo de acción, parámetros resumidos e IP de origen.

**Frontend:**
- Componente PhyloTreeD3: renderizado del árbol filogenético en SVG usando D3.js. Debe soportar interacciones como zoom, pan, hover sobre nodos (mostrando nombre del organismo y distancia al nodo padre), y colapso/expansión de ramas.
- Componente DistanceMatrixTable: tabla con heatmap visual donde la intensidad del color representa la distancia evolutiva. Los encabezados de fila y columna muestran los nombres de los organismos.
- Página de login y registro con validación de formularios en el cliente.
- Protección de rutas: redirección automática a login si el usuario no está autenticado (verificación del token en el store).
- Página AdminAuditPage (solo visible para admin): tabla paginada y filtrable de logs de auditoría.

---

#### Sprint 1.5: Despliegue, DevOps y Cierre

**Backend:**
- Dockerfile del backend con imagen base python:3.11-slim, instalación de dependencias y ejecución con uvicorn.
- Docker Compose que levante los servicios: backend (FastAPI), worker (Celery), PostgreSQL, Redis.
- Pipeline de CI/CD en GitHub Actions: al hacer push a main, se ejecutan las pruebas con pytest, se verifica el linting con ruff, y si todo pasa, se construye la imagen Docker.
- Módulo report_generator: generación de reportes PDF que incluya un encabezado con nombre del grupo de estudio y fecha, tabla resumen de secuencias analizadas, los mejores y peores alineamientos por score, imagen del árbol filogenético (renderizado en servidor con matplotlib o similar), y parámetros algorítmicos utilizados.
- Pruebas unitarias mínimas requeridas: test del motor de alineamiento (verificar scores conocidos con secuencias de prueba), test de la sanitización de inputs, test de los endpoints de autenticación, test del flujo completo de creación de grupo, subida de secuencia y ejecución de alineamiento (E2E).

**Frontend:**
- Dockerfile del frontend con imagen base node:20-alpine, build de producción con Vite y servido con nginx.
- Integración en el docker-compose general del proyecto.
- Pruebas E2E con Playwright o Cypress que cubran el flujo principal: login, crear grupo, agregar secuencia, ejecutar alineamiento, ver resultado, generar árbol, exportar PDF.
- Revisión final de responsividad en pantallas de escritorio (1280px mínimo como target principal).

---

### ETAPA 2 — Análisis Estructural y Masivo (V2.0) — Proyección

Esta etapa es una proyección a futuro. Se documenta para establecer la hoja de ruta, pero no forma parte del desarrollo inmediato.

#### Sprint 2.1: Integración de Múltiples Bases de Datos Biológicas

**Backend:**
- Cliente API para UniProt: obtención de anotaciones funcionales, dominios InterPro y Gene Ontology (GO) terms asociados a una proteína por accession.
- Cliente API para PDB: descarga de archivos de estructura 3D (formato mmCIF o PDB) dado un PDB ID.
- Cliente API para Ensembl: acceso a datos genómicos eucariotas, transcritos y variantes.
- Motor de mapeo cruzado de identificadores (cross-referencing): dado un accession de NCBI, obtener automáticamente el UniProt ID correspondiente y viceversa, utilizando el servicio ID Mapping de UniProt.
- Motor de búsqueda interno por función biológica: indexación de los GO terms y palabras clave funcionales de las secuencias almacenadas, permitiendo búsquedas como "kinase" o "DNA repair".

**Frontend:**
- Panel de información enriquecida de secuencias: al seleccionar una secuencia, mostrar pestañas adicionales con anotaciones de UniProt, dominios conservados y enlaces a PDB si la estructura está disponible.
- Barra de búsqueda avanzada con filtros por función biológica, organismo y base de datos de origen.

#### Sprint 2.2: Alineamiento Múltiple de Secuencias (MSA) y HMMs

**Backend:**
- Implementación de un algoritmo progresivo de alineamiento múltiple (inspirado en ClustalW): construcción de un guide tree por pares, seguido de alineamiento progresivo siguiendo el orden del árbol.
- Módulo de construcción de perfiles HMM a partir de los MSA generados, utilizando hmmmer (wrapper en Python) o implementación simplificada propia.
- Búsqueda de nuevas secuencias contra perfiles HMM generados.
- Cálculo de entropía por posición para generación de Sequence Logos.
- Detección automática de dominios y motivos conservados en base a los MSA.

**Frontend:**
- Visualizador de MSA con coloreado por conservación y scroll virtual para múltiples secuencias.
- Componente de Sequence Logo renderizado con D3.js: gráfico de letras apiladas donde la altura representa la conservación.
- Panel de dominios detectados con representación gráfica sobre la secuencia lineal.

#### Sprint 2.3: Visualización Tridimensional (3D) de Proteínas

**Backend:**
- Endpoint para servir archivos de estructura 3D (mmCIF/PDB) almacenados o descargados bajo demanda del PDB.
- Módulo de alineamiento estructural 3D con cálculo de RMSD entre dos estructuras.
- Endpoint que retorne el mapeo de mutaciones/mismatches (detectados en alineamientos de secuencia) sobre las posiciones de la estructura 3D.

**Frontend:**
- Integración de Mol* Viewer como componente React embebido.
- Resaltado automático de mutaciones sobre la estructura 3D cargada.
- Superposición visual de dos proteínas alineadas estructuralmente.
- Herramientas de interacción: visualización de puentes de hidrógeno, superficies hidrofóbicas, selección de residuos.

#### Sprint 2.4: Análisis de Variantes (SNP/Indels) y Patogenicidad

**Backend:**
- Algoritmo de detección de SNPs y pequeñas inserciones/deleciones a partir de los alineamientos.
- Clasificación de variantes: sinónimas vs. no sinónimas (missense), con traducción del codón afectado.
- Cliente API para ClinVar: cruce de variantes detectadas con registros de significancia clínica.
- Integración de predictores de impacto funcional (wrapper para SIFT o PolyPhen-2 vía sus APIs o bases de datos precomputadas).
- Generación de reportes clínicos en PDF con tabla de variantes ordenadas por riesgo.

**Frontend:**
- Panel de variantes: tabla interactiva con columnas de posición, cambio, tipo, significancia clínica y predicción de impacto.
- Indicadores visuales de riesgo (colores según patogenicidad).
- Enlace directo a registros de ClinVar desde cada variante.

#### Sprint 2.5: Genómica Comparativa y Sintenia

**Backend:**
- Soporte para secuencias a escala cromosómica (millones de bases), con almacenamiento optimizado y alineamientos heurísticos segmentados.
- Detección de bloques de sintenia entre cromosomas de diferentes especies.
- Algoritmos heurísticos para identificar eventos de recombinación y transferencia horizontal de genes.

**Frontend:**
- Gráficos genómicos circulares interactivos (Circos plots) renderizados con D3.js.
- Visualización de bloques de sintenia como cintas coloreadas conectando regiones homólogas entre cromosomas.
- Herramientas de filtrado por tipo de región (intergénica vs. exónica codificante).

---

### ETAPA 3 — IA, Big Data y Medicina de Precisión (V3.0) — Proyección

#### Sprint 3.1: IA para Predicción Estructural y Funcional

**Backend:**
- Integración con AlphaFold API o ESMFold para predicción de estructura 3D de proteínas sin registro en PDB.
- Generación de embeddings proteicos mediante modelos de lenguaje de proteínas (ESM-2) para clasificación funcional no supervisada.
- Clustering avanzado de proteínas basado en distancia coseno de embeddings.
- Interfaz conversacional impulsada por LLM para consultar y resumir literatura científica asociada a genes específicos.
- Predicción de estabilidad termodinámica de proteínas mutadas.

**Frontend:**
- Visualización de predicciones 3D de AlphaFold con indicador de confianza (pLDDT) por residuo.
- Gráfico de clustering de proteínas (scatter plot 2D de embeddings reducidos con t-SNE o UMAP).
- Chat integrado para consultas de literatura científica.

#### Sprint 3.2: Escalabilidad a Big Data Genómico (NGS)

**Backend:**
- Módulo de ingesta y control de calidad para archivos FASTQ crudos de secuenciadores.
- Implementación de mapeo de lecturas basado en Burrows-Wheeler Transform (BWT) contra genomas de referencia.
- Migración de cargas pesadas a Apache Spark para procesamiento distribuido.
- Soporte para formatos comprimidos BAM/CRAM.
- Pipeline automatizado de variant calling desde lecturas crudas.

**Frontend:**
- Dashboard de calidad de secuenciación con métricas QC (distribución de calidad por base, contenido GC, duplicados).
- Navegador genómico simplificado para visualizar reads mapeados contra el genoma de referencia.

#### Sprint 3.3: Farmacogenómica y Drug Discovery

**Backend:**
- Módulo de Molecular Docking automatizado en la nube.
- Algoritmo de identificación de binding pockets en proteínas.
- Integración con PharmGKB para cruce de variantes con respuestas farmacológicas.
- Cálculo de binding affinity entre proteínas mutadas y librerías de ligandos.

**Frontend:**
- Visualización interactiva 3D del complejo Ligando-Receptor con Mol*.
- Panel de resultados de docking con ranking de afinidad.

#### Sprint 3.4: Epidemiología Genómica

**Backend:**
- Pipeline especializado para genomas virales (SARS-CoV-2, Influenza, Dengue).
- Construcción de redes de transmisión epidemiológica basadas en acumulación de mutaciones con timestamp.
- Módulo predictivo de escape inmunológico basado en mutaciones en proteínas de superficie.
- Sistema de alerta temprana ante firmas de mutación atípicas o convergencia evolutiva de alto riesgo.

**Frontend:**
- Mapas geoespaciales interactivos correlacionando linajes genéticos con brotes por ubicación geográfica.
- Visualización de redes de transmisión como grafos interactivos.
- Panel de alertas con notificaciones de variantes de interés.

#### Sprint 3.5: Ecosistema Abierto y API Pública

**Backend:**
- Documentación formal OpenAPI/Swagger de todos los endpoints públicos.
- SDKs oficiales en Python y R para consumo externo.
- Conectores de exportación hacia repositorios GEO, SRA y Jupyter Notebooks.
- Sistema de Workspaces Colaborativos en tiempo real con WebSocket.

**Frontend:**
- Portal de documentación interactiva de la API con ejemplos ejecutables.
- Módulo de exportación de gráficos en formatos de publicación (SVG alta resolución, esquemas daltónico-amigables).
- Interfaz de Workspaces Colaborativos con edición y comentarios en tiempo real sobre alineamientos.

---

## 8. Requisitos No Funcionales

### 8.1 Rendimiento
- El alineamiento par a par de secuencias de hasta 10,000 caracteres debe completarse en menos de 30 segundos.
- El sistema debe soportar al menos 10 usuarios concurrentes ejecutando tareas sin degradación perceptible.
- El caché de Redis debe reducir en al menos un 80% las descargas repetidas desde NCBI.

### 8.2 Seguridad
- Todas las contraseñas se almacenan con bcrypt (factor de costo 12).
- Los tokens JWT tienen expiración configurable (30 minutos por defecto para access_token).
- Se implementa rate limiting en los endpoints públicos (100 peticiones por minuto por IP).
- Las entradas de secuencias son sanitizadas antes de cualquier procesamiento.

### 8.3 Disponibilidad y Recuperación
- El sistema debe contar con respaldos automáticos de la base de datos PostgreSQL (diarios como mínimo).
- Los contenedores Docker se configuran con políticas de reinicio automático.

### 8.4 Usabilidad
- La interfaz es funcional en navegadores modernos (Chrome, Firefox, Edge en sus últimas dos versiones).
- El diseño es orientado a escritorio como prioridad (1280px mínimo), con adaptación básica para tablets.

### 8.5 Mantenibilidad
- El código sigue las convenciones PEP 8 para Python y las recomendaciones de Airbnb Style Guide para JavaScript/React.
- Cobertura mínima de pruebas del 70% en el backend para la Etapa 1.
- Toda función pública del backend debe contar con docstring descriptivo.

---

## 9. Glosario de Términos Bioinformáticos

- **Alineamiento de secuencias:** Proceso de comparar dos o más secuencias biológicas para identificar regiones de similitud que pueden indicar relaciones evolutivas o funcionales.
- **Needleman-Wunsch:** Algoritmo de programación dinámica para alineamiento global que encuentra la mejor alineación completa entre dos secuencias.
- **Smith-Waterman:** Algoritmo de programación dinámica para alineamiento local que identifica las subcadenas más similares entre dos secuencias.
- **Matriz de sustitución (BLOSUM, PAM):** Matrices numéricas que asignan puntajes a la probabilidad de que un aminoácido o nucleótido sea reemplazado por otro durante la evolución.
- **Gap:** Espacio insertado en una secuencia durante el alineamiento para representar una inserción o deleción evolutiva (indel).
- **Árbol filogenético:** Diagrama ramificado que representa las relaciones evolutivas entre organismos o secuencias.
- **UPGMA:** Método de agrupamiento jerárquico para construir árboles filogenéticos asumiendo una tasa de evolución constante.
- **Neighbor-Joining:** Método de construcción de árboles filogenéticos que no asume tasa de evolución constante.
- **Formato Newick:** Representación textual estándar de árboles filogenéticos usando paréntesis anidados.
- **NCBI:** National Center for Biotechnology Information, principal base de datos pública de secuencias biológicas.
- **Accession number:** Identificador único asignado a cada secuencia en bases de datos biológicas.
- **FASTA:** Formato de texto para representar secuencias de nucleótidos o aminoácidos.
- **GenBank:** Formato de archivo que incluye la secuencia y su metadata asociada (organismo, publicaciones, anotaciones).
- **MSA:** Multiple Sequence Alignment, alineamiento de tres o más secuencias simultáneamente.
- **HMM:** Hidden Markov Model, modelo probabilístico utilizado para representar familias de proteínas y buscar nuevos miembros.
- **SNP:** Single Nucleotide Polymorphism, variación de un solo nucleótido en una posición del genoma.
- **Sintenia:** Conservación del orden de genes en cromosomas de diferentes especies.

---

*Documento generado como especificación técnica para desarrollo con Claude Code. Cada sprint está diseñado para ser ejecutable de forma independiente siguiendo el orden establecido.*