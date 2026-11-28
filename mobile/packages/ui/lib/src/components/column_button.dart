import 'dart:async';
import 'dart:core';

import 'package:flutter/material.dart';
import 'package:pixora_ui/src/constants.dart';
import 'package:pixora_ui/src/internal.dart';

class PixoraColumnButton extends StatefulWidget {
  final IconData icon;
  final String label;
  final FutureOr<void> Function() onPressed;
  final FutureOr<void> Function()? onLongPress;
  final bool disabled;
  final bool? loading;

  const PixoraColumnButton({
    super.key,
    required this.icon,
    required this.label,
    required this.onPressed,
    this.onLongPress,
    this.disabled = false,
    this.loading,
  });

  @override
  State<PixoraColumnButton> createState() => _PixoraColumnButtonState();
}

class _PixoraColumnButtonState extends State<PixoraColumnButton> {
  bool _running = false;
  bool get _isLoading => widget.loading ?? _running;
  bool get _isDisabled => widget.disabled || _isLoading;

  Future<void> _runAction(FutureOr<void> Function() action) async {
    setState(() => _running = true);
    try {
      await action();
    } finally {
      if (mounted) {
        setState(() => _running = false);
      }
    }
  }

  VoidCallback? get _onPressed => _isDisabled ? null : () => _runAction(widget.onPressed);

  VoidCallback? get _onLongPress =>
      _isDisabled || widget.onLongPress == null ? null : () => _runAction(widget.onLongPress!);

  @override
  Widget build(BuildContext context) {
    final foreground = context.colorOverride ?? Theme.of(context).colorScheme.onSurface;

    return TextButton(
      onPressed: _onPressed,
      onLongPress: _onLongPress,
      style: TextButton.styleFrom(
        foregroundColor: foreground,
        padding: const .symmetric(horizontal: PixoraSpacing.sm, vertical: PixoraSpacing.md),
        tapTargetSize: .shrinkWrap,
        shape: const RoundedRectangleBorder(borderRadius: .all(.circular(PixoraRadius.xl))),
      ),
      child: ConstrainedBox(
        constraints: const .new(maxWidth: 90),
        child: Column(
          mainAxisSize: .min,
          children: [
            _isLoading
                ? const SizedBox.square(
                    dimension: PixoraIconSize.md,
                    child: CircularProgressIndicator(strokeWidth: PixoraBorderWidth.lg),
                  )
                : Icon(widget.icon, size: PixoraIconSize.md),
            const SizedBox(height: PixoraSpacing.sm),
            Text(
              widget.label,
              maxLines: 2,
              textAlign: .center,
              overflow: .ellipsis,
              style: const .new(fontSize: PixoraTextSize.body, fontWeight: .w500),
            ),
          ],
        ),
      ),
    );
  }
}
