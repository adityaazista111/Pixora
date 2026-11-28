import 'package:flutter/material.dart';
import 'package:pixora_ui/src/color_override.dart';
import 'package:pixora_ui/src/translation.dart';

extension TranslationHelper on BuildContext {
  PixoraTranslations get translations => PixoraTranslationProvider.of(this);
}

extension ColorHelper on BuildContext {
  Color? get colorOverride => PixoraColorOverride.maybeOf(this);
}
