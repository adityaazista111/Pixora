import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/text_button.dart';
import 'package:pixora_ui/src/previews.dart';
import 'package:pixora_ui/src/types.dart';

void _previewNoop() {}

@PixoraPreview(group: 'TextButton', name: 'Variants')
Widget previewTextButtonVariants() => const Wrap(
  spacing: 12,
  runSpacing: 12,
  children: [
    PixoraTextButton(onPressed: _previewNoop, labelText: 'Filled', expanded: false),
    PixoraTextButton(onPressed: _previewNoop, labelText: 'Ghost', variant: PixoraVariant.ghost, expanded: false),
  ],
);

@PixoraPreview(group: 'TextButton', name: 'With Icons')
Widget previewTextButtonWithIcons() => const Wrap(
  spacing: 12,
  runSpacing: 12,
  children: [
    PixoraTextButton(onPressed: _previewNoop, labelText: 'With Icon', icon: Icons.add, expanded: false),
    PixoraTextButton(
      onPressed: _previewNoop,
      labelText: 'Download',
      icon: Icons.download,
      variant: PixoraVariant.ghost,
      expanded: false,
    ),
  ],
);

@PixoraPreview(group: 'TextButton', name: 'Loading')
Widget previewTextButtonLoading() => PixoraTextButton(
  onPressed: () => Future<void>.delayed(const Duration(seconds: 2)),
  labelText: 'Click me',
  expanded: false,
);

@PixoraPreview(group: 'TextButton', name: 'Disabled')
Widget previewTextButtonDisabled() => const Wrap(
  spacing: 12,
  runSpacing: 12,
  children: [
    PixoraTextButton(onPressed: _previewNoop, labelText: 'Disabled', disabled: true, expanded: false),
    PixoraTextButton(
      onPressed: _previewNoop,
      labelText: 'Disabled Ghost',
      variant: PixoraVariant.ghost,
      disabled: true,
      expanded: false,
    ),
  ],
);
