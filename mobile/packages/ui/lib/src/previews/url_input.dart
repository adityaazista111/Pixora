import 'package:flutter/material.dart';
import 'package:pixora_ui/src/components/url_input.dart';
import 'package:pixora_ui/src/previews.dart';

@PixoraPreview(group: 'URLInput', name: 'Basic')
Widget previewUrlInput() => const _PreviewUrlInput();

class _PreviewUrlInput extends StatefulWidget {
  const _PreviewUrlInput();

  @override
  State<_PreviewUrlInput> createState() => _PreviewUrlInputState();
}

class _PreviewUrlInputState extends State<_PreviewUrlInput> {
  final _controller = TextEditingController();

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return PixoraURLInput(label: 'Server URL', hintText: 'https://demo.pixora.com', controller: _controller);
  }
}
