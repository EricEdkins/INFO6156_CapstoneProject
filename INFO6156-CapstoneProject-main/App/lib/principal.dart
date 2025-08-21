import 'package:flutter/material.dart';
import 'package:permission_handler/permission_handler.dart';
import 'package:rtmp_broadcaster/camera.dart'; // Este paquete ya incluye CameraController y CameraDescription
import 'models/camera.dart';

class PrincipalPage extends StatefulWidget {
  final Camera camera;

  const PrincipalPage({
    super.key,
    required this.camera,
  });

  @override
  State<PrincipalPage> createState() => _PrincipalPageState();
}

class _PrincipalPageState extends State<PrincipalPage> {
  List<CameraDescription>? _cameras;
  CameraController? _camCtrl;
  bool _isCameraReady = false;
  bool _isStreaming = false;

  String _status = 'Desconectado';
  Color _statusColor = Colors.grey;
  final _urlCtrl = TextEditingController();

  @override
  void initState() {
    super.initState();
    _initializeCamera();
  }

  Future<void> _initializeCamera() async {
    final status = await [Permission.camera, Permission.microphone].request();

    if (!status[Permission.camera]!.isGranted || !status[Permission.microphone]!.isGranted) {
      setState(() {
        _status = 'Permisos denegados';
        _statusColor = Colors.red;
      });
      return;
    }

    _cameras = await availableCameras();
    _camCtrl = CameraController(_cameras!.first, ResolutionPreset.high);
    await _camCtrl!.initialize();

    setState(() {
      _isCameraReady = true;
      _status = 'Desconectado';
      _statusColor = Colors.grey;
    });
  }

  Future<void> _toggleStreaming() async {
    final url = _urlCtrl.text.trim();
    if (!_isStreaming) {
      if (url.isEmpty) {
        setState(() {
          _status = 'Introduce una URL RTMP';
          _statusColor = Colors.orange;
        });
        return;
      }

      setState(() {
        _status = 'Conectando...';
        _statusColor = Colors.blue;
      });

      try {
        await _camCtrl!.startVideoStreaming(url);
        setState(() {
          _isStreaming = true;
          _status = 'Transmitiendo EN VIVO';
          _statusColor = Colors.red;
        });
      } catch (e) {
        setState(() {
          _status = 'Error al conectar';
          _statusColor = Colors.red;
        });
      }
    } else {
      await _camCtrl!.stopEverything();
      setState(() {
        _isStreaming = false;
        _status = 'Desconectado';
        _statusColor = Colors.grey;
      });
    }
  }

  Future<void> _startStreamingTrasmision() async {
    final url = "${widget.camera.urlrtsp}${widget.camera.alias}";

    if (url.isEmpty) {
      setState(() {
        _status = 'Introduce una URL RTMP';
        _statusColor = Colors.orange;
      });
      return;
    }

    setState(() {
      _status = 'Conectando...';
      _statusColor = Colors.blue;
    });

    try {
      await _camCtrl!.startVideoStreaming(url);
      setState(() {
        _isStreaming = true;
        _status = 'Transmitiendo EN VIVO';
        _statusColor = Colors.red;
      });
    } catch (e) {
      setState(() {
        _status = 'Error al conectar';
        _statusColor = Colors.red;
      });
    }
  }

  Future<void> _stopStreamingTrasmision() async {
    try {
      await _camCtrl!.stopVideoStreaming();

      // Make POST request to stop recording endpoint
      // final response = await http.post(
      //   Uri.parse('http://127.0.0.1:5000/stop_recording'),
      //   body: {'name': 'diego'},
      // );

      // if (response.statusCode != 200) {
      //   throw Exception('Failed to notify server: ${response.statusCode}');
      // }
      // tales

      setState(() {
        _isStreaming = false;
        _status = 'Desconectado';
        _statusColor = Colors.grey;
      });
    } catch (e) {
      // Manejo de errores si es necesario
      String errorMessage = e.toString();
      print('Error al detener la transmisión: $errorMessage');
      setState(() {
        _status = 'Error al detener la transmisión';
        _statusColor = Colors.red;
      });
      return;
    }
  }

  Future<void> _switchCamera() async {
    if (_cameras == null || _camCtrl == null) return;

    final currentIndex = _cameras!.indexOf(_camCtrl!.description);
    final nextIndex = (currentIndex + 1) % _cameras!.length;
    final nextCamera = _cameras![nextIndex];

    await _camCtrl!.dispose();
    _camCtrl = CameraController(nextCamera, ResolutionPreset.high);
    await _camCtrl!.initialize();
    setState(() {});
  }

  @override
  void dispose() {
    _camCtrl?.stopEverything();
    _camCtrl?.dispose();
    _urlCtrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return WillPopScope(
      onWillPop: () async {
        if (_isStreaming) {
          final shouldExit = await showDialog(
            context: context,
            builder: (context) => AlertDialog(
              backgroundColor: const Color(0xFF1e1e1e),
              title: const Text('Transmisión activa', style: TextStyle(color: Colors.white)),
              content: const Text('¿Estás seguro de que quieres salir? La transmisión se detendrá.', style: TextStyle(color: Colors.white)),
              actions: [
                TextButton(
                  onPressed: () => Navigator.of(context).pop(false),
                  child: const Text('Cancelar', style: TextStyle(color: Colors.white)),
                ),
                TextButton(
                  onPressed: () {
                    _stopStreamingTrasmision();
                    Navigator.of(context).pop(true);
                  },
                  child: const Text('Salir', style: TextStyle(color: Colors.red)),
                ),
              ],
            ),
          );
          return shouldExit ?? false;
        }
        return true;
      },
      child: Scaffold(
        backgroundColor: const Color(0xFF121212),
        appBar: AppBar(
          title: const Text('Streaming RTMP', style: TextStyle(color: Colors.white)),
          backgroundColor: const Color(0xFF1e1e1e),
          iconTheme: const IconThemeData(color: Colors.white),
          actions: [
            IconButton(
              icon: const Icon(Icons.flip_camera_ios),
              onPressed: _isCameraReady ? _switchCamera : null,
            ),
          ],
        ),
        body: Column(
          children: [
            Container(
              margin: const EdgeInsets.all(16),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: const Color(0xFF1e1e1e),
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: const Color(0xFF333333)),
              ),
              child: Text(
                "${widget.camera.urlrtsp}${widget.camera.alias}",
                style: const TextStyle(color: Colors.white, fontSize: 16),
              ),
            ),
            Expanded(
              flex: 4,
              child: _isCameraReady
                  ? Container(
                      constraints: const BoxConstraints.expand(),
                      decoration: BoxDecoration(
                        color: Colors.black,
                        border: Border.all(color: const Color(0xFF333333)),
                      ),
                      child: AspectRatio(
                        aspectRatio: _camCtrl!.value.aspectRatio,
                        child: CameraPreview(_camCtrl!),
                      ),
                    )
                  : const Center(
                      child: CircularProgressIndicator(
                        color: Colors.white,
                      ),
                    ),
            ),
            Expanded(
              flex: 3,
              child: Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: const Color(0xFF1e1e1e),
                  border: Border.all(color: const Color(0xFF333333)),
                  borderRadius: const BorderRadius.only(
                    topLeft: Radius.circular(8),
                    topRight: Radius.circular(8),
                  ),
                ),
                child: SingleChildScrollView(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Row(
                        children: [
                          if (_isStreaming) const Icon(Icons.circle, color: Colors.red, size: 12),
                          const SizedBox(width: 8),
                          Text(
                            _status,
                            style: TextStyle(
                              color: _statusColor,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 16),
                      ElevatedButton(
                        onPressed: _isStreaming ? _stopStreamingTrasmision : _startStreamingTrasmision,
                        style: ElevatedButton.styleFrom(
                          backgroundColor: const Color(0xFF007bff),
                          padding: const EdgeInsets.all(14),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(4),
                          ),
                        ),
                        child: Text(
                          _isStreaming ? 'DETENER TRANSMISIÓN' : 'INICIAR TRANSMISIÓN',
                          style: const TextStyle(color: Colors.white),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
