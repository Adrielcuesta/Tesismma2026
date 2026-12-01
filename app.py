# app.py
"""MVP web del analizador de riesgos.

Modo normal:  python app.py            -> http://127.0.0.1:8080  (analiza una oferta con el perfil de recuperación elegido)
Modo demo:    python app.py --demo     -> http://127.0.0.1:8080/demo  (muestra resultados ya guardados en datos/Resultados; no llama a ningún modelo,
              no descarga el modelo de embeddings y deshabilita /analyze). También con la variable de entorno MVP_DEMO=1 (por ejemplo, con gunicorn)."""
import os
import re
import sys
import glob
import json
import logging
import tempfile
import traceback
import datetime
from flask import Flask, render_template_string, send_file, url_for, redirect, flash, request, abort
from werkzeug.utils import secure_filename
from pydantic import ValidationError

# --- Configuración de Rutas y Módulos ---
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

try:
    from scripts.main import run_analysis, AnalisisError
    from scripts import config, recuperar, dashboard_generator
    from scripts.descargar_modelo import descargar_modelo
except ImportError as e:
    logging.basicConfig(level=logging.ERROR)
    logging.error(f"Error crítico al importar módulos necesarios: {e}")
    run_analysis, AnalisisError, config, descargar_modelo, recuperar, dashboard_generator = None, Exception, None, None, None, None

# Modo demo: solo lectura de resultados guardados (sin modelos ni red)
MODO_DEMO = "--demo" in sys.argv or os.environ.get("MVP_DEMO", "").strip().lower() in ("1", "true", "yes")

# --- Creación y Configuración de la App Flask ---
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', os.urandom(24))

if descargar_modelo and config and not MODO_DEMO:
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(name)s - %(message)s')
    logger_startup = logging.getLogger(__name__)

    logger_startup.info("--- Verificando existencia de modelo de embeddings local ---")
    if not os.path.exists(config.LOCAL_EMBEDDING_MODEL_PATH):
        logger_startup.warning(f"Modelo no encontrado en '{config.LOCAL_EMBEDDING_MODEL_PATH}'.")
        logger_startup.info("Iniciando descarga automática del modelo. Esto puede tardar unos minutos...")
        try:
            descargar_modelo()
            logger_startup.info("✅ Descarga del modelo completada exitosamente.")
        except Exception as e:
            logger_startup.error(f"❌ FALLO CRÍTICO: No se pudo descargar el modelo de embedding. La aplicación no podrá funcionar. Error: {e}")
    else:
        logger_startup.info(f"✅ Modelo ya existe en '{config.LOCAL_EMBEDDING_MODEL_PATH}'. No se necesita descarga.")

ALLOWED_EXTENSIONS = {'pdf', 'docx'}

# --- LÍMITES DE TAMAÑO DE ARCHIVOS ---
MAX_KB_FILES = 4 * 1024 * 1024 # 4 MB por archivo de KB
MAX_TOTAL_KB_UPLOAD_MB = 8 * 1024 * 1024 # 8 MB total para KB
MAX_PROJECT_FILE_SIZE_MB = 2 * 1024 * 1024 # 2 MB para el archivo de proyecto
app.config['MAX_CONTENT_LENGTH'] = int(os.environ.get('MAX_CONTENT_LENGTH', MAX_TOTAL_KB_UPLOAD_MB + MAX_PROJECT_FILE_SIZE_MB))

FOOTER_INFO = getattr(config, 'INFO_TESIS', {})
CURRENT_YEAR = datetime.datetime.now().year

if not app.debug:
    gunicorn_logger = logging.getLogger('gunicorn.error')
    app.logger.handlers.extend(gunicorn_logger.handlers)
    app.logger.setLevel(logging.INFO)
else:
    app.logger.setLevel(logging.INFO)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def clear_directory(directory_path):
    if not os.path.isdir(directory_path): return
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
        except Exception as e:
            app.logger.error(f'Error al eliminar {file_path}. Razón: {e}')

HOME_PAGE_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análisis de Riesgos - Tesis Adriel Cuesta</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background-color: #f0f2f5; color: #333; display: flex; flex-direction: column; align-items: center; min-height: 95vh; }
        .main-container { background-color: #ffffff; padding: 30px 40px; border-radius: 12px; box-shadow: 0 6px 20px rgba(0,0,0,0.1); width: 100%; max-width: 1000px; text-align: left; margin-bottom: auto; }
        .abstract-banner-container { width: 100%; height: 100px; margin-bottom: 25px; background-image: url("{{ url_for('static', filename='images/header_banner_abstract.png') }}"); background-size: cover; background-position: center; border-radius: 6px; background-color: #f0f0f0; }
        .header-content { text-align: center; margin-bottom: 30px; }
        .title-with-logo { display: flex; align-items: center; justify-content: center; gap: 10px; margin-bottom: 8px; }
        .title-with-logo img.logo-inline { height: 37px; width: auto; }
        .header-content h1 { color: #1a2533; font-size: 1.7em; margin: 0; font-weight: 600; }
        .header-content h2 { color: #2c3e50; font-size: 1.3em; margin-top: 8px; margin-bottom: 5px; font-weight: 500; }
        .header-content h3 { color: #4a5568; font-size: 1.1em; margin-bottom: 10px; font-weight: 400; }
        .header-content h4.app-subtitle { color: #555; font-size: 1.0em; font-weight: bold; font-style: italic; margin-top: 2px; margin-bottom: 15px; }
        .header-content p.student-name { color: #333; font-size: 1.1em; font-weight: bold; margin-top: 15px; }
        .upload-sections-container { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin-bottom: 20px; }
        .config-section-container { grid-column: 1 / -1; }
        .form-section { padding: 20px; border: 1px solid #e0e0e0; border-radius: 8px; background-color: #f8f9fa; }
        .form-section h4 { margin-top: 0; color: #212529; font-size: 1.2em; border-bottom: 1px solid #e9ecef; padding-bottom: 8px; margin-bottom: 15px; }
        .form-section h4 .emoji { margin-right: 8px; font-size: 1.1em; }
        label { display: block; margin-bottom: 8px; font-weight: 600; font-size: 0.95em; color: #343a40;}
        .checkbox-container div { margin-bottom: 10px; }
        input[type="file"], select { width: 100%; box-sizing: border-box; margin-top: 5px; margin-bottom:10px; padding: 8px; border: 1px solid #ccc; border-radius: 4px; }
        input[type="checkbox"] { vertical-align: middle; margin-bottom:0; margin-right:3px;}
        input[type="file"]:disabled { background-color: #e9ecef; cursor: not-allowed; }
        .checkbox-label { display: inline !important; font-weight: normal !important; font-size:0.9em !important; vertical-align:middle; color: #495057;}
        .button-container { text-align: center; margin-top: 30px; }
        .button { display: inline-block; background-color: #007bff; color: white; padding: 14px 35px; border: none; border-radius: 5px; cursor: pointer; font-size: 1.1em; text-decoration: none; transition: background-color 0.3s ease; font-weight: 500; }
        .button:hover { background-color: #0056b3; }
        .button-disabled { background-color: #cccccc; cursor: not-allowed; }
        .loader { border: 5px solid #f3f3f3; border-top: 5px solid #3498db; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin: 30px auto 0 auto; display: none; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .flash-messages { list-style-type: none; padding: 0; margin: 20px 0; }
        .flash-messages li { padding: 12px 15px; margin-bottom: 10px; border-radius: 5px; font-size: 0.95em;}
        .flash-messages .error { background-color: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .flash-messages .info { background-color: #d1ecf1; color: #0c5460; border: 1px solid #bee5eb; }
        .flash-messages .success { background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .footer { width: 100%; text-align: center; padding: 25px 0; font-size: 0.9em; color: #6c757d; margin-top:40px; border-top: 1px solid #dee2e6; }
        .footer p { margin: 5px 0; }
        .footer img.logo-itba-footer { max-height: 45px; margin-bottom: 10px; opacity: 0.9; }
        .footer a { color: #007bff; text-decoration: none; }
        .footer a:hover { text-decoration: underline; }
        @media (max-width: 768px) { .upload-sections-container { grid-template-columns: 1fr; } .main-container { padding: 20px; } .header-content h1 { font-size: 1.5em; } .title-with-logo img.logo-inline { height: 28px; } .abstract-banner-container { height: 180px; } }
    </style>
</head>
<body>
    <div class="main-container">
        <div class="abstract-banner-container"></div>
        <div class="header-content">
            <div class="title-with-logo">
                <img src="{{ url_for('static', filename='images/logo-itba.png') }}" alt="Logo RAG" class="logo-inline">
                <h1>TESIS FIN DE MAESTRÍA</h1>
            </div>
            <h2>Innovación en entornos empresariales</h2>
            <h3>Sistemas RAG para la Optimización de la Gestión de Proyectos y Análisis Estratégico.</h3>
            <h4 class="app-subtitle">ANALIZADOR DE RIESGOS CON IA.</h4>
            <p class="student-name">Alumno: Adriel J. Cuesta</p>
        </div>
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                <ul class="flash-messages">
                {% for category, message in messages %}
                    <li class="{{ category }}">{{ message }}</li>
                {% endfor %}
                </ul>
            {% endif %}
        {% endwith %}
        <form id="analysisForm" action="{{ url_for('analyze_route') }}" method="post" enctype="multipart/form-data">
            <div class="config-section-container">
                <div class="form-section">
                    <h4><span class="emoji">⚙️</span>Configuración del Análisis</h4>
                    <label for="llm_model_input">Seleccionar Modelo de Lenguaje (LLM):</label>
                    <select id="llm_model_input" name="llm_model">
                        {% for model_id, model_info in llm_models.items() %}
                            <option value="{{ model_id }}">{{ model_info.display_name }}</option>
                        {% endfor %}
                    </select>
                </div>
            </div>
            <div class="upload-sections-container">
                <div class="form-section">
                    <h4><span class="emoji">📚</span>Base de Conocimiento</h4>
                    <div class="checkbox-container">
                        <input type="checkbox" id="use_default_kb_input" name="use_default_kb" value="yes" checked>
                        <label for="use_default_kb_input" class="checkbox-label">Usar Base de Conocimiento por defecto.</label>
                    </div>
                    <label for="kb_files_input" style="margin-top:10px;">Subir PDF o DOCX para nueva Base de Conocimiento:</label>
                    <input type="file" id="kb_files_input" name="kb_files" multiple accept=".pdf,.docx">
                </div>
                <div class="form-section">
                    <h4><span class="emoji">📄</span>Proyecto a Analizar</h4>
                    <div class="checkbox-container">
                        <input type="checkbox" id="use_existing_project_file_input" name="use_existing_project_file" value="yes" checked>
                        <label for="use_existing_project_file_input" class="checkbox-label">Utilizar documento previamente cargado.</label>
                    </div>
                    <label for="project_file_input" style="margin-top:10px;">Subir PDF o DOCX del Proyecto a Analizar:</label>
                    <input type="file" id="project_file_input" name="project_file" accept=".pdf,.docx">
                </div>
            </div>
            <div class="button-container">
                <button type="submit" id="analyzeButton" class="button">Iniciar Análisis</button>
                <p><a href="{{ url_for('demo_route') }}">Ver resultados ya guardados (modo demo, sin llamar a ningún modelo)</a></p>
            </div>
        </form>
        <div id="loader" class="loader"></div>
    </div>
    <div class="footer">
        <img src="{{ url_for('static', filename='images/itba.png') }}" alt="Logo ITBA" class="logo-itba-footer">
        <p>{{ footer_info.institucion_line1 }} - {{ footer_info.institucion_line2 }}</p>
        <p><a href="{{ footer_info.github_repo_url }}" target="_blank">Ver Repositorio en GitHub</a></p>
        <p>&copy; {{ CURRENT_YEAR }} Adriel J. Cuesta. Todos los derechos reservados.</p>
    </div>
    <script>
        const useDefaultKbCheckbox = document.getElementById('use_default_kb_input');
        const kbFilesInput = document.getElementById('kb_files_input');
        const useExistingProjectCheckbox = document.getElementById('use_existing_project_file_input');
        const projectFileInput = document.getElementById('project_file_input');
        function toggleKbFileInput() { kbFilesInput.disabled = useDefaultKbCheckbox.checked; if (useDefaultKbCheckbox.checked) kbFilesInput.value = null; }
        function toggleProjectFileInput() { projectFileInput.disabled = useExistingProjectCheckbox.checked; if (useExistingProjectCheckbox.checked) projectFileInput.value = null; }
        toggleKbFileInput();
        useDefaultKbCheckbox.addEventListener('change', toggleKbFileInput);
        toggleProjectFileInput();
        useExistingProjectCheckbox.addEventListener('change', toggleProjectFileInput);
        document.getElementById('analysisForm').addEventListener('submit', function(event) {
            document.getElementById('loader').style.display = 'block';
            const analyzeBtn = document.getElementById('analyzeButton');
            analyzeBtn.disabled = true;
            analyzeBtn.classList.add('button-disabled');
            analyzeBtn.innerText = 'Procesando...';
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    app.logger.info("Acceso a la ruta de inicio ('/').")
    if MODO_DEMO:
        return redirect(url_for('demo_route'))
    if run_analysis is None or config is None:
        flash("Error crítico: La aplicación no está configurada correctamente. Revise los logs del servidor.", "error")

    # El MVP ofrece gpt-oss-120b (DeepInfra, por defecto) y el modelo local; el resto de LLM_MODELS queda fuera de la interfaz
    llm_models_for_template = {m: config.LLM_MODELS[m] for m in config.MODELOS_APP if m in config.LLM_MODELS} if config else {}
    return render_template_string(HOME_PAGE_HTML, footer_info=FOOTER_INFO, llm_models=llm_models_for_template, CURRENT_YEAR=CURRENT_YEAR)

@app.route('/analyze', methods=['POST'])
def analyze_route():
    app.logger.info("Solicitud POST a /analyze recibida.")

    if MODO_DEMO:
        flash("Modo demo: el análisis está deshabilitado; se muestran resultados ya guardados.", "info")
        return redirect(url_for('demo_route'))
    if run_analysis is None or config is None:
        flash("Error del servidor: La función de análisis o configuración no está cargada.", "error")
        return redirect(url_for('home'))

    selected_llm_model_id = request.form.get('llm_model')
    use_default_kb_checkbox = request.form.get('use_default_kb') == 'yes'
    use_existing_project_file_checkbox = request.form.get('use_existing_project_file') == 'yes'
    kb_files_uploaded = request.files.getlist('kb_files')
    project_file_uploaded = request.files.get('project_file')

    directorio_kb = None  # None = Base de Conocimiento por defecto
    directorio_proyecto = None  # None = datos/ProyectoAnalizar (el proyecto por defecto)

    # --- Validación de tamaño para archivos de la Base de Conocimiento ---
    if not use_default_kb_checkbox:
        total_kb_size = 0
        actual_kb_files_to_save = []
        for file in kb_files_uploaded:
            if file and file.filename != '' and allowed_file(file.filename):
                file.seek(0, os.SEEK_END) # Mover el puntero al final
                file_size = file.tell()   # Obtener el tamaño en bytes
                file.seek(0)              # Volver al inicio para lectura
                if file_size > MAX_KB_FILES:
                    flash(f"El archivo '{file.filename}' excede el límite de tamaño ({MAX_KB_FILES / (1024 * 1024):.0f} MB).", "error")
                    return redirect(url_for('home'))
                total_kb_size += file_size
                actual_kb_files_to_save.append(file)
        
        if total_kb_size > MAX_TOTAL_KB_UPLOAD_MB:
            flash(f"El tamaño total de los archivos de la Base de Conocimiento excede el límite ({MAX_TOTAL_KB_UPLOAD_MB / (1024 * 1024):.0f} MB).", "error")
            return redirect(url_for('home'))

        if actual_kb_files_to_save:
            os.makedirs(config.DIRECTORIO_BASE_CONOCIMIENTO_USUARIO, exist_ok=True)
            clear_directory(config.DIRECTORIO_BASE_CONOCIMIENTO_USUARIO)
            for file in actual_kb_files_to_save:
                filename = secure_filename(file.filename)
                file.save(os.path.join(config.DIRECTORIO_BASE_CONOCIMIENTO_USUARIO, filename))
            directorio_kb = config.DIRECTORIO_BASE_CONOCIMIENTO_USUARIO
            flash(f"{len(actual_kb_files_to_save)} archivo(s) guardados para la Base de Conocimiento.", "success")
        else:
             flash("No se subieron archivos (PDF o DOCX): se usará la Base de Conocimiento por defecto.", "info")

    # --- Validación de tamaño para el archivo de Proyecto ---
    if not use_existing_project_file_checkbox:
        if project_file_uploaded and project_file_uploaded.filename != '' and allowed_file(project_file_uploaded.filename):
            project_file_uploaded.seek(0, os.SEEK_END)
            project_file_size = project_file_uploaded.tell()
            project_file_uploaded.seek(0)
            if project_file_size > MAX_PROJECT_FILE_SIZE_MB:
                flash(f"El archivo de proyecto excede el límite de tamaño ({MAX_PROJECT_FILE_SIZE_MB / (1024 * 1024):.0f} MB).", "error")
                return redirect(url_for('home'))

            # El proyecto subido va a su propia carpeta: datos/ProyectoAnalizar nunca se vacía
            os.makedirs(config.DIRECTORIO_PROYECTO_ANALIZAR_USUARIO, exist_ok=True)
            clear_directory(config.DIRECTORIO_PROYECTO_ANALIZAR_USUARIO)
            filename = secure_filename(project_file_uploaded.filename)
            project_file_uploaded.save(os.path.join(config.DIRECTORIO_PROYECTO_ANALIZAR_USUARIO, filename))
            directorio_proyecto = config.DIRECTORIO_PROYECTO_ANALIZAR_USUARIO
            flash(f"Archivo de proyecto '{filename}' guardado.", "success")
        else:
            flash("Debe subir un archivo de proyecto si no utiliza el existente.", "error")
            return redirect(url_for('home'))

    try:
        # El MVP corre siempre el perfil de recuperación elegido (config.PERFIL_APP_DEFECTO), con cualquiera de los dos modelos
        recuperar.aplicar_perfil(config.PERFIL_APP_DEFECTO)
        app.logger.info(f"Llamando a run_analysis() con modelo='{selected_llm_model_id}' y perfil de recuperación '{config.PERFIL_APP_DEFECTO}'")

        dashboard_relative_path = run_analysis(
            selected_llm_model_id=selected_llm_model_id,
            directorio_kb=directorio_kb,
            directorio_proyecto=directorio_proyecto
        )

        if not dashboard_relative_path:
            flash("El proceso de análisis no generó un dashboard. Revisa los logs.", "error")
            return redirect(url_for('home'))

        dashboard_absolute_path = os.path.join(PROJECT_ROOT, dashboard_relative_path)
        if not os.path.exists(dashboard_absolute_path):
            app.logger.error(f"Dashboard no encontrado en ruta: '{dashboard_absolute_path}'.")
            flash("Error: Análisis completado, pero no se encontró el dashboard HTML.", "error")
            return redirect(url_for('home'))

        return send_file(dashboard_absolute_path)

    except AnalisisError as e_analisis:
        app.logger.error(f"Falló el análisis: {e_analisis}")
        flash(f"No se pudo completar el análisis: {e_analisis}", "error")
    except (ValidationError, TypeError) as e_val:
        app.logger.error(f"Error de validación o tipo en la respuesta del LLM: {e_val}")
        flash(f"Error Crítico: La respuesta del LLM no cumplió con el formato esperado. Detalles: {e_val}", "error")
    except Exception as e:
        app.logger.error(f"Ocurrió un error inesperado en la ruta /analyze: {e}", exc_info=True)
        flash(f"Ocurrió un error interno inesperado en el servidor: {str(e)}", "error")

    return redirect(url_for('home'))


# --- Modo demo: resultados ya guardados, sin llamar a ningún modelo ---

def jsons_guardados(base: str = None) -> list:
    """Rutas (relativas a datos/Resultados, con «/») de los JSON de análisis guardados: por oferta (P1, P2, … P12) y, dentro de cada oferta, primero los del
    perfil de recuperación del MVP, entre ellos los del modelo del MVP, y después los más recientes."""
    base = base or config.DIRECTORIO_RESULTADOS_BASE
    perfil = f"-{config.PERFIL_APP_DEFECTO}"
    modelo = config.MODELO_APP_DEFECTO.split("/")[-1].lower()       # «gpt-oss-120b»: la corrida de producción va primero (la fecha del archivo no sirve tras un clone)

    def clave(ruta):
        carpeta, nombre = os.path.basename(os.path.dirname(ruta)), os.path.basename(ruta)
        m = re.match(r"P(\d+)", carpeta)
        return (int(m.group(1)) if m else 10**6, carpeta, perfil not in nombre, modelo not in nombre.lower(), -os.path.getmtime(ruta))
    rutas = sorted(glob.glob(os.path.join(base, "*", "analisis_riesgos_*.json")), key=clave)
    return [os.path.relpath(r, base).replace(os.sep, "/") for r in rutas]


def ruta_json_demo(relativa: str, base: str = None):
    """Ruta absoluta de un JSON dentro de datos/Resultados, o None si no existe o queda fuera de esa carpeta."""
    base = os.path.realpath(base or config.DIRECTORIO_RESULTADOS_BASE)
    ruta = os.path.realpath(os.path.join(base, relativa or ""))
    if not relativa or os.path.commonpath([base, ruta]) != base or not ruta.endswith(".json") or not os.path.isfile(ruta):
        return None
    return ruta


def riesgos_priorizados(datos: dict) -> list:
    """Riesgos agrupados del JSON, ordenados como el dashboard (nivel Alto, Medio, Bajo; después clase e impacto), con la cita de la oferta, los artículos,
    la clase, el nivel, el responsable y lo que se pide al oferente. Solo lee lo que ya calculó el pipeline."""
    solicitudes = {}
    for s in datos.get("solicitudes") or []:
        solicitudes.setdefault(s.get("riesgo"), []).append(s)
    brechas = {b.get("id"): b for b in datos.get("registro_brechas") or []}
    orden_nivel = {n: i for i, (n, _) in enumerate(dashboard_generator.SECCIONES_NIVEL)}
    orden_clase = {c: i for i, c in enumerate(list((datos.get("resumen_ejecutivo") or {}).get("por_clase") or {}) or dashboard_generator.CLASES)}
    filas = []
    for r in datos.get("riesgos") or []:
        sols = solicitudes.get(r.get("id"), [])
        citas = [s.get("cita_oferta") for s in sols if s.get("cita_oferta")] or [brechas[i].get("cita") for i in r.get("brechas", []) if brechas.get(i, {}).get("cita")]
        filas.append({"id": r.get("id"), "nivel": r.get("nivel"), "clase": r.get("clase"), "titulo": r.get("titulo"), "impacto": r.get("impacto"),
                      "probabilidad": r.get("probabilidad"), "responsable": r.get("responsable"),
                      "cita": " / ".join(dict.fromkeys(citas)),
                      "articulos": "; ".join(f"{c.get('norma')} Art. {c.get('articulo')}" for c in r.get("citas") or []),
                      "solicitud": "\n".join(dict.fromkeys(s.get("pedido") for s in sols if s.get("pedido"))),
                      "tipo_solicitud": "; ".join(dict.fromkeys(s.get("tipo") for s in sols if s.get("tipo"))),
                      "plazo": "; ".join(dict.fromkeys(s.get("plazo") for s in sols if s.get("plazo")))})
    return sorted(filas, key=lambda f: (orden_nivel.get(f["nivel"], 99), orden_clase.get(f["clase"], 99), -(f["impacto"] or 0), -(f["probabilidad"] or 0)))


DEMO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Modo demo - Análisis de Riesgos</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background-color: #f0f2f5; color: #333; }
        .main-container { background-color: #fff; padding: 25px 35px; border-radius: 12px; box-shadow: 0 6px 20px rgba(0,0,0,0.1); max-width: 1400px; margin: 0 auto; }
        h1 { font-size: 1.5em; margin: 0 0 6px 0; color: #1a2533; }
        .nota { color: #555; font-size: 0.95em; }
        form { margin: 15px 0; display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
        select { padding: 8px; border: 1px solid #ccc; border-radius: 4px; max-width: 100%; }
        .button { background-color: #007bff; color: #fff; padding: 9px 22px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; font-size: 1em; }
        .resumen { display: flex; gap: 25px; flex-wrap: wrap; margin: 15px 0; padding: 12px 16px; background: #f8f9fa; border: 1px solid #e0e0e0; border-radius: 8px; }
        table { border-collapse: collapse; width: 100%; font-size: 0.9em; }
        th, td { border: 1px solid #dee2e6; padding: 6px 8px; vertical-align: top; text-align: left; }
        th { background: #f1f3f5; position: sticky; top: 0; }
        td.pre { white-space: pre-line; }
        .Alto { color: #b02a37; font-weight: 600; } .Medio { color: #b8860b; font-weight: 600; } .Bajo { color: #2f7d32; font-weight: 600; }
        .flash-messages { list-style-type: none; padding: 0; } .flash-messages li { padding: 10px 14px; border-radius: 5px; background: #d1ecf1; color: #0c5460; }
    </style>
</head>
<body>
<div class="main-container">
    <h1>Modo demo: resultados ya guardados</h1>
    <p class="nota">No se llama a ningún modelo: se lee un JSON de <code>datos/Resultados</code> generado por el pipeline. ★ = perfil de recuperación «{{ perfil }}» (el del MVP).</p>
    {% with messages = get_flashed_messages(with_categories=true) %}{% if messages %}<ul class="flash-messages">{% for c, m in messages %}<li>{{ m }}</li>{% endfor %}</ul>{% endif %}{% endwith %}
    {% if not jsons %}
        <p>No hay JSON de análisis en <code>datos/Resultados/&lt;oferta&gt;/</code>.</p>
    {% else %}
    <form method="get" action="{{ url_for('demo_route') }}">
        <label for="json">Resultado:</label>
        <select id="json" name="json">
            {% for grupo, rutas in grupos %}<optgroup label="{{ grupo }}">
                {% for r in rutas %}<option value="{{ r }}" {% if r == elegido %}selected{% endif %}>{% if ('-' ~ perfil) in r %}★ {% endif %}{{ r.split('/')[-1] }}</option>{% endfor %}
            </optgroup>{% endfor %}
        </select>
        <button class="button" type="submit">Mostrar</button>
        {% if elegido %}<a class="button" href="{{ url_for('demo_dashboard_route', json=elegido) }}" target="_blank">Ver dashboard completo</a>{% endif %}
    </form>
    {% endif %}
    {% if datos %}
        <div class="resumen">
            <div><b>Proyecto:</b> {{ datos.get('nombre_proyecto_analizado', 'N/D') }}</div>
            <div><b>Modelo:</b> {{ (datos.get('configuracion_analisis') or {}).get('modelo_llm_usado', 'N/D') }}</div>
            <div><b>Decisión de aceptabilidad:</b> {{ (datos.get('resumen_ejecutivo') or {}).get('decision', 'N/D') }}</div>
            <div><b>Riesgos:</b> {{ riesgos|length }} · <b>Solicitudes:</b> {{ (datos.get('solicitudes') or [])|length }} · <b>Alertas:</b> {{ (datos.get('alertas') or [])|length }}</div>
        </div>
        {% if riesgos %}
        <h2>Riesgos priorizados</h2>
        <table>
            <tr><th>#</th><th>Nivel</th><th>Clase</th><th>Riesgo</th><th>Cita de la oferta</th><th>Norma y artículo</th><th>Responsable</th><th>Solicitud al oferente</th><th>Plazo</th></tr>
            {% for f in riesgos %}
            <tr><td>{{ loop.index }}</td><td class="{{ f.nivel }}">{{ f.nivel }}</td><td>{{ f.clase }}</td><td>{{ f.titulo }}</td><td>{{ f.cita }}</td>
                <td>{{ f.articulos }}</td><td>{{ f.responsable }}</td><td class="pre">{% if f.tipo_solicitud %}<i>{{ f.tipo_solicitud }}</i>
{% endif %}{{ f.solicitud }}</td><td>{{ f.plazo }}</td></tr>
            {% endfor %}
        </table>
        {% else %}
        <p>Este resultado no tiene riesgos clasificados (modo lista o sin hallazgos); el dashboard completo muestra su contenido.</p>
        {% endif %}
    {% endif %}
</div>
</body>
</html>
"""


@app.route('/demo')
def demo_route():
    """Lista priorizada de riesgos de un JSON guardado (sin modelos)."""
    if config is None or dashboard_generator is None:
        abort(500)
    jsons = jsons_guardados()
    grupos = {}
    for r in jsons:
        grupos.setdefault(r.split("/")[0], []).append(r)
    elegido = request.args.get("json") or (jsons[0] if jsons else None)
    datos, riesgos = None, []
    if elegido:
        ruta = ruta_json_demo(elegido)
        if ruta is None:
            abort(404)
        with open(ruta, encoding="utf-8") as f:
            datos = json.load(f)
        riesgos = riesgos_priorizados(datos)
    return render_template_string(DEMO_HTML, jsons=jsons, grupos=list(grupos.items()), elegido=elegido, datos=datos, riesgos=riesgos,
                                  perfil=config.PERFIL_APP_DEFECTO)


@app.route('/demo/dashboard')
def demo_dashboard_route():
    """Dashboard completo de un JSON guardado: se genera con el mismo dashboard_generator del pipeline en una carpeta temporal (no escribe en datos/)."""
    ruta = ruta_json_demo(request.args.get("json"))
    if ruta is None or dashboard_generator is None:
        abort(404)
    destino = os.path.join(tempfile.gettempdir(), "tesis_demo", os.path.splitext(os.path.basename(ruta))[0] + ".html")
    dashboard_generator.generar_dashboard_html(ruta, destino, getattr(config, "INFO_TESIS", {}))
    if not os.path.isfile(destino):
        abort(500)
    return send_file(destino)


if __name__ == '__main__':
    app.logger.info("Iniciando servidor Flask de desarrollo...")
    if MODO_DEMO:
        app.logger.info("Modo demo: abrí /demo (no se llama a ningún modelo).")
    port = int(os.environ.get("PORT", 8080))
    host = os.environ.get("HOST", "127.0.0.1")
    debug = os.environ.get("FLASK_DEBUG", "0").strip().lower() in ("1", "true", "yes")
    app.run(debug=debug, host=host, port=port, use_reloader=False)