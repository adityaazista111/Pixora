/// Base class which is used to check if an Exception is a custom exception
sealed class PixoraErrors {
  const PixoraErrors();
}

class NoResponseDtoError extends PixoraErrors implements Exception {
  const NoResponseDtoError();

  @override
  String toString() => "Response Dto is null";
}
