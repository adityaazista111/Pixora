import 'package:flutter/material.dart';
import 'package:flutter/widget_previews.dart';
import 'package:pixora_ui/src/theme.dart';

const ColorScheme _lightColorScheme = ColorScheme.light(
  primary: Color(0xFF4250AF),
  onPrimary: Colors.white,
  primaryContainer: Color(0xFFD4D6F0),
  onPrimaryContainer: Color(0xFF181E44),
  secondary: Color(0xFF737373),
  onSecondary: Colors.white,
  error: Color(0xFFE53E3E),
  onError: Colors.white,
  surface: Color(0xFFFAFAFA),
  onSurface: Color(0xFF1A1C1E),
  surfaceContainerHighest: Color(0xFFE3E4E8),
  outline: Color(0xFFD1D3D9),
  outlineVariant: Color(0xFFD4D4D4),
);

const ColorScheme _darkColorScheme = ColorScheme.dark(
  primary: Color(0xFFACCBFA),
  onPrimary: Color(0xFF0F1433),
  primaryContainer: Color(0xFF616D94),
  onPrimaryContainer: Color(0xFFD4D6F0),
  secondary: Color(0xFFC4C6D0),
  onSecondary: Color(0xFF2E3042),
  error: Color(0xFFE88080),
  onError: Color(0xFF0F1433),
  surface: Color(0xFF0A0A0A),
  onSurface: Color(0xFFE3E3E6),
  surfaceContainerHighest: Color(0xFF262626),
  outline: Color(0xFF8E9099),
  outlineVariant: Color(0xFF43464F),
);

final class _PixoraPreviewThemeData extends PreviewThemeData {
  const _PixoraPreviewThemeData();

  @override
  Widget apply(BuildContext context, Widget child) => Theme(
    data: ThemeData(
      colorScheme: MediaQuery.platformBrightnessOf(context) == Brightness.dark ? _darkColorScheme : _lightColorScheme,
    ),
    child: child,
  );
}

PreviewThemeData pixoraPreviewTheme() => const _PixoraPreviewThemeData();

Widget pixoraPreviewWrapper(Widget child) {
  return Builder(
    builder: (context) => PixoraThemeProvider(
      colorScheme: Theme.of(context).colorScheme,
      child: Scaffold(
        backgroundColor: Theme.of(context).colorScheme.surface,
        body: Padding(
          padding: const EdgeInsets.all(16),
          child: Align(alignment: Alignment.topLeft, child: child),
        ),
      ),
    ),
  );
}

final class PixoraPreview extends Preview {
  const PixoraPreview({super.name, super.group, super.size, super.textScaleFactor})
    : super(theme: pixoraPreviewTheme, wrapper: pixoraPreviewWrapper);
}
