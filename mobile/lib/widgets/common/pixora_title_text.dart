import 'package:flutter/material.dart';
import 'package:pixora_mobile/extensions/build_context_extensions.dart';

class PixoraTitleText extends StatelessWidget {
  final double fontSize;

  const PixoraTitleText({super.key, this.fontSize = 48});

  @override
  Widget build(BuildContext context) {
    return Image(
      image: AssetImage(context.isDarkTheme ? 'assets/pixora-text-dark.png' : 'assets/pixora-text-light.png'),
      width: fontSize * 4,
      filterQuality: FilterQuality.high,
      color: context.primaryColor,
    );
  }
}
