import 'package:flutter/material.dart';

class AppTheme {
  static final light = ThemeData(
    colorScheme: ColorScheme.fromSeed(
      seedColor: const Color(0xFF143D35),
      brightness: Brightness.light,
    ),
    useMaterial3: true,
  );
}
