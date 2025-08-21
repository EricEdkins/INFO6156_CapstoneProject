# Video Downloader

Módulo para descargar chunks de video de cámaras RTSP.

## Requisitos
- ffmpeg instalado en el sistema
- Python 3.6+
- Dependencias: Ninguna

## Configuración
1. Asegurarse que ffmpeg esté instalado:
   ```bash
   sudo apt install ffmpeg
   ```

2. Ejecutar el descargador:
   ```bash
   python downloader.py
   ```

## Funcionamiento
- Lee las cámaras de `api/data/camera.json`
- Crea una carpeta por cámara en `videos/{camera_id}`
- Descarga chunks de 10 segundos usando ffmpeg
- Los archivos se nombran con timestamp: `YYYYMMDD_HHMMSS.mp4`

## Programar ejecución periódica
Para ejecutar cada minuto agregar a crontab:
```bash
* * * * * cd /ruta/a/heimdall_sip/video_downloader && python downloader.py
