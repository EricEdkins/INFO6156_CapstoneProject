import 'package:flutter/material.dart';
import 'package:flutter_application_camara_1_capstone/login.dart';

void main() => runApp(const MyApp());

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) => MaterialApp(
        home: const LoginPage(),
        debugShowCheckedModeBanner: false,
      );
}
