import 'package:flutter/material.dart';

import '../core/config/app_config.dart';
import 'router.dart';
import 'theme/app_theme.dart';

class ChristyleLifeApp extends StatelessWidget {
  const ChristyleLifeApp({super.key, this.config = AppConfig.current});

  final AppConfig config;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: config.appName,
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light,
      initialRoute: AppRouter.initialRoute,
      routes: AppRouter.routes,
    );
  }
}
