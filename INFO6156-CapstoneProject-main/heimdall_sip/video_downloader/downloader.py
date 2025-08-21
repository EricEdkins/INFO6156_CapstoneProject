import os
import json
import subprocess
from pathlib import Path
from datetime import datetime

# Configuración
CAMERAS_JSON = Path(__file__).parent.parent / 'api' / 'data' / 'camera.json'
OUTPUT_DIR = Path(__file__).parent / 'videos'
CHUNK_DURATION = 10  # segundos

def ensure_dir(directory):
    """Crea directorio si no existe"""
    directory.mkdir(parents=True, exist_ok=True)

def download_rtsp_stream(camera_id, rtsp_url, output_dir):
    """Descarga chunk de video RTSP usando ffmpeg"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"{timestamp}.mp4"
    
    cmd = [
        'ffmpeg',
        '-rtsp_transport', 'tcp',
        '-i', rtsp_url,
        '-t', str(CHUNK_DURATION),
        '-c', 'copy',
        str(output_file)
    ]
    
    try:
        subprocess.run(cmd, check=True, timeout=CHUNK_DURATION + 5)
        print(f"Descargado chunk para cámara {camera_id}: {output_file}")
    except subprocess.TimeoutExpired:
        print(f"Timeout al descargar cámara {camera_id}")
    except subprocess.CalledProcessError as e:
        print(f"Error al descargar cámara {camera_id}: {e}")

import time
import signal
import sys

def signal_handler(sig, frame):
    print("\nDeteniendo el descargador...")
    sys.exit(0)

def main():
    # Configurar manejo de señales
    signal.signal(signal.SIGINT, signal_handler)
    
    # Crear directorio principal si no existe
    ensure_dir(OUTPUT_DIR)
    
    # Leer configuración de cámaras
    with open(CAMERAS_JSON) as f:
        cameras = json.load(f)
    
    print("Iniciando descarga continua de videos...")
    print("Presione Ctrl+C para detener")
    
    while True:
        try:
            # Procesar cada cámara
            for camera in cameras:
                camera_id = camera['id']
                rtsp_url = camera['url_rtsp']
                
                # Crear directorio para la cámara
                camera_dir = OUTPUT_DIR / str(camera_id)
                ensure_dir(camera_dir)
                
                # Descargar chunk de video
                download_rtsp_stream(camera_id, rtsp_url, camera_dir)
            
            # Pequeña pausa entre ciclos
            time.sleep(1)
            
        except Exception as e:
            print(f"Error en el ciclo principal: {e}")
            time.sleep(5)  # Esperar antes de reintentar

if __name__ == '__main__':
    main()
