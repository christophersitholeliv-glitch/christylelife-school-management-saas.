import 'package:flutter/widgets.dart';

import '../features/home/presentation/home_screen.dart';

class AppRouter {
  static const initialRoute = '/';

  static final routes = <String, WidgetBuilder>{
    initialRoute: (_) => const HomeScreen(),
  };
}
