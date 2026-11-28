import 'dart:async';

import 'package:flutter/material.dart';
import 'package:pixora_ui/src/constants.dart';
import 'package:pixora_ui/src/internal.dart';

class PixoraMenu extends StatefulWidget {
  final List<Widget> children;
  final MenuAnchorChildBuilder builder;
  final MenuStyle? style;
  final bool consumeOutsideTap;
  final Widget? child;

  const PixoraMenu({
    super.key,
    required this.children,
    required this.builder,
    this.style,
    this.consumeOutsideTap = false,
    this.child,
  });

  @override
  State<PixoraMenu> createState() => _PixoraMenuState();
}

class _PixoraMenuState extends State<PixoraMenu> {
  final _controller = MenuController();

  @override
  Widget build(BuildContext context) {
    return _PixoraMenuScope(
      controller: _controller,
      child: MenuAnchor(
        controller: _controller,
        style: widget.style,
        consumeOutsideTap: widget.consumeOutsideTap,
        menuChildren: widget.children,
        builder: widget.builder,
        child: widget.child,
      ),
    );
  }
}

class _PixoraMenuScope extends InheritedWidget {
  final MenuController controller;

  const _PixoraMenuScope({required this.controller, required super.child});

  static MenuController? maybeOf(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<_PixoraMenuScope>()?.controller;

  @override
  bool updateShouldNotify(_PixoraMenuScope oldWidget) => controller != oldWidget.controller;
}

class PixoraMenuItem extends StatefulWidget {
  final IconData icon;
  final String label;
  final FutureOr<void> Function() onPressed;
  final bool disabled;

  const PixoraMenuItem({
    super.key,
    required this.icon,
    required this.label,
    required this.onPressed,
    this.disabled = false,
  });

  @override
  State<PixoraMenuItem> createState() => _PixoraMenuItemState();
}

class _PixoraMenuItemState extends State<PixoraMenuItem> {
  Future<void> _onPressed(MenuController? controller) async {
    try {
      await widget.onPressed();
    } finally {
      controller?.close();
    }
  }

  @override
  Widget build(BuildContext context) {
    final controller = _PixoraMenuScope.maybeOf(context);
    return MenuItemButton(
      onPressed: widget.disabled ? null : () => _onPressed(controller),
      closeOnActivate: controller == null,
      style: MenuItemButton.styleFrom(
        foregroundColor: context.colorOverride,
        alignment: .centerLeft,
        padding: const .symmetric(horizontal: PixoraSpacing.lg, vertical: PixoraSpacing.md),
      ),
      leadingIcon: Icon(widget.icon, size: PixoraIconSize.sm),
      child: Text(widget.label, style: const .new(fontSize: PixoraTextSize.body)),
    );
  }
}
