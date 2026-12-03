import 'package:flutter_test/flutter_test.dart';
import 'package:tip_calculator/provider/tip_provider.dart';

void main() {
  late TipProvider tip;

  setUp(() => tip = TipProvider()..billAmount = 2150);
  tearDown(() => tip.dispose());

  test('calculates tip and total in cents', () {
    expect(tip.tipPercent, 20);
    expect(tip.tipAmount, 430);
    expect(tip.billTotal, 2580);
  });

  test('rounds the tip up independently of the bill', () {
    tip.roundTipAmountToNearest(100);
    expect(tip.tipAmount, 500);
    expect(tip.billTotal, 2650);
  });

  test('rounds the total up by changing the tip', () {
    tip.roundBillTotalToNearest(100);
    expect(tip.tipAmount, 450);
    expect(tip.billTotal, 2600);
  });

  test('reset clears the bill and restores the default tip', () {
    tip.tipPercent = 25;
    tip.reset();
    expect(tip.billAmount, 0);
    expect(tip.tipPercent, 20);
    expect(tip.billTotal, 0);
  });
}
