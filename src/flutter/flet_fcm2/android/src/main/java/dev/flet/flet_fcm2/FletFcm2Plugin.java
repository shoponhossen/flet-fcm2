package dev.flet.flet_fcm2;

import android.content.Context;
import io.flutter.embedding.engine.plugins.FlutterPlugin;

/**
 * Flet FCM2 Android Plugin
 * 
 * This plugin class is required for Flutter to recognize this as an Android plugin.
 * The actual FCM functionality is handled by the firebase_messaging package.
 */
public class FletFcm2Plugin implements FlutterPlugin {
    
    @Override
    public void onAttachedToEngine(FlutterPlugin.FlutterPluginBinding binding) {
        // FCM is handled by firebase_messaging package
        // This plugin just ensures proper Android integration
    }

    @Override
    public void onDetachedFromEngine(FlutterPlugin.FlutterPluginBinding binding) {
        // Cleanup if needed
    }
}
