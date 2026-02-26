# BioAlign-Sys Frontend

Frontend del sistema BioAlign-Sys construido con React + Vite + Tailwind CSS.

## Características Implementadas (Sesión 1)

✅ **Interfaz de Usuario:**
- Página de demostración de algoritmos
- Selector de casos predefinidos
- Panel de configuración (algoritmo, matriz, gaps)
- Visualización coloreada de alineamientos
- Métricas de alineamiento

✅ **Casos de Demostración:**
- Hemoglobin: Human vs Chimp (~98% identidad)
- Cytochrome C: Human vs Horse (~85% identidad)
- Insulin: Human vs Dog (~90% identidad)

✅ **Algoritmos:**
- Needleman-Wunsch (global)
- Smith-Waterman (local)

## Instalación

```bash
# Instalar dependencias
npm install

# O con yarn
yarn install
```

## Ejecución

```bash
# Modo desarrollo
npm run dev

# O con yarn
yarn dev
```

La aplicación estará disponible en: http://localhost:5173

## Configuración

El frontend se comunica con el backend en `http://localhost:8000`. Para cambiar esta URL:

1. Crear archivo `.env` en la raíz del proyecto
2. Agregar: `VITE_API_URL=http://tu-backend-url:puerto/api/v1`

## Estructura del Proyecto

```
bioalign-frontend/
├── src/
│   ├── main.jsx                 # Punto de entrada
│   ├── App.jsx                  # Componente raíz con rutas
│   ├── index.css                # Estilos globales
│   ├── api/
│   │   ├── client.js            # Cliente Axios
│   │   └── alignmentsApi.js     # ⭐ API de alineamientos
│   ├── pages/
│   │   └── AlgorithmDemoPage.jsx  # ⭐ Página principal
│   ├── components/
│   │   ├── alignment/
│   │   │   ├── AlignmentViewer.jsx      # ⭐ Visualización coloreada
│   │   │   ├── ScoreMetrics.jsx         # Métricas
│   │   │   ├── SequenceSelector.jsx     # Selector de casos
│   │   │   └── AlignmentConfigPanel.jsx # Configuración
│   │   └── common/
│   │       ├── LoadingSpinner.jsx
│   │       └── ErrorAlert.jsx
│   └── utils/
├── public/
├── index.html
├── vite.config.js
├── tailwind.config.js
└── package.json
```

## Uso

### 1. Seleccionar un caso de demostración

En la columna izquierda, haz clic en uno de los casos predefinidos:
- **Hemoglobin: Human vs Chimp** - Proteínas casi idénticas
- **Cytochrome C: Human vs Horse** - Conservación evolutiva
- **Insulin: Human vs Dog** - Metabolismo conservado

### 2. Configurar parámetros (opcional)

En el panel de configuración puedes ajustar:
- Algoritmo (Needleman-Wunsch o Smith-Waterman)
- Matriz de sustitución (BLOSUM62, PAM250, IDENTITY)
- Penalizaciones de gap

### 3. Ejecutar alineamiento

Presiona el botón "🧬 Ejecutar Alineamiento"

### 4. Ver resultados

- **Métricas:** Score, identidad %, matches, mismatches, gaps
- **Visualización:** Secuencias alineadas con código de colores
  - 🟢 Verde: Match exacto
  - 🔴 Rojo: Mismatch
  - ⚫ Gris: Gap (-)

## Esquema de Colores

```
Match exacto:     #4ade80 (verde)
Mismatch:         #f87171 (rojo)
Gap:              #9ca3af (gris)
```

## Próximas Fases

**Sesión 2:**
- Mejorar visualización con scroll horizontal
- Agregar exportación de resultados
- Comparación lado a lado de algoritmos

**Sesión 3:**
- Componente de visualización de árboles filogenéticos (D3.js)
- Página PhyloTreeDemoPage
- Matriz de distancias con heatmap

**Fase 4:**
- Autenticación de usuarios
- Historial de alineamientos
- Integración con NCBI

## Tecnologías

- **Framework:** React 18.2.0
- **Build Tool:** Vite 5.1.0
- **Estilos:** Tailwind CSS 3.4.1
- **HTTP Client:** Axios 1.6.7
- **Routing:** React Router DOM 6.22.0

## Build para Producción

```bash
# Generar build optimizado
npm run build

# Preview del build
npm run preview
```

Los archivos de producción se generan en la carpeta `dist/`

## Licencia

MIT
