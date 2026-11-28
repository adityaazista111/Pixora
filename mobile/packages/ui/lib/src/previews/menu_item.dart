import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/menu_item.dart';
import 'package:pixora_ui/src/previews.dart';

void _previewNoop() {}

@PixoraPreview(group: 'MenuItem', name: 'Default')
Widget previewMenuItemDefault() => const Column(
  mainAxisSize: MainAxisSize.min,
  children: [
    PixoraMenuItem(onPressed: _previewNoop, icon: Icons.info_outline, label: 'Info'),
    PixoraMenuItem(onPressed: _previewNoop, icon: Icons.help_outline_rounded, label: 'Troubleshoot'),
    PixoraMenuItem(onPressed: _previewNoop, icon: Icons.cast_rounded, label: 'Cast'),
  ],
);

@PixoraPreview(group: 'MenuItem', name: 'Disabled')
Widget previewMenuItemDisabled() =>
    const PixoraMenuItem(onPressed: _previewNoop, icon: Icons.delete_outline_rounded, label: 'Delete', disabled: true);
