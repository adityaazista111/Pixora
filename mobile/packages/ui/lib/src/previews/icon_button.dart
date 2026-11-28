import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/icon_button.dart';
import 'package:pixora_ui/src/previews.dart';
import 'package:pixora_ui/src/types.dart';

void _previewNoop() {}

@PixoraPreview(group: 'IconButton', name: 'Variants')
Widget previewIconButtonVariants() => const Wrap(
      spacing: 12,
      runSpacing: 12,
      children: [
        PixoraIconButton(icon: Icons.add, onPressed: _previewNoop),
        PixoraIconButton(icon: Icons.edit, onPressed: _previewNoop, variant: PixoraVariant.ghost),
      ],
    );

@PixoraPreview(group: 'IconButton', name: 'Colors')
Widget previewIconButtonColors() => const Wrap(
      spacing: 12,
      runSpacing: 12,
      children: [
        PixoraIconButton(icon: Icons.favorite, onPressed: _previewNoop),
        PixoraIconButton(icon: Icons.delete, onPressed: _previewNoop, color: PixoraColor.secondary),
      ],
    );

@PixoraPreview(group: 'IconButton', name: 'Disabled')
Widget previewIconButtonDisabled() => const Wrap(
      spacing: 12,
      runSpacing: 12,
      children: [
        PixoraIconButton(icon: Icons.settings, onPressed: _previewNoop, disabled: true),
        PixoraIconButton(
          icon: Icons.settings,
          onPressed: _previewNoop,
          disabled: true,
          variant: PixoraVariant.ghost,
        ),
      ],
    );
