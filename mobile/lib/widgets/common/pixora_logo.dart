import 'package:flutter/material.dart';

class PixoraLogo extends StatelessWidget {
  final double size;

  const PixoraLogo({super.key, this.size = 100});

  @override
  Widget build(BuildContext context) {
    return Image(
      image: const AssetImage('assets/pixora-logo.png'),
      width: size,
      filterQuality: FilterQuality.high,
      isAntiAlias: true,
    );
  }
}
