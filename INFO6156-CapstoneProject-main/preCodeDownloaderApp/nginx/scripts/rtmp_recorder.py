from flask import Flask, request, Response
import os
import subprocess
import signal # Necesario para detener FFmpeg de forma controlada
import requests
import json
import time
from datetime import datetime
import logging
from logging.handlers import RotatingFileHandler

app = Flask(__name__)

# Configuración de logging
LOG_FILE = os.path.join("C:/recordings", "rtmp_recorder.log")
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        RotatingFileHandler(LOG_FILE, maxBytes=5*1024*1024, backupCount=3),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# --- Configuración Global ---
# Diccionario para guardar procesos y threads activos: {stream_key: {'process': proc, 'thread': thread}}
active_processes = {}
# Define el directorio de grabación en una constante para fácil modificación.
RECORD_DIR = "C:/recordings"

# !! IMPORTANTE: SOLUCIÓN DEFINITIVA PARA EL ERROR "[WinError 2]" !!
#
# Para evitar problemas con el PATH del sistema, especifica la RUTA COMPLETA
# a tu ejecutable 'ffmpeg.exe' aquí.
#
# REEMPLAZA LA SIGUIENTE LÍNEA con la ruta correcta en tu PC.
# Nota: Usa barras inclinadas hacia adelante '/' en lugar de '\'.
#
# Ejemplo:
FFMPEG_EXECUTABLE = "C:/ffmpeg/bin/ffmpeg.exe"
#
# Si por alguna razón tu instalación está en otro disco, sería algo como:
# FFMPEG_EXECUTABLE = "D:/programas/ffmpeg/bin/ffmpeg.exe"

# --- Funciones Auxiliares ---
def ensure_record_dir_exists():
    """Se asegura de que el directorio de grabación exista."""
    try:
        os.makedirs(RECORD_DIR, exist_ok=True)
        logger.info(f"Directorio de grabación creado: {RECORD_DIR}")
    except OSError as e:
        logger.error(f"Error fatal al crear el directorio de grabación {RECORD_DIR}: {e}")
        raise

# --- Rutas de Flask ---

@app.route('/start_recording', methods=['POST'])
def start_recording():
    """
    Este endpoint debe ser llamado por la directiva 'on_publish' de tu servidor RTMP.
    Inicia un proceso de FFmpeg que graba la transmisión en segmentos de 10 segundos.
    """
    print("*******************************************************************************")
    print("Recibiendo notificación de 'start' para iniciar grabación...")
    print("*******************************************************************************")
    stream_key = request.form.get('name')
    if not stream_key:
        print("Notificación de 'start' recibida sin clave de stream ('name').")
        return Response("Falta la clave del stream (stream key)", status=400)

    if stream_key in active_processes:
        print(f"Advertencia: Ya existe una grabación para '{stream_key}'. Se detendrá la anterior para iniciar una nueva.")
        old_process = active_processes.pop(stream_key)
        old_process.terminate()
        try:
            old_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            print(f"El proceso antiguo para '{stream_key}' no respondió y fue forzado a terminar (kill).")
            old_process.kill()

    print(f"Notificación 'on_publish' recibida. Iniciando grabación por segmentos para: {stream_key}")

    output_pattern = os.path.join(RECORD_DIR, f'{stream_key}_%Y%m%d-%H%M%S.mp4')
    
    # Función mejorada con verificación de conexión
    def register_video(filename):
        try:
            if not os.path.exists(filename):
                print(f"Archivo no encontrado: {filename}")
                return False
                
            video_name = os.path.basename(filename)
            logger.info(f"Intentando registrar video: {video_name}")
            

            payload = {
                "iduser": 3,
                "idcamera": 1234,
                "namevideo": video_name,
                "state": 1
            }
            
            try:
                logger.debug(f"Enviando payload a API: {payload}")
                response = requests.post(
                    "http://10.0.0.120:8000/api/camera-videos/",
                    json=payload,
                    headers={'Content-Type': 'application/json'},
                    timeout=5
                )
                
                logger.debug(f"Respuesta API - Status: {response.status_code}, Contenido: {response.text}")
                if response.status_code == 200 or response.status_code == 201:
                    logger.info(f"Registro exitoso en API: {video_name}")
                    return True
                else:
                    logger.error(f"Error en registro API - HTTP {response.status_code}")
                    return False
                    
            except requests.exceptions.RequestException as e:
                logger.error(f"Error de conexión con API: {str(e)}")
                return False
                
        except Exception as e:
            logger.critical(f"Error crítico en registro: {str(e)}")
            return False

    # Archivos para tracking
    segment_list_file = os.path.join(RECORD_DIR, f'{stream_key}_segments.txt')
    state_file = os.path.join(RECORD_DIR, f'{stream_key}_state.txt')
    
    # Limpiar archivos anteriores
    if os.path.exists(segment_list_file):
        os.remove(segment_list_file)
    if os.path.exists(state_file):
        os.remove(state_file)
    
    # Comando FFmpeg optimizado
    ffmpeg_command = [
        FFMPEG_EXECUTABLE,
        '-i', f'rtmp://localhost:1935/live/{stream_key}',
        '-c', 'copy',
        '-map', '0',
        '-f', 'segment',
        '-segment_time', '30',
        '-segment_format', 'mp4',
        '-reset_timestamps', '1',
        '-strftime', '1',
        '-segment_list', segment_list_file,
        output_pattern
    ]

    # Función mejorada para monitorear archivos
    def monitor_files(stop_event):
        registered_files = set()
        
        # Cargar archivos ya registrados si existen
        if os.path.exists(state_file):
            with open(state_file, 'r') as f:
                registered_files.update(line.strip() for line in f if line.strip())
        
        while not stop_event.is_set():
            try:
                # Leer solo archivos nuevos del segment_list
                if os.path.exists(segment_list_file):
                    with open(segment_list_file, 'r') as f:
                        current_segments = [line.strip() for line in f if line.strip()]
                    
                    # Filtrar solo .mp4 nuevos
                    new_files = []
                    for seg in current_segments:
                        if seg.endswith('.mp4') and seg not in registered_files:
                            new_files.append(seg)
                    
                    # Registrar nuevos archivos
                    if new_files:
                        for f in new_files:
                            full_path = os.path.join(RECORD_DIR, f)
                            register_video(full_path)
                            registered_files.add(f)
                            # Actualizar archivo de estado
                            with open(state_file, 'a') as sf:
                                sf.write(f + '\n')
                            print(f"Registrado exitosamente: {f}")
                
                time.sleep(5)
                
            except Exception as e:
                print(f"Error en monitor_files: {str(e)}")
                time.sleep(10)

    try:
        process = subprocess.Popen(ffmpeg_command)
        # Iniciar hilo de monitoreo
        import threading
        stop_thread_event = threading.Event()
        monitor_thread = threading.Thread(target=monitor_files, args=(stop_thread_event,))
        monitor_thread.daemon = True
        monitor_thread.start()

        active_processes[stream_key] = {
            'process': process,
            'thread': monitor_thread,
            'stop_event': stop_thread_event
        }
        print(f"Grabación iniciada para '{stream_key}' con PID: {process.pid}")
        return Response("OK", status=200)
    except FileNotFoundError:
        # Capturamos específicamente este error para dar un mensaje más claro.
        print(f"ERROR CRÍTICO: No se pudo encontrar el ejecutable de FFmpeg.")
        print(f"Por favor, verifica que la ruta en la variable 'FFMPEG_EXECUTABLE' sea correcta.")
        print(f"Ruta que se intentó usar: '{FFMPEG_EXECUTABLE}'")
        return Response("Error del servidor: ejecutable de FFmpeg no encontrado.", status=500)
    except Exception as e:
        print(f"Error al lanzar FFmpeg para '{stream_key}': {e}")
        return Response("Error del servidor al iniciar FFmpeg", status=500)

@app.route('/stop_recording', methods=['POST'])
def stop_recording():
    """
    Este endpoint debe ser llamado por la directiva 'on_publish_done' de tu servidor RTMP.
    Detiene el proceso de FFmpeg asociado a la clave del stream.
    """
    print("*******************************************************************************")
    print("Recibiendo notificación de 'stop' para detener grabación...")    
    print("*******************************************************************************")
    stream_key = request.form.get('name')
    if not stream_key:
        print("Notificación de 'stop' recibida sin clave de stream ('name').")
        return Response("Falta la clave del stream (stream key)", status=400)

    print(f"Notificación 'on_publish_done' recibida. Deteniendo grabación para: {stream_key}")

    proc_info = active_processes.pop(stream_key, None)

    if proc_info:
        process = proc_info['process']
        monitor_thread = proc_info['thread']
        stop_event = proc_info['stop_event']
        
        print(f"Deteniendo proceso FFmpeg (PID: {process.pid}) y thread de monitoreo para '{stream_key}'...")
        
        # Detener el thread de monitoreo
        stop_event.set()

        if monitor_thread.is_alive():
            monitor_thread.join(timeout=3)
            if monitor_thread.is_alive():
                print(f"Thread de monitoreo para '{stream_key}' no respondió")
        try:
            # Primero intentamos terminar el proceso normalmente
            process.terminate()
            process.wait(timeout=10)
            print(f"Proceso para '{stream_key}' detenido exitosamente.")
        except subprocess.TimeoutExpired:
            print(f"El proceso para '{stream_key}' no respondió a terminate(). Forzando terminación (kill).")
            process.kill()
            process.wait(timeout=5)
        except Exception as e:
            print(f"Error crítico al detener proceso para '{stream_key}': {str(e)}")
            try:
                process.kill()
                process.wait(timeout=5)
            except:
                pass # Asegurarnos de que el proceso termine
            logger.error(f"No se pudo detener proceso {process.pid} correctamente")

        return Response("OK", status=200)
    else:
        print(f"Advertencia: Se recibió 'stop' para '{stream_key}', pero no se encontró un proceso activo.")
        return Response("Grabación no encontrada", status=404)

if __name__ == '__main__':
    print("Asegurando que el directorio de grabación exista...")
    try:
        ensure_record_dir_exists()
        print(f"Directorio de grabación listo en: {os.path.abspath(RECORD_DIR)}")
        print("\nServidor de grabación listo. Esperando notificaciones del servidor RTMP...")
        print("=======================================================================")
        print("Asegúrate de que tu servidor RTMP (ej. NGINX) esté configurado para llamar a:")
        print(f"  on_publish http://127.0.0.1:5000/start_recording;")
        print(f"  on_publish_done http://127.0.0.1:5000/stop_recording;")
        print("=======================================================================\n")
        app.run(host='127.0.0.1', port=5000)
    except Exception as e:
        print(f"No se pudo iniciar el servidor de grabación: {e}")
