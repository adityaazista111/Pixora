import 'package:hooks_riverpod/hooks_riverpod.dart';
import 'package:pixora_mobile/domain/services/store.service.dart';

final storeServiceProvider = Provider((_) => StoreService.I);
