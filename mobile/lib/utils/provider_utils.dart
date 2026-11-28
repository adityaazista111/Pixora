import 'package:hooks_riverpod/hooks_riverpod.dart';
import 'package:pixora_mobile/data/server/activity.dart';
import 'package:pixora_mobile/data/server/person.dart';
import 'package:pixora_mobile/providers/infrastructure/search.provider.dart';
import 'package:pixora_mobile/providers/infrastructure/user.provider.dart';
import 'package:pixora_mobile/repositories/album_api_repository.dart';
import 'package:pixora_mobile/repositories/asset_api.repository.dart';
import 'package:pixora_mobile/repositories/partner_api.repository.dart';

void invalidateAllApiRepositoryProviders(WidgetRef ref) {
  ref.invalidate(userApiRepositoryProvider);
  ref.invalidate(activityApiRepositoryProvider);
  ref.invalidate(partnerApiRepositoryProvider);
  ref.invalidate(personApiRepositoryProvider);
  ref.invalidate(assetApiRepositoryProvider);
  ref.invalidate(searchApiRepositoryProvider);

  // Drift
  ref.invalidate(albumApiRepositoryProvider);
}
