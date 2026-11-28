import 'dart:async';

import 'package:flutter/material.dart';
import 'package:pixora_ui/pixora_ui.dart';
import 'package:pixora_ui/src/internal.dart';

class PixoraFormController extends ChangeNotifier {
  PixoraFormController({this.onSubmit});

  FutureOr<void> Function()? onSubmit;
  final formKey = GlobalKey<FormState>();

  bool _isDisposed = false;
  bool _isLoading = false;
  bool get isLoading => _isLoading;

  @override
  void dispose() {
    _isDisposed = true;
    super.dispose();
  }

  Future<void> submit() async {
    if (_isLoading) {
      return;
    }
    if (!(formKey.currentState?.validate() ?? false)) {
      return;
    }

    _isLoading = true;
    notifyListeners();
    try {
      await onSubmit?.call();
    } finally {
      _isLoading = false;
      if (!_isDisposed) {
        notifyListeners();
      }
    }
  }
}

class PixoraForm extends StatefulWidget {
  final FutureOr<void> Function()? onSubmit;
  final Widget Function(BuildContext context, PixoraFormController form) builder;
  final String? submitText;
  final IconData? submitIcon;

  const PixoraForm({super.key, this.onSubmit, this.submitText, this.submitIcon, required this.builder});

  @override
  State<PixoraForm> createState() => _PixoraFormState();
}

class _PixoraFormState extends State<PixoraForm> {
  late final PixoraFormController _controller;

  @override
  void initState() {
    super.initState();
    _controller = PixoraFormController(onSubmit: widget.onSubmit);
  }

  @override
  void didUpdateWidget(PixoraForm oldWidget) {
    super.didUpdateWidget(oldWidget);
    _controller.onSubmit = widget.onSubmit;
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final submitText = widget.submitText ?? context.translations.submit;
    return Form(
      key: _controller.formKey,
      child: Column(
        spacing: PixoraSpacing.md,
        children: [
          widget.builder(context, _controller),
          ListenableBuilder(
            listenable: _controller,
            builder: (context, _) => PixoraTextButton(
              labelText: submitText,
              icon: widget.submitIcon,
              variant: .filled,
              loading: _controller.isLoading,
              onPressed: _controller.submit,
              disabled: _controller.onSubmit == null,
            ),
          ),
        ],
      ),
    );
  }
}
