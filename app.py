"""
Sistema de Registro de Atenciones de Consejería y Tutoría - Versión Web
Flask Application
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
from datetime import datetime
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = 'consejeria_secret_key_2025'

# Configuración de base de datos
DB_NAME = 'consejeria.db'

def get_db_connection():
    """Obtiene conexión a la base de datos"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa la base de datos con tablas y datos de prueba"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Tabla de usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            rol TEXT NOT NULL,
            nombre_completo TEXT NOT NULL,
            fecha_registro TEXT DEFAULT (datetime('now', 'localtime')),
            estado TEXT DEFAULT 'activo'
        )
    ''')
    
    # Tabla de atenciones
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS atenciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            semestre TEXT NOT NULL,
            docente TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            tema TEXT NOT NULL,
            codigo_estudiante TEXT NOT NULL,
            apellidos_estudiante TEXT NOT NULL,
            nombres_estudiante TEXT NOT NULL,
            consulta TEXT NOT NULL,
            atencion TEXT NOT NULL,
            evidencia TEXT,
            fecha_registro TEXT NOT NULL
        )
    ''')
    
    # Insertar usuarios de prueba con correos corporativos
    usuarios = [
        # ADMIN
        ('admin@upt.pe', 'admin', 'admin', 'Administrador del Sistema'),
        
        # DOCENTES
        ('docente@upt.pe', '123', 'docente', 'Dr. Juan Carlos Pérez García'),
        ('atorres@upt.pe', '123', 'docente', 'Mg. Ana María Torres Valverde'),
        ('rmendoza@upt.pe', '123', 'docente', 'Lic. Roberto Mendoza Castillo'),
        ('lquispe@upt.pe', '123', 'docente', 'Dr. Luis Fernando Quispe Mamani'),
        ('cdiaz@upt.pe', '123', 'docente', 'Psic. Carmen Rosa Díaz Flores'),
        
        # ESTUDIANTES (basados en las atenciones registradas)
        ('2021001234@virtual.upt.pe', '123', 'estudiante', 'María Elena González Rodríguez'),
        ('2020045678@virtual.upt.pe', '123', 'estudiante', 'Carlos Alberto Ramírez López'),
        ('2019089012@virtual.upt.pe', '123', 'estudiante', 'Andrea Sofía Silva Paredes'),
        ('2019012345@virtual.upt.pe', '123', 'estudiante', 'Pedro José Vargas Huamán'),
        ('2022034567@virtual.upt.pe', '123', 'estudiante', 'Luis Miguel Flores Mendoza'),
        ('2021056789@virtual.upt.pe', '123', 'estudiante', 'José Antonio Campos Ríos'),
        ('2020012890@virtual.upt.pe', '123', 'estudiante', 'Diana Carolina Rojas Vega'),
        ('2018067834@virtual.upt.pe', '123', 'estudiante', 'Ricardo Manuel Huamán Torres'),
        ('2019045623@virtual.upt.pe', '123', 'estudiante', 'Lucía Fernanda Mendoza Castañeda'),
        ('2021078945@virtual.upt.pe', '123', 'estudiante', 'Valeria Isabel Sánchez Morales'),
        ('2022089456@virtual.upt.pe', '123', 'estudiante', 'Miguel Ángel López Fernández'),
        ('2020034512@virtual.upt.pe', '123', 'estudiante', 'Alejandra Sofía Torres Maldonado')
    ]
    
    for user in usuarios:
        try:
            cursor.execute('''
                INSERT INTO usuarios (username, password, rol, nombre_completo, fecha_registro, estado) 
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user[0], user[1], user[2], user[3], datetime.now().strftime("%d/%m/%Y %H:%M:%S"), 'activo'))
        except sqlite3.IntegrityError:
            pass
    
    # Insertar datos reales de atenciones
    atenciones_reales = [
        ('2025-II', 'Dr. Juan Carlos Pérez García', '21/11/2025', '10:30', 'Consejería en, asuntos relacionados con el plan de estudios.',
         '2021001234', 'González Rodríguez', 'María Elena',
         'Necesito orientación sobre qué cursos llevar en el próximo ciclo académico. Estoy en 6to ciclo y quiero culminar en el tiempo previsto según el plan de estudios.',
         'Se revisó el avance curricular de la estudiante. Actualmente tiene 105 créditos aprobados de 200 requeridos. Se le recomendó matricularse en 5 cursos del 7mo ciclo: Algoritmos Avanzados, Base de Datos II, Redes de Computadoras I, Ingeniería de Software I y Taller de Desarrollo Web. Total: 21 créditos. Se verificó que no tiene prerrequisitos pendientes.',
         'Plan de matrícula firmado - Archivo PM_2025_001.pdf', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Mg. Ana María Torres Valverde', '21/11/2025', '14:00', 'Consejería en, asuntos relacionados con el desarrollo profesional.',
         '2020045678', 'Ramírez López', 'Carlos Alberto',
         'Quisiera saber qué certificaciones o cursos adicionales puedo llevar para mejorar mi perfil profesional en el área de ciberseguridad y análisis de vulnerabilidades.',
         'Se orientó al estudiante sobre certificaciones internacionales relevantes: CompTIA Security+ (nivel intermedio), CEH - Certified Ethical Hacker (avanzado), y CISSP para futuro. Se le recomendó plataformas como Coursera, Udemy, Cybrary y HackTheBox. También se sugirió participar en CTFs (Capture The Flag) para práctica. Se compartió roadmap de aprendizaje.',
         'Lista de recursos y roadmap compartida por correo', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Lic. Roberto Mendoza Castillo', '21/11/2025', '09:00', 'Consejería en, asuntos relacionados con la inserción laboral.',
         '2019089012', 'Silva Paredes', 'Andrea Sofía',
         'Estoy próxima a egresar y necesito ayuda para elaborar mi CV profesional y prepararme para entrevistas laborales en empresas de tecnología.',
         'Se revisó el CV actual de la estudiante y se proporcionaron recomendaciones específicas: usar formato ATS-friendly, destacar proyectos con métricas, incluir stack tecnológico, agregar enlaces a GitHub y LinkedIn. Se practicaron respuestas a preguntas comunes de entrevistas técnicas. Se le compartió plantilla de CV profesional y enlaces a portales de empleo tech (Computrabajo, LinkedIn, BumeranTech).',
         'CV revisado versión 2 - Archivo CV_Silva_v2.pdf', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Dr. Luis Fernando Quispe Mamani', '21/11/2025', '15:30', 'Asuntos Académicos del Proceso de Plan de Tesis o Tesis',
         '2019012345', 'Vargas Huamán', 'Pedro José',
         'Tengo dudas sobre la estructura metodológica de mi proyecto de tesis. No sé si debo usar metodología de investigación aplicada o experimental para mi tema de IA.',
         'Se analizó el tema propuesto: "Sistema de recomendación basado en Machine Learning para plataforma e-commerce". Se determinó que corresponde a investigación aplicada con diseño experimental comparativo. Se explicó estructura: Capítulo I (problema, objetivos, justificación), Capítulo II (marco teórico), Capítulo III (metodología: población, muestra, técnicas), Capítulo IV (resultados), Capítulo V (conclusiones). Se definió cronograma de 6 meses.',
         'Esquema metodológico aprobado - Archivo Metodologia_Vargas_v1.docx', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Psic. Carmen Rosa Díaz Flores', '21/11/2025', '11:00', 'Otros',
         '2022034567', 'Flores Mendoza', 'Luis Miguel',
         'He tenido problemas para concentrarme en los estudios debido a situaciones familiares difíciles. Siento mucha ansiedad antes de los exámenes y necesito apoyo.',
         'Se brindó escucha activa al estudiante en un ambiente de confianza. Se le orientó sobre técnicas de gestión del tiempo (Pomodoro), manejo del estrés (respiración diafragmática, mindfulness) y organización académica. Se le derivó al servicio de psicología de la universidad para acompañamiento especializado. Se programó seguimiento en 2 semanas para evaluar avances.',
         'Ficha de derivación a psicología - Código DER_2025_045', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-I', 'Dr. Juan Carlos Pérez García', '21/11/2025', '16:00', 'Consejería en, asuntos relacionados con el plan de estudios.',
         '2021056789', 'Campos Ríos', 'José Antonio',
         'Deseo realizar convalidación de cursos que llevé en otra universidad. ¿Cuál es el procedimiento y qué requisitos necesito?',
         'Se explicó el proceso de convalidación según reglamento académico. Requisitos: solicitud formal, sílabos de cursos anteriores, certificados de notas, resolución de traslado. Se le indicó que puede convalidar hasta 50% de créditos. Se revisó su malla curricular anterior (60 créditos aprobados) y se identificaron 8 cursos convalidables. Plazo: 30 días hábiles.',
         'Checklist de documentos para convalidación', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-I', 'Mg. Ana María Torres Valverde', '21/11/2025', '10:00', 'Consejería en, asuntos relacionados con el desarrollo profesional.',
         '2020012890', 'Rojas Vega', 'Diana Carolina',
         'Me gustaría participar en proyectos de investigación o desarrollo. ¿Cómo puedo involucrarme y qué beneficios tendría para mi carrera?',
         'Se presentaron las líneas de investigación activas del departamento: IA aplicada, IoT, Ciberseguridad, Blockchain, Big Data. Se explicó el proceso para unirse como asistente de investigación. Beneficios: experiencia práctica, publicaciones científicas, networking, posible financiamiento. Se le conectó con el proyecto "Sistema IoT para agricultura inteligente" que busca colaboradores. Próxima reunión programada.',
         'Contacto del líder de proyecto compartido', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-I', 'Lic. Roberto Mendoza Castillo', '22/11/2025', '14:30', 'Consejería en, asuntos relacionados con la inserción laboral.',
         '2018067834', 'Huamán Torres', 'Ricardo Manuel',
         'Tengo una oferta laboral pero no sé si aceptarla o terminar primero mi carrera. La empresa requiere dedicación full-time.',
         'Se analizó la situación del estudiante: le faltan 3 ciclos (45 créditos). Se evaluaron pros y contras. Recomendación: negociar con empresa trabajo part-time o remoto con horario flexible para continuar estudios. Se discutieron alternativas: estudios nocturnos, modalidad virtual. Se enfatizó importancia de culminar título profesional. Se ofreció carta de recomendación si decide continuar estudios.',
         'Análisis de decisión career - Documento compartido', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-I', 'Dr. Luis Fernando Quispe Mamani', '22/11/2025', '11:00', 'Asuntos Académicos del Proceso de Plan de Tesis o Tesis',
         '2019045623', 'Mendoza Castañeda', 'Lucía Fernanda',
         'Mi asesor de tesis no responde mis correos y ya llevo 2 meses sin avanzar. No sé qué hacer para continuar.',
         'Se tomó nota de la situación. Se coordinó reunión con el director de escuela para reasignación de asesor. Mientras tanto, se le brindó retroalimentación sobre su avance actual del Capítulo II. Se le asignó temporalmente co-asesor para no perder tiempo. Se estableció cronograma de reuniones quincenales. Se le recordaron los canales oficiales de atención y el reglamento de asesoría.',
         'Solicitud de cambio de asesor - Trámite iniciado', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-I', 'Psic. Carmen Rosa Díaz Flores', '23/11/2025', '15:00', 'Otros',
         '2021078945', 'Sánchez Morales', 'Valeria Isabel',
         'He sufrido acoso por parte de un compañero de clase. Me siento incómoda y está afectando mi rendimiento académico.',
         'Se tomó muy en serio la denuncia. Se activó protocolo de atención de casos de acoso. Se brindó soporte emocional inmediato y se garantizó confidencialidad. Se derivó el caso al Comité de Convivencia Universitaria. Se le informó sobre sus derechos y mecanismos de protección. Se ofreció acompañamiento psicológico continuo. Se programó seguimiento semanal. Se tomaron medidas cautelares.',
         'Reporte formal - Caso #2025-078 - CONFIDENCIAL', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Dr. Juan Carlos Pérez García', '21/11/2025', '09:00', 'Consejería en, asuntos relacionados con el plan de estudios.',
         '2022089456', 'López Fernández', 'Miguel Ángel',
         'Jalé 3 cursos el ciclo pasado y ahora estoy en observación académica. ¿Qué opciones tengo?',
         'Se revisó historial académico: promedio ponderado 11.2, en observación por segunda vez. Se explicaron consecuencias de una tercera observación (separación temporal). Plan de acción: 1) Reducir carga académica a 4 cursos (16 créditos máx.), 2) Priorizar cursos jalados para aprobar, 3) Asesorías gratuitas del CEPRE, 4) Seguimiento quincenal obligatorio, 5) Talleres de técnicas de estudio. Objetivo: promedio mínimo 13.',
         'Plan de mejora académica - Compromiso firmado', datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        
        ('2025-II', 'Mg. Ana María Torres Valverde', '21/11/2025', '11:30', 'Consejería en, asuntos relacionados con el desarrollo profesional.',
         '2020034512', 'Torres Maldonado', 'Alejandra Sofía',
         'Quiero postular a una beca de intercambio internacional pero no sé cómo preparar mi postulación ni qué documentos necesito.',
         'Se explicó el proceso completo de postulación a becas internacionales. Requisitos: promedio mínimo 15, carta de motivación, cartas de recomendación (2), certificado de inglés (TOEFL/IELTS), CV académico, plan de estudios propuesto. Se le orientó sobre programas disponibles: Erasmus+, DAAD (Alemania), Chevening (UK), Fulbright (USA). Se ofreció revisar documentos. Plazo: 3 meses para preparación.',
         'Guía de postulación y timeline - Documento enviado', datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
    ]
    
    for atencion in atenciones_reales:
        try:
            cursor.execute('''
                INSERT INTO atenciones 
                (semestre, docente, fecha, hora, tema, codigo_estudiante, 
                 apellidos_estudiante, nombres_estudiante, consulta, atencion, 
                 evidencia, fecha_registro)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', atencion)
        except:
            pass
    
    conn.commit()
    conn.close()

# Decorador para requerir login
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Decorador para requerir rol docente o admin
def docente_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if session.get('rol') not in ['docente', 'admin']:
            flash('No tienes permisos para acceder a esta página', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Decorador para requerir rol admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if session.get('rol') != 'admin':
            flash('Solo los administradores pueden acceder a esta página', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Página de inicio"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login"""
    if request.method == 'POST':
        username = request.form['username'].lower().strip()
        password = request.form['password']
        
        # Validar que sea correo corporativo
        if not (username.endswith('@upt.pe') or username.endswith('@virtual.upt.pe')):
            flash('Debes usar tu correo corporativo (@upt.pe o @virtual.upt.pe)', 'danger')
            return render_template('login.html')
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM usuarios WHERE username = ? AND password = ?', 
                           (username, password)).fetchone()
        conn.close()
        
        if user:
            # Verificar si el usuario está activo
            if user['estado'] == 'inactivo':
                flash('Tu cuenta está desactivada. Contacta al administrador.', 'danger')
                return render_template('login.html')
            
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['rol'] = user['rol']
            session['nombre_completo'] = user['nombre_completo']
            flash(f'Bienvenido/a, {user["nombre_completo"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Correo o contraseña incorrectos', 'danger')
    
    return render_template('login.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    """Página de registro público - Solo para estudiantes"""
    if request.method == 'POST':
        username = request.form['username'].lower().strip()
        password = request.form['password']
        password_confirm = request.form['password_confirm']
        nombre_completo = request.form['nombre_completo'].strip()
        
        # Validar correo corporativo
        if not (username.endswith('@upt.pe') or username.endswith('@virtual.upt.pe')):
            flash('Debes usar tu correo corporativo (@upt.pe o @virtual.upt.pe)', 'danger')
            return render_template('registro.html')
        
        # Validar campos
        if not all([username, password, password_confirm, nombre_completo]):
            flash('Todos los campos son obligatorios', 'danger')
            return render_template('registro.html')
        
        # Validar contraseñas coincidan
        if password != password_confirm:
            flash('Las contraseñas no coinciden', 'danger')
            return render_template('registro.html')
        
        # Validar longitud mínima
        if len(password) < 3:
            flash('La contraseña debe tener al menos 3 caracteres', 'danger')
            return render_template('registro.html')
        
        # Registrar como estudiante por defecto
        conn = get_db_connection()
        try:
            conn.execute('''
                INSERT INTO usuarios (username, password, rol, nombre_completo, fecha_registro, estado) 
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (username, password, 'estudiante', nombre_completo, datetime.now().strftime("%d/%m/%Y %H:%M:%S"), 'activo'))
            conn.commit()
            flash(f'¡Registro exitoso! Ya puedes iniciar sesión', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Este correo ya está registrado', 'danger')
        finally:
            conn.close()
    
    return render_template('registro.html')

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada exitosamente', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Panel principal"""
    conn = get_db_connection()
    
    # Estadísticas generales
    total_atenciones = conn.execute('SELECT COUNT(*) as total FROM atenciones').fetchone()['total']
    
    # Estadísticas por semestre
    stats_semestre = conn.execute('''
        SELECT semestre, COUNT(*) as total 
        FROM atenciones 
        GROUP BY semestre 
        ORDER BY semestre DESC
    ''').fetchall()
    
    # Estadísticas por tema
    stats_tema = conn.execute('''
        SELECT tema, COUNT(*) as total 
        FROM atenciones 
        GROUP BY tema 
        ORDER BY total DESC
        LIMIT 5
    ''').fetchall()
    
    # Últimas atenciones
    ultimas = conn.execute('''
        SELECT * FROM atenciones 
        ORDER BY id DESC 
        LIMIT 5
    ''').fetchall()
    
    # Estadísticas adicionales según rol
    total_usuarios = 0
    total_docentes = 0
    mis_atenciones = 0
    
    rol_usuario = session.get('rol')
    nombre_usuario = session.get('nombre_completo')
    
    if rol_usuario == 'admin':
        total_usuarios = conn.execute('SELECT COUNT(*) as total FROM usuarios').fetchone()['total']
        total_docentes = conn.execute('SELECT COUNT(*) as total FROM usuarios WHERE rol = "docente"').fetchone()['total']
    elif rol_usuario == 'docente':
        mis_atenciones = conn.execute('SELECT COUNT(*) as total FROM atenciones WHERE docente = ?', (nombre_usuario,)).fetchone()['total']
    elif rol_usuario == 'estudiante':
        mis_atenciones = conn.execute('SELECT COUNT(*) as total FROM atenciones WHERE (apellidos_estudiante || ", " || nombres_estudiante) = ?', (nombre_usuario,)).fetchone()['total']
    
    conn.close()
    
    return render_template('dashboard.html', 
                         total_atenciones=total_atenciones,
                         stats_semestre=stats_semestre,
                         stats_tema=stats_tema,
                         ultimas=ultimas,
                         total_usuarios=total_usuarios,
                         total_docentes=total_docentes,
                         mis_atenciones=mis_atenciones)

@app.route('/atenciones')
@login_required
def atenciones():
    """Lista de atenciones - Filtradas según rol"""
    buscar = request.args.get('buscar', '')
    filtro = request.args.get('filtro', 'todas')  # todas, mias
    
    conn = get_db_connection()
    rol_usuario = session.get('rol')
    nombre_usuario = session.get('nombre_completo')
    
    # Admin ve todo
    if rol_usuario == 'admin':
        if buscar:
            atenciones = conn.execute('''
                SELECT * FROM atenciones 
                WHERE codigo_estudiante LIKE ? 
                   OR apellidos_estudiante LIKE ? 
                   OR nombres_estudiante LIKE ?
                ORDER BY id DESC
            ''', (f'%{buscar}%', f'%{buscar}%', f'%{buscar}%')).fetchall()
        else:
            atenciones = conn.execute('SELECT * FROM atenciones ORDER BY id DESC').fetchall()
    
    # Docente ve todas, pero puede filtrar "mis atenciones"
    elif rol_usuario == 'docente':
        if filtro == 'mias':
            if buscar:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE docente = ? AND (
                        codigo_estudiante LIKE ? 
                        OR apellidos_estudiante LIKE ? 
                        OR nombres_estudiante LIKE ?
                    )
                    ORDER BY id DESC
                ''', (nombre_usuario, f'%{buscar}%', f'%{buscar}%', f'%{buscar}%')).fetchall()
            else:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE docente = ?
                    ORDER BY id DESC
                ''', (nombre_usuario,)).fetchall()
        else:
            if buscar:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE codigo_estudiante LIKE ? 
                       OR apellidos_estudiante LIKE ? 
                       OR nombres_estudiante LIKE ?
                    ORDER BY id DESC
                ''', (f'%{buscar}%', f'%{buscar}%', f'%{buscar}%')).fetchall()
            else:
                atenciones = conn.execute('SELECT * FROM atenciones ORDER BY id DESC').fetchall()
    
    # Estudiante ve todas, pero puede filtrar "mis atenciones"
    else:  # estudiante
        if filtro == 'mias':
            if buscar:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE (apellidos_estudiante || ', ' || nombres_estudiante) = ? AND (
                        codigo_estudiante LIKE ? 
                        OR apellidos_estudiante LIKE ? 
                        OR nombres_estudiante LIKE ?
                    )
                    ORDER BY id DESC
                ''', (nombre_usuario, f'%{buscar}%', f'%{buscar}%', f'%{buscar}%')).fetchall()
            else:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE (apellidos_estudiante || ', ' || nombres_estudiante) = ?
                    ORDER BY id DESC
                ''', (nombre_usuario,)).fetchall()
        else:
            if buscar:
                atenciones = conn.execute('''
                    SELECT * FROM atenciones 
                    WHERE codigo_estudiante LIKE ? 
                       OR apellidos_estudiante LIKE ? 
                       OR nombres_estudiante LIKE ?
                    ORDER BY id DESC
                ''', (f'%{buscar}%', f'%{buscar}%', f'%{buscar}%')).fetchall()
            else:
                atenciones = conn.execute('SELECT * FROM atenciones ORDER BY id DESC').fetchall()
    
    conn.close()
    
    return render_template('atenciones.html', atenciones=atenciones, buscar=buscar, filtro=filtro)

@app.route('/atencion/<int:id>')
@login_required
def ver_atencion(id):
    """Ver detalle de atención"""
    conn = get_db_connection()
    atencion = conn.execute('SELECT * FROM atenciones WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    if not atencion:
        flash('Atención no encontrada', 'danger')
        return redirect(url_for('atenciones'))
    
    return render_template('ver_atencion.html', atencion=atencion)

@app.route('/nueva-atencion', methods=['GET', 'POST'])
@login_required
def nueva_atencion():
    """Crear nueva atención"""
    if request.method == 'POST':
        # Obtener datos del formulario
        semestre = request.form['semestre']
        docente = request.form['docente']
        fecha = request.form['fecha']
        hora = request.form['hora']
        tema = request.form['tema']
        codigo_estudiante = request.form['codigo_estudiante']
        apellidos_estudiante = request.form['apellidos_estudiante']
        nombres_estudiante = request.form['nombres_estudiante']
        consulta = request.form['consulta']
        atencion = request.form['atencion']
        evidencia = request.form.get('evidencia', '')
        
        # Validar campos obligatorios
        if not all([semestre, docente, tema, codigo_estudiante, 
                   apellidos_estudiante, nombres_estudiante, consulta, atencion]):
            flash('Todos los campos son obligatorios excepto evidencia', 'danger')
            return redirect(url_for('nueva_atencion'))
        
        # Usar fecha y hora actuales automáticamente (ignorar input del usuario)
        fecha_obj = datetime.now()
        fecha = fecha_obj.strftime('%d/%m/%Y')
        hora = fecha_obj.strftime('%H:%M')
        
        # Validar código de estudiante (formato correcto)
        if not codigo_estudiante.isdigit() or len(codigo_estudiante) != 10:
            flash('El código de estudiante debe tener 10 dígitos numéricos', 'danger')
            return redirect(url_for('nueva_atencion'))
        
        # Guardar en base de datos
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO atenciones 
            (semestre, docente, fecha, hora, tema, codigo_estudiante, 
             apellidos_estudiante, nombres_estudiante, consulta, atencion, 
             evidencia, fecha_registro)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (semestre, docente, fecha, hora, tema, codigo_estudiante,
              apellidos_estudiante, nombres_estudiante, consulta, atencion,
              evidencia, datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
        conn.commit()
        conn.close()
        
        flash('Atención registrada exitosamente', 'success')
        return redirect(url_for('atenciones'))
    
    # Temas disponibles según la práctica
    temas = [
        "Consejería en, asuntos relacionados con el plan de estudios.",
        "Consejería en, asuntos relacionados con el desarrollo profesional.",
        "Consejería en, asuntos relacionados con la inserción laboral.",
        "Asuntos Académicos del Proceso de Plan de Tesis o Tesis",
        "Otros"
    ]
    
    # Semestres de 2025
    semestres = ["2025-I", "2025-II"]
    
    # Obtener lista de docentes
    conn = get_db_connection()
    docentes = conn.execute('SELECT nombre_completo FROM usuarios WHERE rol = "docente" ORDER BY nombre_completo').fetchall()
    conn.close()
    
    return render_template('nueva_atencion.html', 
                         temas=temas,
                         semestres=semestres,
                         docentes=docentes,
                         fecha_actual=datetime.now().strftime("%Y-%m-%d"),
                         hora_actual=datetime.now().strftime("%H:%M"))

@app.route('/editar-atencion/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_atencion(id):
    """Editar atención existente - Con control de permisos por rol"""
    conn = get_db_connection()
    
    # Verificar permisos antes de editar
    atencion_actual = conn.execute('SELECT * FROM atenciones WHERE id = ?', (id,)).fetchone()
    
    if not atencion_actual:
        conn.close()
        flash('Atención no encontrada', 'danger')
        return redirect(url_for('atenciones'))
    
    # Control de permisos según rol
    rol_usuario = session.get('rol')
    nombre_usuario = session.get('nombre_completo')
    
    if rol_usuario == 'estudiante':
        # Estudiante solo puede editar si él/ella creó la atención
        # Verificamos si el estudiante de la atención coincide con el usuario
        estudiante_completo = f"{atencion_actual['apellidos_estudiante']}, {atencion_actual['nombres_estudiante']}"
        if nombre_usuario != estudiante_completo and atencion_actual['codigo_estudiante'] != session.get('username').split('@')[0]:
            flash('Solo puedes editar tus propias atenciones', 'danger')
            conn.close()
            return redirect(url_for('ver_atencion', id=id))
    
    elif rol_usuario == 'docente':
        # Docente solo puede editar atenciones donde él es el responsable
        if atencion_actual['docente'] != nombre_usuario:
            flash('Solo puedes editar atenciones donde tú eres el docente responsable', 'danger')
            conn.close()
            return redirect(url_for('ver_atencion', id=id))
    
    # Admin puede editar todo, no necesita validación
    
    if request.method == 'POST':
        # Obtener datos del formulario
        semestre = request.form['semestre']
        docente = request.form['docente']
        fecha = request.form['fecha']
        hora = request.form['hora']
        tema = request.form['tema']
        codigo_estudiante = request.form['codigo_estudiante']
        apellidos_estudiante = request.form['apellidos_estudiante']
        nombres_estudiante = request.form['nombres_estudiante']
        consulta = request.form['consulta']
        atencion = request.form['atencion']
        evidencia = request.form.get('evidencia', '')
        
        # Validar campos obligatorios
        if not all([semestre, docente, tema, codigo_estudiante, 
                   apellidos_estudiante, nombres_estudiante, consulta, atencion]):
            flash('Todos los campos son obligatorios excepto evidencia', 'danger')
            return redirect(url_for('editar_atencion', id=id))
        
        # Mantener fecha y hora originales (no se pueden modificar)
        fecha = atencion_actual['fecha']
        hora = atencion_actual['hora']
        
        # Validar código de estudiante
        if not codigo_estudiante.isdigit() or len(codigo_estudiante) != 10:
            flash('El código de estudiante debe tener 10 dígitos numéricos', 'danger')
            return redirect(url_for('editar_atencion', id=id))
        
        # Actualizar en base de datos
        conn.execute('''
            UPDATE atenciones 
            SET semestre=?, docente=?, fecha=?, hora=?, tema=?, codigo_estudiante=?, 
                apellidos_estudiante=?, nombres_estudiante=?, consulta=?, atencion=?, evidencia=?
            WHERE id=?
        ''', (semestre, docente, fecha, hora, tema, codigo_estudiante,
              apellidos_estudiante, nombres_estudiante, consulta, atencion, evidencia, id))
        conn.commit()
        conn.close()
        
        flash('Atención actualizada exitosamente', 'success')
        return redirect(url_for('ver_atencion', id=id))
    
    # GET: Mostrar formulario con datos actuales
    atencion = conn.execute('SELECT * FROM atenciones WHERE id = ?', (id,)).fetchone()
    
    if not atencion:
        conn.close()
        flash('Atención no encontrada', 'danger')
        return redirect(url_for('atenciones'))
    
    # Temas disponibles
    temas = [
        "Consejería en, asuntos relacionados con el plan de estudios.",
        "Consejería en, asuntos relacionados con el desarrollo profesional.",
        "Consejería en, asuntos relacionados con la inserción laboral.",
        "Asuntos Académicos del Proceso de Plan de Tesis o Tesis",
        "Otros"
    ]
    
    # Semestres de 2025
    semestres = ["2025-I", "2025-II"]
    
    # Obtener lista de docentes
    docentes = conn.execute('SELECT nombre_completo FROM usuarios WHERE rol = "docente" ORDER BY nombre_completo').fetchall()
    conn.close()
    
    # Convertir fecha de DD/MM/YYYY a YYYY-MM-DD para el input
    try:
        fecha_obj = datetime.strptime(atencion['fecha'], '%d/%m/%Y')
        fecha_input = fecha_obj.strftime('%Y-%m-%d')
    except:
        fecha_input = datetime.now().strftime('%Y-%m-%d')
    
    return render_template('editar_atencion.html', 
                         atencion=atencion,
                         fecha_input=fecha_input,
                         temas=temas,
                         semestres=semestres,
                         docentes=docentes)

@app.route('/eliminar-atencion/<int:id>', methods=['POST'])
@docente_required
def eliminar_atencion(id):
    """Eliminar atención - Solo docente responsable o admin"""
    conn = get_db_connection()
    
    # Verificar permisos
    atencion = conn.execute('SELECT * FROM atenciones WHERE id = ?', (id,)).fetchone()
    
    if not atencion:
        conn.close()
        flash('Atención no encontrada', 'danger')
        return redirect(url_for('atenciones'))
    
    rol_usuario = session.get('rol')
    nombre_usuario = session.get('nombre_completo')
    
    # Solo el docente responsable o admin pueden eliminar
    if rol_usuario == 'docente' and atencion['docente'] != nombre_usuario:
        conn.close()
        flash('Solo puedes eliminar atenciones donde tú eres el docente responsable', 'danger')
        return redirect(url_for('ver_atencion', id=id))
    
    conn.execute('DELETE FROM atenciones WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash('Atención eliminada exitosamente', 'success')
    return redirect(url_for('atenciones'))

@app.route('/reportes')
@login_required
def reportes():
    """Página de reportes"""
    conn = get_db_connection()
    
    # Estadísticas por semestre
    stats_semestre = conn.execute('''
        SELECT semestre, COUNT(*) as total 
        FROM atenciones 
        GROUP BY semestre 
        ORDER BY semestre DESC
    ''').fetchall()
    
    # Estadísticas por docente
    stats_docente = conn.execute('''
        SELECT docente, COUNT(*) as total 
        FROM atenciones 
        GROUP BY docente 
        ORDER BY total DESC
    ''').fetchall()
    
    # Estadísticas por tema
    stats_tema = conn.execute('''
        SELECT tema, COUNT(*) as total 
        FROM atenciones 
        GROUP BY tema 
        ORDER BY total DESC
    ''').fetchall()
    
    total_atenciones = conn.execute('SELECT COUNT(*) as total FROM atenciones').fetchone()['total']
    
    conn.close()
    
    return render_template('reportes.html',
                         stats_semestre=stats_semestre,
                         stats_docente=stats_docente,
                         stats_tema=stats_tema,
                         total_atenciones=total_atenciones)

# ============ GESTIÓN DE USUARIOS (SOLO ADMIN) ============

@app.route('/usuarios')
@admin_required
def usuarios():
    """Lista de usuarios (solo admin)"""
    conn = get_db_connection()
    usuarios = conn.execute('''
        SELECT id, username, nombre_completo, rol, fecha_registro, estado 
        FROM usuarios 
        ORDER BY fecha_registro DESC
    ''').fetchall()
    conn.close()
    
    return render_template('usuarios.html', usuarios=usuarios)

@app.route('/nuevo-usuario', methods=['GET', 'POST'])
@admin_required
def nuevo_usuario():
    """Crear nuevo usuario (solo admin)"""
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        rol = request.form['rol']
        nombre_completo = request.form['nombre_completo'].strip()
        
        # Validar correo corporativo
        if not (username.endswith('@upt.pe') or username.endswith('@virtual.upt.pe')):
            flash('Debes usar un correo corporativo (@upt.pe o @virtual.upt.pe)', 'danger')
            return redirect(url_for('nuevo_usuario'))
        
        # Validar campos
        if not all([username, password, rol, nombre_completo]):
            flash('Todos los campos son obligatorios', 'danger')
            return redirect(url_for('nuevo_usuario'))
        
        # Validar contraseña mínima
        if len(password) < 3:
            flash('La contraseña debe tener al menos 3 caracteres', 'danger')
            return redirect(url_for('nuevo_usuario'))
        
        conn = get_db_connection()
        try:
            conn.execute('''
                INSERT INTO usuarios (username, password, rol, nombre_completo, fecha_registro, estado) 
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (username, password, rol, nombre_completo, datetime.now().strftime("%d/%m/%Y %H:%M:%S"), 'activo'))
            conn.commit()
            flash(f'Usuario {nombre_completo} creado exitosamente', 'success')
            return redirect(url_for('usuarios'))
        except sqlite3.IntegrityError:
            flash('Este correo ya está registrado', 'danger')
        finally:
            conn.close()
    
    return render_template('nuevo_usuario.html')

@app.route('/editar-usuario/<int:id>', methods=['GET', 'POST'])
@admin_required
def editar_usuario(id):
    """Editar usuario existente (solo admin)"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        password = request.form['password']
        rol = request.form['rol']
        nombre_completo = request.form['nombre_completo'].strip()
        estado = request.form['estado']
        
        # Validar campos
        if not all([rol, nombre_completo, estado]):
            flash('Todos los campos son obligatorios', 'danger')
            return redirect(url_for('editar_usuario', id=id))
        
        # Actualizar usuario
        if password:  # Solo actualizar password si se proporciona uno nuevo
            conn.execute('''
                UPDATE usuarios 
                SET password=?, rol=?, nombre_completo=?, estado=?
                WHERE id=?
            ''', (password, rol, nombre_completo, estado, id))
        else:
            conn.execute('''
                UPDATE usuarios 
                SET rol=?, nombre_completo=?, estado=?
                WHERE id=?
            ''', (rol, nombre_completo, estado, id))
        
        conn.commit()
        conn.close()
        
        flash('Usuario actualizado exitosamente', 'success')
        return redirect(url_for('usuarios'))
    
    # GET: Mostrar formulario
    usuario = conn.execute('SELECT * FROM usuarios WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    if not usuario:
        flash('Usuario no encontrado', 'danger')
        return redirect(url_for('usuarios'))
    
    return render_template('editar_usuario.html', usuario=usuario)

@app.route('/eliminar-usuario/<int:id>', methods=['POST'])
@admin_required
def eliminar_usuario(id):
    """Eliminar usuario (solo admin)"""
    # No permitir eliminar el propio usuario admin
    if id == session.get('user_id'):
        flash('No puedes eliminar tu propio usuario', 'danger')
        return redirect(url_for('usuarios'))
    
    conn = get_db_connection()
    conn.execute('DELETE FROM usuarios WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash('Usuario eliminado exitosamente', 'success')
    return redirect(url_for('usuarios'))

@app.route('/cambiar-estado-usuario/<int:id>', methods=['POST'])
@admin_required
def cambiar_estado_usuario(id):
    """Activar/Desactivar usuario (solo admin)"""
    conn = get_db_connection()
    usuario = conn.execute('SELECT estado FROM usuarios WHERE id = ?', (id,)).fetchone()
    
    if usuario:
        nuevo_estado = 'inactivo' if usuario['estado'] == 'activo' else 'activo'
        conn.execute('UPDATE usuarios SET estado = ? WHERE id = ?', (nuevo_estado, id))
        conn.commit()
        flash(f'Usuario {nuevo_estado}', 'success')
    
    conn.close()
    return redirect(url_for('usuarios'))

if __name__ == '__main__':
    # Inicializar base de datos con datos de prueba
    if not os.path.exists(DB_NAME):
        init_db()
    else:
        # Verificar si hay usuarios, si no, inicializar
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM usuarios')
        if cursor.fetchone()[0] == 0:
            conn.close()
            init_db()
        else:
            conn.close()
    
    print("\n" + "="*70)
    print("🌐 SISTEMA DE CONSEJERÍA Y TUTORÍA - VERSIÓN WEB")
    print("="*70)
    print("\n📊 Base de datos: consejeria.db")
    print("👥 Usuarios creados: 18 (5 docentes, 12 estudiantes, 1 admin)")
    print("📝 Atenciones de ejemplo: 12 registros")
    print("\n📋 CREDENCIALES DE ACCESO (Correos Corporativos):")
    print("\n   🔵 DOCENTES (cualquiera):")
    print("   • docente@upt.pe / 123")
    print("   • atorres@upt.pe / 123")
    print("   • rmendoza@upt.pe / 123")
    print("   • lquispe@upt.pe / 123")
    print("   • cdiaz@upt.pe / 123")
    print("\n   🟢 ESTUDIANTES (cualquiera):")
    print("   • 2021001234@virtual.upt.pe / 123")
    print("   • 2020045678@virtual.upt.pe / 123")
    print("   • 2019089012@virtual.upt.pe / 123")
    print("   (y 9 estudiantes más...)")
    print("\n   🔴 ADMIN:")
    print("   • admin@upt.pe / admin")
    print("\n" + "="*70)
    print("🚀 Servidor iniciado")
    print("💡 Usa correos @upt.pe o @virtual.upt.pe para acceder")
    print("📌 Todos los estudiantes de las atenciones ya tienen cuentas creadas")
    print("="*70 + "\n")
    
    # Configuración para despliegue en Render
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
