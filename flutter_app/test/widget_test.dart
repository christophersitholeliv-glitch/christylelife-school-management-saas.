import 'package:christylelife_school_management/app/app.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('application starts on the foundation shell', (tester) async {
    await tester.pumpWidget(const ChristyleLifeApp());

    expect(find.text('Foundation shell'), findsOneWidget);
  });
}
