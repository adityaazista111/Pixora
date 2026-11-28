import 'package:hooks_riverpod/hooks_riverpod.dart';
import 'package:pixora_mobile/providers/infrastructure/settings.provider.dart';
import 'package:pixora_mobile/theme/color_scheme.dart';
import 'package:pixora_mobile/theme/dynamic_theme.dart';
import 'package:pixora_mobile/theme/theme_data.dart';

// Provider for current selected theme
final pixoraThemeProvider = StateProvider<PixoraTheme>((ref) {
  final themeConfig = ref.watch(appConfigProvider.select((config) => config.theme));

  final PixoraTheme? dynamicTheme = DynamicTheme.theme;
  final currentTheme = (themeConfig.dynamicTheme && dynamicTheme != null)
      ? dynamicTheme
      : themeConfig.primaryColor.themeOfPreset;

  return themeConfig.colorfulInterface ? currentTheme : decolorizeSurfaces(theme: currentTheme);
});
