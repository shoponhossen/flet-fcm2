# Flet FCM2 Example

This example demonstrates how to use the `flet-fcm2` extension for Firebase Cloud Messaging in a Flet app.

## Setup

1. Update the Firebase configuration in `main.py` with your own values from your `google-services.json` file.

2. Build the app for Android:
   ```bash
   flet build apk -v
   ```

3. Install on your device:
   ```bash
   adb install -r build/flutter/build/app/outputs/flutter-apk/app-release.apk
   ```

## Testing Notifications

1. Open the app and tap "Get FCM Token"
2. Copy the displayed token
3. Send a test notification from your backend or Firebase Console
4. The notification should appear in your device's notification tray

## Sending Test Notification (Django Backend Example)

```python
from firebase_admin import messaging
import firebase_admin

# Initialize Firebase Admin SDK (do this once)
cred = firebase_admin.credentials.Certificate('path/to/service-account.json')
firebase_admin.initialize_app(cred)

# Send notification
message = messaging.Message(
    notification=messaging.Notification(
        title='Test Notification',
        body='This is a test message from Django!'
    ),
    token='THE_FCM_TOKEN_FROM_APP'
)

response = messaging.send(message)
print(f'Sent message: {response}')
```

## Notes

- Notifications work in all app states: foreground, background, and terminated
- The app must be built as an APK to work (won't work in desktop preview)
- Android 13+ requires runtime notification permission
