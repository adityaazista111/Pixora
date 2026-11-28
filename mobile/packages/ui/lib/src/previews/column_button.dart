import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/column_button.dart';
import 'package:pixora_ui/src/previews.dart';

void _previewNoop() {}

@PixoraPreview(group: 'ColumnButton', name: 'Default')
Widget previewColumnButtonDefault() => const Wrap(
  spacing: 12,
  runSpacing: 12,
  children: [
    PixoraColumnButton(onPressed: _previewNoop, icon: Icons.favorite_border_rounded, label: 'Favorite'),
    PixoraColumnButton(onPressed: _previewNoop, icon: Icons.archive_outlined, label: 'Archive'),
    PixoraColumnButton(onPressed: _previewNoop, icon: Icons.delete_outline_rounded, label: 'Delete'),
  ],
);

@PixoraPreview(group: 'ColumnButton', name: 'Loading')
Widget previewColumnButtonLoading() => PixoraColumnButton(
  onPressed: () => Future<void>.delayed(const .new(seconds: 2)),
  icon: Icons.download,
  label: 'Download',
);

@PixoraPreview(group: 'ColumnButton', name: 'Disabled')
Widget previewColumnButtonDisabled() =>
    const PixoraColumnButton(onPressed: _previewNoop, icon: Icons.ios_share_rounded, label: 'Share', disabled: true);
