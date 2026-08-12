import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'usercams.dart';
import 'models/camera.dart';

class LoginPage extends StatefulWidget {
  const LoginPage({super.key});

  @override
  State<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends State<LoginPage> {
  final _usernameCtrl = TextEditingController();
  final _passwordCtrl = TextEditingController();
  String _errorMessage = '';
  bool _isLoading = false;

  Future<void> _handleLogin(BuildContext context) async {
    setState(() {
      _isLoading = true;
      _errorMessage = '';
    });
    _usernameCtrl.text = "nuevo_usuario_2";
    _passwordCtrl.text = "una-contraseña-segura-123";

    try {
      // 1. Authenticate user
      final loginResponse = await http.post(
        Uri.parse('http://186.64.121.238:8000/api/login/'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'username': _usernameCtrl.text,
          'password': _passwordCtrl.text,
        }),
      );

      if (loginResponse.statusCode != 200) {
        throw Exception('Invalid credentials');
      }

      final token = jsonDecode(loginResponse.body)['token'];

      // 2. Get user info
      final userResponse = await http.get(
        Uri.parse('http://186.64.121.238:8000/api/me/'),
        headers: {'Authorization': 'Token $token'},
      );

      if (userResponse.statusCode != 200) {
        throw Exception('Failed to get user info');
      }

      final userData = jsonDecode(userResponse.body);

      // 3. Get user cameras
      final camerasResponse = await http.get(
        Uri.parse('http://186.64.121.238:8000/api/cameras/?iduser=${userData['id']}'),
        headers: {'Authorization': 'Token $token'},
      );

      if (camerasResponse.statusCode != 200) {
        throw Exception('Failed to get cameras');
      }

      final camerasData = (jsonDecode(camerasResponse.body) as List).map((cameraJson) => Camera.fromJson(cameraJson)).toList();

      // Navigate to user cameras page with data
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(
          builder: (context) => UserCamsPage(
            cameras: camerasData,
          ),
        ),
      );
    } catch (e) {
      setState(() {
        _errorMessage = e.toString().replaceAll('Exception: ', '');
        _isLoading = false;
      });
    }
  }

  @override
  void dispose() {
    _usernameCtrl.dispose();
    _passwordCtrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF121212),
      body: Center(
        child: Container(
          width: 400,
          padding: const EdgeInsets.all(40),
          decoration: BoxDecoration(
            color: const Color(0xFF1e1e1e),
            borderRadius: BorderRadius.circular(8),
            border: Border.all(color: const Color(0xFF333333)),
            boxShadow: [
              BoxShadow(
                color: Colors.black.withOpacity(0.3),
                blurRadius: 20,
                offset: const Offset(0, 4),
              )
            ],
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              // Logo
              Container(
                margin: const EdgeInsets.only(bottom: 30),
                child: Image.asset(
                  'assets/icon-logo.png',
                  width: 150,
                ),
              ),

              // Title
              const Text(
                'Mobile App',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 30),

              // Username Field
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Username',
                    style: TextStyle(
                      color: Color(0xFFaaaaaa),
                    ),
                  ),
                  const SizedBox(height: 8),
                  TextField(
                    controller: _usernameCtrl,
                    decoration: InputDecoration(
                      filled: true,
                      fillColor: const Color(0xFF2d2d2d),
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(4),
                        borderSide: const BorderSide(color: Color(0xFF333333)),
                      ),
                      contentPadding: const EdgeInsets.all(12),
                    ),
                    style: const TextStyle(color: Colors.white),
                  ),
                ],
              ),
              const SizedBox(height: 20),

              // Password Field
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Password',
                    style: TextStyle(
                      color: Color(0xFFaaaaaa),
                    ),
                  ),
                  const SizedBox(height: 8),
                  TextField(
                    obscureText: true,
                    controller: _passwordCtrl,
                    decoration: InputDecoration(
                      filled: true,
                      fillColor: const Color(0xFF2d2d2d),
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(4),
                        borderSide: const BorderSide(color: Color(0xFF333333)),
                      ),
                      contentPadding: const EdgeInsets.all(12),
                    ),
                    style: const TextStyle(color: Colors.white),
                  ),
                ],
              ),
              const SizedBox(height: 20),

              // Login Button
              if (_errorMessage.isNotEmpty)
                Text(
                  _errorMessage,
                  style: const TextStyle(color: Colors.red),
                  textAlign: TextAlign.center,
                ),
              const SizedBox(height: 10),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: _isLoading ? null : () => _handleLogin(context),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF007bff),
                    padding: const EdgeInsets.all(14),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(4),
                    ),
                  ),
                  child: const Text(
                    'Login',
                    style: TextStyle(fontSize: 16),
                  ),
                ),
              ),
              const SizedBox(height: 20),

              // Footer
              const Text(
                'Secure IP Camera Management System',
                style: TextStyle(
                  color: Color(0xFF777777),
                  fontSize: 14,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
