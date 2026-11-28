import 'package:flutter/widgets.dart';
import 'package:pixora_mobile/utils/cache/custom_image_cache.dart';

final class PixoraWidgetsBinding extends WidgetsFlutterBinding {
  @override
  ImageCache createImageCache() => CustomImageCache();
}
