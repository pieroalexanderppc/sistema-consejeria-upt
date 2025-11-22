# 🌐 Sistema de Consejería y Tutoría - Versión Web

Sistema web para registrar y gestionar atenciones de consejería y tutoría con base de datos SQLite.

## 📋 Requisitos Previos

Antes de instalar, asegúrate de tener instalado:

### Python 3.8 o superior
- **Verificar instalación:**
  ```powershell
  python --version
  ```
  
- **Si no está instalado:**
  1. Descarga desde: https://www.python.org/downloads/
  2. Durante la instalación, **MARCA LA OPCIÓN**: ☑️ "Add Python to PATH"
  3. Verifica instalación: `python --version`

### pip (Gestor de paquetes)
- Viene incluido con Python 3.4+
- **Verificar:**
  ```powershell
  pip --version
  ```

## 🚀 Instalación y Ejecución

### Paso 1: Descargar el proyecto
```powershell
# Si tienes git instalado
git clone <url-del-repositorio>
cd PRACTICA_CALIFICADA_Paja

# O simplemente extrae el archivo ZIP en una carpeta
```

### Paso 2: Crear entorno virtual (Recomendado)

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias
```powershell
pip install -r requirements.txt
```

**Si da error, instalar manualmente:**
```powershell
pip install Flask==3.0.0 Werkzeug==3.0.1
```

### Paso 4: Ejecutar la aplicación
```powershell
python app.py
```

**Deberías ver:**
```
======================================================================
🌐 SISTEMA DE CONSEJERÍA Y TUTORÍA - VERSIÓN WEB
======================================================================
🚀 Servidor iniciado en: http://127.0.0.1:5000
📊 Base de datos: consejeria.db
👤 3 usuarios creados (admin, docente, estudiante)
📝 12 atenciones de ejemplo registradas
======================================================================
 * Running on http://127.0.0.1:5000
```

### Paso 5: Abrir en el navegador
```
http://127.0.0.1:5000
o
http://localhost:5000
```

## 🔧 Solución de Problemas

### ❌ Error: "python no se reconoce como comando"
**Solución:**
1. Agrega Python al PATH de Windows:
   - Busca "Variables de entorno" en Windows
   - Edita la variable PATH
   - Añade la ruta de instalación de Python (ej: `C:\Python39\`)
2. O intenta usar: `python3` en lugar de `python`
3. Reinicia la terminal/PowerShell

### ❌ Error: "No module named 'flask'"
**Solución:**
```powershell
# Asegúrate de activar el entorno virtual primero
venv\Scripts\activate

# Luego instala las dependencias
pip install -r requirements.txt
```

### ❌ Error: "Address already in use" o "Port 5000 is already in use"
**Solución:**
```powershell
# Detener procesos Python existentes (Windows)
taskkill /F /IM python.exe

# Linux/Mac
killall python

# O cambiar el puerto en app.py (última línea):
# app.run(debug=True, host='0.0.0.0', port=5001)
```

### ❌ La base de datos no se crea o tiene errores
**Solución:**
```powershell
# Eliminar base de datos corrupta (Windows)
del consejeria.db

# Linux/Mac
rm consejeria.db

# Reiniciar la aplicación
python app.py
```

### ❌ Navegador muestra "No se puede acceder a este sitio"
**Solución:**
1. Verifica que el servidor esté corriendo (debe mostrar el mensaje de inicio)
2. Comprueba que no haya errores en la terminal
3. Revisa el firewall de Windows (puede bloquear el puerto 5000)
4. Intenta con: http://127.0.0.1:5000

### ❌ Error: "Permission denied" al activar entorno virtual
**Solución (Windows PowerShell):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 🔐 Credenciales de Acceso

**IMPORTANTE:** Debe usar correo corporativo (@upt.pe o @virtual.upt.pe)

### 👑 Administrador
- **Correo:** `admin@upt.pe`
- **Contraseña:** `admin`
- **Permisos:** Gestión completa de atenciones + Gestión de usuarios

### 👨‍🏫 Docentes (5 cuentas disponibles)
- **Dr. Juan Carlos Pérez García:** `docente@upt.pe` / `123`
- **Mg. Ana María Torres Valverde:** `atorres@upt.pe` / `123`
- **Lic. Roberto Mendoza Castillo:** `rmendoza@upt.pe` / `123`
- **Dr. Luis Fernando Quispe Mamani:** `lquispe@upt.pe` / `123`
- **Psic. Carmen Rosa Díaz Flores:** `cdiaz@upt.pe` / `123`
- **Permisos:** Ver, Crear, Editar, Eliminar atenciones (donde son responsables)

### 👤 Estudiantes (12 cuentas disponibles)
Todos los estudiantes que aparecen en las atenciones ya tienen cuentas creadas:

| Código | Nombre Completo | Correo | Contraseña |
|--------|----------------|--------|------------|
| 2021001234 | María Elena González Rodríguez | `2021001234@virtual.upt.pe` | `123` |
| 2020045678 | Carlos Alberto Ramírez López | `2020045678@virtual.upt.pe` | `123` |
| 2019089012 | Andrea Sofía Silva Paredes | `2019089012@virtual.upt.pe` | `123` |
| 2019012345 | Pedro José Vargas Huamán | `2019012345@virtual.upt.pe` | `123` |
| 2022034567 | Luis Miguel Flores Mendoza | `2022034567@virtual.upt.pe` | `123` |
| 2021056789 | José Antonio Campos Ríos | `2021056789@virtual.upt.pe` | `123` |
| 2020012890 | Diana Carolina Rojas Vega | `2020012890@virtual.upt.pe` | `123` |
| 2018067834 | Ricardo Manuel Huamán Torres | `2018067834@virtual.upt.pe` | `123` |
| 2019045623 | Lucía Fernanda Mendoza Castañeda | `2019045623@virtual.upt.pe` | `123` |
| 2021078945 | Valeria Isabel Sánchez Morales | `2021078945@virtual.upt.pe` | `123` |
| 2022089456 | Miguel Ángel López Fernández | `2022089456@virtual.upt.pe` | `123` |
| 2020034512 | Alejandra Sofía Torres Maldonado | `2020034512@virtual.upt.pe` | `123` |

- **Permisos:** Ver todas las atenciones, Crear y Editar solo sus propias atenciones

> 💡 **Nota:** Puedes usar cualquiera de estas cuentas para probar el sistema. Todos los estudiantes usan su código como usuario + @virtual.upt.pe

## ✨ Características

### 🔐 Autenticación y Seguridad
- ✅ **Login con correos corporativos** (@upt.pe, @virtual.upt.pe)
- ✅ **Registro público** para estudiantes
- ✅ **Sistema de roles** (Estudiante, Docente, Administrador)
- ✅ **Control de acceso** por permisos
- ✅ **Estados de usuario** (activo/inactivo)
- ✅ **Validación de contraseñas** y confirmación

### 📊 Gestión de Atenciones
- ✅ **CRUD completo** - Crear, Leer, Editar, Eliminar
- ✅ **Fecha y hora automáticas** - No se pueden modificar manualmente
- ✅ **Validaciones robustas**: código estudiante 10 dígitos
- ✅ **Búsqueda avanzada** por código/nombre de estudiante
- ✅ **Vista detallada** con toda la información
- ✅ **Registro de evidencias** (opcional)

### 👥 Gestión de Usuarios (Solo Admin)
- ✅ **CRUD de usuarios** - Crear, Editar, Ver usuarios
- ✅ **Activar/Desactivar** cuentas (en lugar de eliminar)
- ✅ **Gestión de roles** y permisos
- ✅ **Validación de correos** corporativos
- ✅ **Usuarios inactivos** no pueden iniciar sesión

### 📈 Reportes y Estadísticas
- ✅ **Dashboard interactivo** con métricas en tiempo real
- ✅ **Reportes visuales** por semestre, docente y tema
- ✅ **Gráficos de progreso** con porcentajes
- ✅ **Estadísticas personalizadas** según rol

### 🎨 Interfaz y Diseño
- ✅ **Diseño responsivo** con Bootstrap 5
- ✅ **Interfaz moderna** y profesional
- ✅ **Iconos Bootstrap** para mejor UX
- ✅ **Mensajes flash** para feedback al usuario

## 📊 Datos de Prueba

El sistema incluye **12 atenciones reales** de ejemplo con:
- Semestres 2025-I y 2025-II
- 5 docentes distintos
- 5 temas de consejería según especificación:
  * Consejería en, asuntos relacionados con el plan de estudios
  * Consejería en, asuntos relacionados con el desarrollo profesional
  * Consejería en, asuntos relacionados con la inserción laboral
  * Asuntos Académicos del Proceso de Plan de Tesis o Tesis
  * Otros
- Casos realistas y detallados
- Fechas válidas de 2025

## 🔐 Tabla de Permisos por Rol

| Funcionalidad | Estudiante | Docente | Admin |
|--------------|-----------|---------|-------|
| **Atenciones** ||||
| Ver todas las atenciones | ✅ | ✅ | ✅ |
| Filtrar "Mis Atenciones" | ✅ (como estudiante) | ✅ (como docente) | ✅ (todas) |
| Ver detalle de atención | ✅ | ✅ | ✅ |
| Crear nueva atención | ✅ | ✅ | ✅ |
| Editar **propia** atención | ✅ Solo las suyas | ✅ Solo donde es docente | ✅ Todas |
| Eliminar atención | ❌ Nunca | ✅ Solo donde es docente | ✅ Todas |
| Buscar atenciones | ✅ | ✅ | ✅ |
| Ver reportes | ✅ | ✅ | ✅ |
| **Usuarios** ||||
| Ver lista de usuarios | ❌ | ❌ | ✅ |
| Crear nuevo usuario | ❌ | ❌ | ✅ |
| Editar usuario | ❌ | ❌ | ✅ |
| Activar/Desactivar usuario | ❌ | ❌ | ✅ |

### 📝 Notas Importantes:
- **Fecha y Hora**: Se registran automáticamente y no se pueden modificar
- **Estudiantes**: Solo pueden editar atenciones donde ellos son el estudiante registrado
- **Docentes**: Solo pueden editar/eliminar atenciones donde ellos son el docente responsable
- **Admin**: Tiene control total sobre todas las funcionalidades
- **Usuarios Inactivos**: No pueden iniciar sesión (mejor que eliminar)

## 🗂️ Estructura del Proyecto

```
PRACTICA_CALIFICADA_Paja/
├── app.py                  # Aplicación principal
├── requirements.txt        # Dependencias
├── consejeria.db          # Base de datos (se crea automáticamente)
├── templates/             # Plantillas HTML
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── atenciones.html
│   ├── ver_atencion.html
│   ├── nueva_atencion.html
│   ├── editar_atencion.html
│   ├── reportes.html
│   ├── usuarios.html
│   ├── nuevo_usuario.html
│   └── editar_usuario.html
└── static/                # Archivos estáticos (vacío, usa CDN)
```

## 🔧 Tecnologías

- **Backend:** Python + Flask
- **Base de Datos:** SQLite
- **Frontend:** Bootstrap 5 + Bootstrap Icons
- **Autenticación:** Flask Session

## 📝 Uso del Sistema

### Como Docente:
1. Inicia sesión con credenciales de docente
2. Ve el dashboard con estadísticas
3. Registra nuevas atenciones desde el menú
4. Consulta, edita o elimina atenciones
5. Genera reportes estadísticos

### Como Estudiante:
1. Inicia sesión con credenciales de estudiante
2. Consulta todas las atenciones registradas
3. Ve detalles de cada atención
4. Accede a reportes y estadísticas

## 🛡️ Seguridad

- Sesiones con secret_key
- Decoradores para control de acceso por rol
- Validación de campos en formularios
- Confirmación antes de eliminar registros

## 📦 Base de Datos

### Tabla: usuarios
- Almacena credenciales y roles de usuarios

### Tabla: atenciones
- Todos los registros de atenciones
- Relación con docentes y estudiantes
- Campos de texto completos para consulta y atención

## 🎯 Funcionalidades por Rol

| Funcionalidad | Docente | Estudiante |
|--------------|---------|------------|
| Ver Dashboard | ✅ | ✅ |
| Ver Atenciones | ✅ | ✅ |
| Crear Atención | ✅ | ❌ |
| Eliminar Atención | ✅ | ❌ |
| Ver Reportes | ✅ | ✅ |

## 💡 Notas

- La base de datos se crea automáticamente al iniciar
- Los datos de prueba se insertan en el primer inicio
- Las credenciales se muestran en consola y en la página de login
- El servidor corre en modo debug para desarrollo

---

## 🚀 Despliegue en Render.com

### Paso 1: Preparar repositorio en GitHub

1. **Inicializar Git** (si no lo has hecho):
```powershell
git init
git add .
git commit -m "Initial commit - Sistema de Consejería UPT"
```

2. **Crear repositorio en GitHub:**
   - Ve a https://github.com/new
   - Nombre: `sistema-consejeria-upt` (o el que prefieras)
   - Selecciona **Público** o **Privado**
   - NO inicialices con README (ya tienes uno)
   - Click en **Create repository**

3. **Subir código a GitHub:**
```powershell
git remote add origin https://github.com/TU_USUARIO/sistema-consejeria-upt.git
git branch -M main
git push -u origin main
```

### Paso 2: Desplegar en Render

1. **Crear cuenta en Render:**
   - Ve a https://render.com
   - Click en **Get Started for Free**
   - Regístrate con GitHub (recomendado)

2. **Crear nuevo Web Service:**
   - En Dashboard, click **New +** → **Web Service**
   - Conecta tu repositorio de GitHub
   - Busca `sistema-consejeria-upt` y click **Connect**

3. **Configurar el servicio:**
   - **Name:** `sistema-consejeria-upt` (o el que quieras)
   - **Region:** Oregon (US West) o el más cercano
   - **Branch:** `main`
   - **Root Directory:** (dejar vacío)
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Instance Type:** `Free`

4. **Variables de entorno** (opcional pero recomendado):
   - Click en **Advanced** → **Add Environment Variable**
   - `FLASK_ENV` = `production`
   - `PYTHON_VERSION` = `3.11.0`

5. **Deploy:**
   - Click en **Create Web Service**
   - Espera 3-5 minutos mientras se despliega
   - Verás el progreso en tiempo real

### Paso 3: Acceder a tu aplicación

Una vez desplegado, Render te dará una URL:
```
https://sistema-consejeria-upt.onrender.com
```

¡Tu aplicación estará disponible en internet! 🎉

### 🔄 Actualizaciones automáticas

Cada vez que hagas `git push` a GitHub, Render desplegará automáticamente la nueva versión.

```powershell
# Hacer cambios en el código
git add .
git commit -m "Descripción de cambios"
git push
```

### ⚠️ Consideraciones importantes

1. **Base de datos SQLite:**
   - En Render Free tier, la base de datos se reinicia cada vez que el servicio se duerme
   - Los usuarios y atenciones se recrearán automáticamente (datos de prueba)
   - Para datos persistentes, considera usar PostgreSQL (gratis en Render)

2. **Sleep mode:**
   - El plan Free duerme después de 15 minutos de inactividad
   - Primera carga después de dormir toma 30-60 segundos
   - Planes pagos no tienen este límite

3. **Límites del plan Free:**
   - 750 horas/mes (suficiente para 1 servicio 24/7)
   - 100 GB de ancho de banda/mes
   - Servicio se duerme tras inactividad

### 🔧 Solución de problemas

**Error: "Build failed"**
- Verifica que `requirements.txt` esté en la raíz del repositorio
- Revisa los logs en Render Dashboard

**Error: "Application failed to start"**
- Verifica que el Start Command sea exactamente: `python app.py`
- Revisa que el puerto se obtenga de `os.environ.get('PORT')`

**La app no carga:**
- Espera 1 minuto si estaba dormida
- Revisa los logs en Render Dashboard → Logs

### 📚 Alternativas de despliegue

Si Render no funciona, puedes usar:
- **PythonAnywhere:** https://www.pythonanywhere.com (más fácil, pero más limitado)
- **Railway:** https://railway.app (similar a Render)
- **Fly.io:** https://fly.io (más técnico, pero poderoso)

---

**Desarrollado para Práctica Calificada - Noviembre 2025**

