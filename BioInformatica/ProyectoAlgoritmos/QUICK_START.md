# 🚀 Guía de Inicio Rápido - BioAlign-Sys

## Prerequisitos

- **Python 3.10+** instalado
- **Node.js 18+** y npm instalado
- **Git** (opcional, si clonas el repo)

## 🎯 Inicio en 3 Pasos

### 1️⃣ Preparar el Backend

**Windows:**
```bash
cd bioalign-backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
cd bioalign-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2️⃣ Preparar el Frontend

```bash
cd bioalign-frontend
npm install
```

### 3️⃣ Ejecutar (2 terminales)

**Terminal 1 - Backend:**

Windows:
```bash
start_backend.bat
```

Linux/Mac:
```bash
./start_backend.sh
```

O manualmente:
```bash
cd bioalign-backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**

Windows:
```bash
start_frontend.bat
```

Linux/Mac:
```bash
./start_frontend.sh
```

O manualmente:
```bash
cd bioalign-frontend
npm run dev
```

## 🌐 Acceder a la Aplicación

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **Documentación API:** http://localhost:8000/docs

## 🧪 Probar Funcionalidad

### Opción 1: Desde la UI (Recomendado)

1. Abre http://localhost:5173
2. Selecciona "Hemoglobin: Human vs Chimp"
3. Haz clic en "🧬 Ejecutar Alineamiento"
4. Observa los resultados:
   - Identidad: ~100% (secuencias idénticas)
   - Visualización coloreada
   - Métricas detalladas

### Opción 2: Desde la API

**Usando curl:**
```bash
curl -X POST "http://localhost:8000/api/v1/align/needleman-wunsch" \
  -H "Content-Type: application/json" \
  -d '{
    "sequence_a": "MVHLTPEEKSAVTALWGKVNVDEV",
    "sequence_b": "MVHLTPEEKALVTALWGKVNVDEA",
    "matrix": "BLOSUM62",
    "gap_open": -10,
    "gap_extend": -1
  }'
```

**Usando Swagger UI:**
1. Abre http://localhost:8000/docs
2. Expande "POST /api/v1/align/needleman-wunsch"
3. Haz clic en "Try it out"
4. Ingresa las secuencias
5. Haz clic en "Execute"

### Opción 3: Ejecutar Tests

```bash
cd bioalign-backend
source venv/bin/activate  # Windows: venv\Scripts\activate
pytest tests/ -v
```

Deberías ver:
```
✅ test_identical_sequences PASSED
✅ test_simple_alignment PASSED
✅ test_finds_local_match PASSED
... (15+ tests)
```

## 🎬 Casos de Demostración

### Caso 1: Hemoglobinas (Primates)
- **Proteínas:** Human vs Chimpanzee
- **Esperado:** ~98-99% identidad
- **Interpretación:** Divergencia evolutiva reciente (~6M años)

### Caso 2: Cytochrome C (Mamíferos)
- **Proteínas:** Human vs Horse
- **Esperado:** ~85% identidad
- **Interpretación:** Conservación por función crítica

### Caso 3: Insulinas (Mamíferos)
- **Proteínas:** Human vs Dog
- **Esperado:** ~90% identidad
- **Interpretación:** Conservación metabólica

## 🔧 Solución de Problemas

### Backend no inicia

**Error:** `ModuleNotFoundError: No module named 'fastapi'`
```bash
cd bioalign-backend
source venv/bin/activate
pip install -r requirements.txt
```

**Error:** `Address already in use`
```bash
# Cambiar puerto en bioalign-backend/app/config.py
PORT: int = 8001  # En vez de 8000
```

### Frontend no inicia

**Error:** `Cannot find module 'react'`
```bash
cd bioalign-frontend
npm install
```

**Error:** `Port 5173 is in use`
```bash
# Cambiar puerto en bioalign-frontend/vite.config.js
server: {
  port: 5174  # En vez de 5173
}
```

### CORS Errors

Verifica que el backend esté configurado para aceptar peticiones desde el frontend:

En `bioalign-backend/app/config.py`:
```python
CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"
```

## 📊 Estructura de Archivos

```
ProyectoAlgoritmos/
├── bioalign-backend/       # Backend FastAPI
├── bioalign-frontend/      # Frontend React
├── start_backend.bat       # Script de inicio (Windows)
├── start_frontend.bat      # Script de inicio (Windows)
├── start_backend.sh        # Script de inicio (Linux/Mac)
├── start_frontend.sh       # Script de inicio (Linux/Mac)
├── QUICK_START.md          # Esta guía
└── README_IMPLEMENTATION.md # Documentación completa
```

## 🎓 Próximos Pasos

Una vez que todo funcione:

1. **Explora los 3 casos de demostración** en la UI
2. **Lee la documentación API** en http://localhost:8000/docs
3. **Ejecuta los tests** para entender el comportamiento
4. **Revisa el código** en `bioalign-backend/app/services/alignment_engine.py`
5. **Experimenta** con tus propias secuencias

## 📚 Documentación Adicional

- **README_IMPLEMENTATION.md:** Documentación completa de implementación
- **bioalign-backend/README.md:** Documentación del backend
- **bioalign-frontend/README.md:** Documentación del frontend
- **Readme.md:** Especificación técnica original

## 💡 Tips

- **Usa Swagger UI** para probar la API fácilmente
- **Abre las DevTools** del navegador para ver peticiones
- **Revisa los logs** de la terminal para debugging
- **Los tests son ejemplos** de cómo usar los algoritmos

## 🎉 ¡Listo!

Si llegaste aquí y todo funciona:

✅ Backend corriendo en http://localhost:8000
✅ Frontend corriendo en http://localhost:5173
✅ Tests pasando
✅ Demo cases funcionando

**¡Felicidades! El sistema está completamente operativo. 🚀**

---

Para más información, consulta README_IMPLEMENTATION.md
