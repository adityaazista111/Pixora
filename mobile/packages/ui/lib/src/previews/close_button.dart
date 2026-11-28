import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/close_button.dart';
import 'package:pixora_ui/src/previews.dart';
import 'package:pixora_ui/src/types.dart';

void _previewNoop() {}

@PixoraPreview(group: 'CloseButton', name: 'Variants')
Widget previewCloseButtonVariants() => const Wrap(
      spacing: 12,
      runSpacing: 12,
      children: [
        PixoraCloseButton(onPressed: _previewNoop),
        PixoraCloseButton(onPressed: _previewNoop, variant: PixoraVariant.filled),
      ],
    );

@PixoraPreview(group: 'CloseButton', name: 'Colors')
Widget previewCloseButtonColors() => const Wrap(
      spacing: 12,
      runSpacing: 12,
      children: [
        PixoraCloseButton(onPressed: _previewNoop),
        PixoraCloseButton(onPressed: _previewNoop, color: PixoraColor.secondary),
      ],
    );
