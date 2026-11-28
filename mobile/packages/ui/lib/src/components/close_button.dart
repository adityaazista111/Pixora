import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/icon_button.dart';
import 'package:pixora_ui/src/types.dart';

class PixoraCloseButton extends StatelessWidget {
  final VoidCallback? onPressed;
  final PixoraVariant variant;
  final PixoraColor color;

  const PixoraCloseButton({
    super.key,
    this.onPressed,
    this.color = PixoraColor.primary,
    this.variant = PixoraVariant.ghost,
  });

  @override
  Widget build(BuildContext context) => PixoraIconButton(
    icon: Icons.close,
    color: color,
    variant: variant,
    onPressed: onPressed ?? () => Navigator.of(context).pop(),
  );
}
