import 'package:flutter/widgets.dart';

class PixoraColorOverride extends InheritedWidget {
  const PixoraColorOverride({super.key, required this.color, required super.child});

  final Color? color;

  static Color? maybeOf(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<PixoraColorOverride>()?.color;

  @override
  bool updateShouldNotify(PixoraColorOverride oldWidget) => color != oldWidget.color;
}
