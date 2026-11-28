import 'package:flutter/material.dart';

class PixoraTranslations {
  final String submit;
  final String password;
  final String undo;

  const PixoraTranslations({String? submit, String? password, String? undo})
    : submit = submit ?? 'Submit',
      password = password ?? 'Password',
      undo = undo ?? 'Undo';
}

class PixoraTranslationProvider extends InheritedWidget {
  final PixoraTranslations? translations;

  const PixoraTranslationProvider({super.key, this.translations, required super.child});

  static PixoraTranslations of(BuildContext context) {
    final provider = context.dependOnInheritedWidgetOfExactType<PixoraTranslationProvider>();
    return provider?.translations ?? const .new();
  }

  @override
  bool updateShouldNotify(covariant PixoraTranslationProvider oldWidget) {
    return oldWidget.translations != translations;
  }
}
