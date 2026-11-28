import 'package:flutter/services.dart';
import 'package:pixora_ui/src/components/text_input.dart';

/// An PixoraTextInput customized for receiving email addresses
class PixoraEmailInput extends PixoraTextInput {
  const PixoraEmailInput({
    super.key,
    super.controller,
    super.focusNode,
    super.label,
    super.hintText,
    super.validator,
    super.onSubmit,
    super.keyboardAction,
    super.suffixIcon,
    super.enabled,
    super.autofocus,
    super.autovalidateMode,
  }) : super(
         keyboardType: .emailAddress,
         autofillHints: const [AutofillHints.email],
         autocorrect: false,
         smartDashesType: .disabled,
         smartQuotesType: .disabled,
       );
}
