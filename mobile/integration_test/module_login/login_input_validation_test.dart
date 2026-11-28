import 'package:flutter_test/flutter_test.dart';
import 'package:pixora_mobile/generated/translations.g.dart';

import '../test_utils/general_helper.dart';

void main() async {
  await PixoraTestHelper.initialize();

  group("Login input validation test", () {
    pixoraWidgetTest("Test leading/trailing whitespace", (tester, helper) async {
      await helper.loginHelper.waitForLoginScreen();
      await helper.loginHelper.acknowledgeNewServerVersion();

      await helper.loginHelper.enterCredentials(email: " demo@pixora.local");

      await tester.pump(const Duration(milliseconds: 300));

      expect(find.text(StaticTranslations.instance.login_form_err_leading_whitespace), findsOneWidget);

      await helper.loginHelper.enterCredentials(email: "demo@pixora.local ");

      await tester.pump(const Duration(milliseconds: 300));

      expect(find.text(StaticTranslations.instance.login_form_err_trailing_whitespace), findsOneWidget);
    });

    pixoraWidgetTest("Test invalid email", (tester, helper) async {
      await helper.loginHelper.waitForLoginScreen();
      await helper.loginHelper.acknowledgeNewServerVersion();

      await helper.loginHelper.enterCredentials(email: "demo.pixora.local");

      await tester.pump(const Duration(milliseconds: 300));

      expect(find.text(StaticTranslations.instance.login_form_err_invalid_email), findsOneWidget);
    });
  });
}
