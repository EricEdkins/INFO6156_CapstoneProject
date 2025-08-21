# RTMP Ingest Server on Windows with Nginx and Python Recording Script

## 1. Required Software Installation (Windows)

### FFmpeg
1. Download the latest "essentials" version from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
2. Extract the .zip file to a permanent location (e.g. `C:\ffmpeg`)
3. Add the FFmpeg bin folder path (e.g. `C:\ffmpeg\bin`) to the system environment variables (PATH)

### Python
1. Download Python installer from [python.org](https://www.python.org/downloads/)
2. During installation, check the "Add Python to PATH" option

### Nginx with RTMP module for Windows
1. Search and download a pre-compiled version of "Nginx with RTMP module for Windows" from GitHub
2. Extract the contents to a simple path like `C:\nginx`

## 2. Nginx Configuration

1. Edit the file `C:\nginx\conf\nginx.conf`
2. Add the following block at the end of the file:

```nginx
rtmp {
    server {
        listen 1935;
        chunk_size 4096;

        application live {
            live on;
            record off;
            exec_push python C:/nginx/scripts/record.py $name;
        }
    }
}
```

## 3. Python Recording Script

1. Create the scripts directory:
```cmd
mkdir C:\nginx\scripts
```

2. Save the `record.py` file (provided in this repository) to `C:\nginx\scripts\record.py`

## 4. System Startup

1. Start Nginx:
```cmd
cd C:\nginx
start .\nginx.exe
```

### Useful Nginx Commands
- Stop the server:
```cmd
C:\nginx\nginx.exe -s stop
```

- Reload configuration:
```cmd
C:\nginx\nginx.exe -s reload
```

- Force kill all Nginx processes:
```cmd
taskkill /F /IM nginx.exe
```

## 5. System Usage
1. Publish an RTMP stream to: `rtmp://localhost:1935/live/[stream_key]`
2. Recordings will be automatically saved to `C:\recordings` with the format `[key]_[datetime].mp4`
