# flet-fcm2

Firebase Cloud Messaging extension for Flet apps (Android only).

## Features

- Get FCM registration tokens for push notifications
- Handle notifications in all app states (foreground, background, terminated)
- Subscribe/unsubscribe to topics
- Automatic token refresh handling
- No `google-services.json` file required - pass config programmatically

## Installation

```bash
pip install flet-fcm2
```

Add to your app's `pyproject.toml`:

```toml
[project]
dependencies = ["flet>=1.0.0", "flet-fcm2"]

[tool.flet.android.permission]
"android.permission.POST_NOTIFICATIONS" = true
"android.permission.INTERNET" = true
"android.permission.ACCESS_NETWORK_STATE" = true
"android.permission.RECEIVE_BOOT_COMPLETED" = true
```

## Usage

```python
import flet as ft
from flet_fcm2 import FletFCM

def main(page: ft.Page):
    # Initialize FCM with your Firebase config
    fcm = FletFCM(
        project_id="your-project-id",
        app_id="1:123456789:android:abcdef123456",
        api_key="AIzaSy...",
        project_number="123456789",
        storage_bucket="your-project.appspot.com",  # optional
    )
    
    async def on_login_success():
        # Request permissions (Android 13+)
        if not await fcm.request_permissions():
            print("Notification permission denied")
            return
        
        # Get FCM token
        token = await fcm.get_fcm_token()
        if token:
            print(f"FCM Token: {token}")
            # Send token to your backend
            # await api.send_device_token(token)
    
    # Call this when user logs in
    page.on_login = on_login_success

ft.run(main)
```

## Configuration

Get these values from your `google-services.json` file:

| Parameter | JSON Path | Example |
|-----------|-----------|---------|
| `project_id` | `project_info.project_id` | `"my-project"` |
| `app_id` | `client[0].client_info.mobilesdk_app_id` | `"1:123:android:abc"` |
| `api_key` | `client[0].api_key[0].current_key` | `"AIzaSy..."` |
| `project_number` | `project_info.project_number` | `"123456789"` |
| `storage_bucket` | `project_info.storage_bucket` | `"my-project.appspot.com"` |

## API Reference

### FletFCM

```python
fcm = FletFCM(
    project_id: str,      # Required
    app_id: str,          # Required
    api_key: str,         # Required
    project_number: str,  # Required
    storage_bucket: str,  # Optional
)
```

#### Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `get_fcm_token()` | `str \| None` | Get FCM registration token |
| `request_permissions()` | `bool` | Request notification permission (Android 13+) |
| `has_permissions()` | `bool` | Check if permissions are granted |
| `subscribe_to_topic(topic)` | `bool` | Subscribe to a topic |
| `unsubscribe_from_topic(topic)` | `bool` | Unsubscribe from a topic |
| `delete_token()` | `bool` | Delete current token (useful for logout) |

## Sending Notifications from Django

```python
from firebase_admin import messaging, credentials
import firebase_admin

# Initialize (once)
cred = credentials.Certificate('service-account.json')
firebase_admin.initialize_app(cred)

# Send to specific device
message = messaging.Message(
    notification=messaging.Notification(
        title='New Message',
        body='You have a new message!'
    ),
    token=device_fcm_token
)
messaging.send(message)

# Send to topic
message = messaging.Message(
    notification=messaging.Notification(
        title='Broadcast',
        body='Message to all subscribers'
    ),
    topic='news'
)
messaging.send(message)
```

## Build Instructions

```bash
# Build APK
flet build apk -v

# Install
adb install -r build/flutter/build/app/outputs/flutter-apk/app-release.apk
```

## Requirements

- Python 3.11+
- Flet 1.0+
- Android API 21+ (Android 5.0+)
- Firebase project with Cloud Messaging enabled

## Why no google-services.json?

Passing Firebase config programmatically solves CI/CD issues where the `google-services.json` file may not be accessible or Gradle cannot locate it. This approach:

- Works with GitHub Actions and other CI systems
- Allows configuration from environment variables
- Enables multi-environment support without file swapping

## License

MIT
