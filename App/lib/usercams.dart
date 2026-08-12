import 'package:flutter/material.dart';
import 'models/camera.dart';
import 'principal.dart';

class UserCamsPage extends StatelessWidget {
  final List<Camera> cameras;

  const UserCamsPage({
    super.key,
    required this.cameras,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Mis Cámaras', style: TextStyle(color: Colors.white)),
        backgroundColor: const Color(0xFF121212),
      ),
      backgroundColor: const Color(0xFF121212),
      body: ListView.builder(
        itemCount: cameras.length,
        itemBuilder: (context, index) {
          final camera = cameras[index];
          final isSourceType2 = camera.sourcetype == 2;
          final isSourceType1 = camera.sourcetype == 1;

          return Card(
            color: isSourceType2 ? Colors.lightGreen[400] : const Color(0xFF1e1e1e),
            margin: const EdgeInsets.all(8),
            child: AbsorbPointer(
              absorbing: isSourceType1,
              child: Opacity(
                opacity: isSourceType1 ? 0.6 : 1.0,
                child: ListTile(
                  leading: Icon(
                    Icons.videocam,
                    color: isSourceType1 ? Colors.grey : Colors.white,
                  ),
                  title: Text(
                    camera.name.isNotEmpty ? camera.name : 'Cámara ${index + 1}',
                    style: TextStyle(
                      color: isSourceType2 ? Colors.black : (isSourceType1 ? Colors.grey : Colors.white),
                    ),
                  ),
                  subtitle: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Alias: ${camera.alias.isNotEmpty ? camera.alias : 'N/A'}',
                        style: TextStyle(
                          color: isSourceType2 ? Colors.black87 : (isSourceType1 ? Colors.grey[400] : Colors.grey),
                        ),
                      ),
                      Text(
                        camera.urlrtsp.isNotEmpty ? camera.urlrtsp : 'Sin URL',
                        style: TextStyle(
                          fontSize: 12,
                          color: isSourceType2 ? Colors.black87 : (isSourceType1 ? Colors.grey[400] : Colors.grey),
                        ),
                      ),
                    ],
                  ),
                  trailing: Icon(
                    Icons.chevron_right,
                    color: isSourceType2 ? Colors.black : (isSourceType1 ? Colors.grey : Colors.white),
                  ),
                  onTap: isSourceType1
                      ? null
                      : () {
                          if (isSourceType2) {
                            Navigator.push(
                              context,
                              MaterialPageRoute(
                                builder: (context) => PrincipalPage(
                                  camera: camera,
                                ),
                              ),
                            );
                          }
                        },
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}
