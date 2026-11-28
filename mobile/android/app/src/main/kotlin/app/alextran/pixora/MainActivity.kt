package app.alextran.pixora

import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.ext.SdkExtensions
import app.alextran.pixora.background.BackgroundEngineLock
import app.alextran.pixora.background.BackgroundWorkerApiImpl
import app.alextran.pixora.background.BackgroundWorkerFgHostApi
import app.alextran.pixora.background.BackgroundWorkerLockApi
import app.alextran.pixora.connectivity.ConnectivityApi
import app.alextran.pixora.connectivity.ConnectivityApiImpl
import app.alextran.pixora.core.HttpClientManager
import app.alextran.pixora.core.PixoraPlugin
import app.alextran.pixora.core.NetworkApiPlugin
import me.albemala.native_video_player.NativeVideoPlayerPlugin
import app.alextran.pixora.images.LocalImageApi
import app.alextran.pixora.images.LocalImagesImpl
import app.alextran.pixora.images.RemoteImageApi
import app.alextran.pixora.images.RemoteImagesImpl
import app.alextran.pixora.passkey.PasskeyPlugin
import app.alextran.pixora.permission.PermissionApi
import app.alextran.pixora.permission.PermissionApiImpl
import app.alextran.pixora.sync.NativeSyncApi
import app.alextran.pixora.sync.NativeSyncApiImpl26
import app.alextran.pixora.sync.NativeSyncApiImpl30
import app.alextran.pixora.viewintent.ViewIntentPlugin
import io.flutter.embedding.android.FlutterFragmentActivity
import io.flutter.embedding.engine.FlutterEngine

class MainActivity : FlutterFragmentActivity() {
  override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
    super.configureFlutterEngine(flutterEngine)
    registerPlugins(this, flutterEngine)
    flutterEngine.plugins.add(PasskeyPlugin())
  }

  override fun onNewIntent(intent: Intent) {
    super.onNewIntent(intent)
    setIntent(intent)
  }

  companion object {
    fun registerPlugins(ctx: Context, flutterEngine: FlutterEngine) {
      HttpClientManager.initialize(ctx)
      NativeVideoPlayerPlugin.dataSourceFactory = HttpClientManager::createDataSourceFactory
      flutterEngine.plugins.add(NetworkApiPlugin())

      val messenger = flutterEngine.dartExecutor.binaryMessenger
      val backgroundEngineLockImpl = BackgroundEngineLock(ctx)
      BackgroundWorkerLockApi.setUp(messenger, backgroundEngineLockImpl)
      val nativeSyncApiImpl =
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.R || SdkExtensions.getExtensionVersion(Build.VERSION_CODES.R) < 1) {
          NativeSyncApiImpl26(ctx)
        } else {
          NativeSyncApiImpl30(ctx)
        }
      val permissionApiImpl = PermissionApiImpl(ctx)
      NativeSyncApi.setUp(messenger, nativeSyncApiImpl)
      PermissionApi.setUp(messenger, permissionApiImpl)
      LocalImageApi.setUp(messenger, LocalImagesImpl(ctx))
      RemoteImageApi.setUp(messenger, RemoteImagesImpl(ctx))

      BackgroundWorkerFgHostApi.setUp(messenger, BackgroundWorkerApiImpl(ctx))
      ConnectivityApi.setUp(messenger, ConnectivityApiImpl(ctx))

      flutterEngine.plugins.add(ViewIntentPlugin())
      flutterEngine.plugins.add(backgroundEngineLockImpl)
      flutterEngine.plugins.add(nativeSyncApiImpl)
      flutterEngine.plugins.add(permissionApiImpl)
    }

    fun cancelPlugins(flutterEngine: FlutterEngine) {
      val nativeApi =
        flutterEngine.plugins.get(NativeSyncApiImpl26::class.java) as PixoraPlugin?
          ?: flutterEngine.plugins.get(NativeSyncApiImpl30::class.java) as PixoraPlugin?
      nativeApi?.detachFromEngine()
      val permissionApi = flutterEngine.plugins.get(PermissionApiImpl::class.java) as PixoraPlugin?
      permissionApi?.detachFromEngine()
    }
  }
}
