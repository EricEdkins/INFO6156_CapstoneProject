from flask import Flask, request, Response
import os
import datetime
import subprocess

app = Flask(__name__)

@app.route('/start_recording', methods=['POST'])
def start_recording():
    stream_key = request.form.get('name')
    if not stream_key:
        print("Notificación recibida sin clave de stream ('name').")
        return Response("Missing stream key", status=400)

    print(f"Notificación recibida! Iniciando grabación para: {stream_key}")
    record_dir = "C:/recordings"
    try:
        os.makedirs(record_dir, exist_ok=True)
    except OSError as e:
        print(f"Error al crear directorio {record_dir}: {e}")
        return Response("Server error", status=500)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{stream_key}_{timestamp}.mp4"
    output_file = os.path.join(record_dir, filename)

    ffmpeg_command = [
        'ffmpeg',
        '-i', f'rtmp://localhost:1935/live/{stream_key}',
        '-c:v', 'copy', '-c:a', 'copy',
        '-movflags', '+frag_keyframe+empty_moov',
        output_file
    ]

    print(f"Ejecutando comando: {' '.join(ffmpeg_command)}")
    try:
        subprocess.Popen(ffmpeg_command)
        return Response("OK", status=200)
    except Exception as e:
        print(f"Error al lanzar FFmpeg: {e}")
        return Response("Server error", status=500)

if __name__ == '__main__':
    print("Servidor de grabación listo y escuchando en http://localhost:5000")
    app.run(host='127.0.0.1', port=5000)