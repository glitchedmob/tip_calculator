import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';
import 'package:tip_calculator/provider/tip_provider.dart';
import 'package:tip_calculator/screens/calculator.dart';
import 'package:tip_calculator/utils/money.dart';
import 'package:tip_calculator/widgets/bill_amount_input.dart';
import 'package:tip_calculator/widgets/bill_total_expansion_tile.dart';

void main() {
  testWidgets('keypad entry updates the bill and total', (tester) async {
    tester.view.devicePixelRatio = 1;
    tester.view.physicalSize = const Size(500, 950);
    addTearDown(tester.view.resetDevicePixelRatio);
    addTearDown(tester.view.resetPhysicalSize);
    await tester.pumpWidget(
      ChangeNotifierProvider(
        create: (_) => TipProvider(),
        child: const MaterialApp(home: CalculatorScreen()),
      ),
    );

    for (final key in ['2', '1', '5', '0']) {
      await tester.tap(find.widgetWithText(OutlinedButton, key));
      await tester.pump();
    }

    expect(
      find.descendant(
        of: find.byType(BillAmountInput),
        matching: find.text(formatCents(2150)),
      ),
      findsOneWidget,
    );
    expect(
      find.descendant(
        of: find.byType(BillTotalExpansionTile),
        matching: find.text(formatCents(2580)),
      ),
      findsOneWidget,
    );
  });
}
