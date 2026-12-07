class AppConfig {
  const AppConfig({
    required this.appName,
    required this.apiBaseUrl,
    required this.environment,
  });

  static const current = AppConfig(
    appName: String.fromEnvironment(
      'APP_NAME',
      defaultValue: 'ChristyleLife School Management',
    ),
    apiBaseUrl: String.fromEnvironment(
      'API_BASE_URL',
      defaultValue: 'http://127.0.0.1:8000',
    ),
    environment: String.fromEnvironment('APP_ENV', defaultValue: 'development'),
  );

  final String appName;
  final String apiBaseUrl;
  final String environment;
}
