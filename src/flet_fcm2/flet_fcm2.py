"""
Firebase Cloud Messaging service for Flet apps.
"""

import json
from typing import Optional, Callable, Any
import flet as ft


@ft.control("FletFCM")
class FletFCM(ft.Service):
    """
    Firebase Cloud Messaging service for Flet Android apps.
    
    This service handles FCM token generation and push notifications
    for all app states (foreground, background, terminated).
    
    Usage:
        from flet_fcm2 import FletFCM
        
        # Initialize with your Firebase config
        fcm = FletFCM(
            project_id="your-project-id",
            app_id="your-app-id",
            api_key="your-api-key",
            project_number="your-project-number"
        )
        
        # Get FCM token
        token = await fcm.get_fcm_token()
    """
    
    # Firebase configuration (from google-services.json)
    project_id: str
    app_id: str
    api_key: str
    project_number: str
    storage_bucket: Optional[str] = None
    
    # Callback for token refresh
    on_token_refresh: Optional[ft.EventHandler[str]] = None
    
    def __init__(
        self,
        project_id: str,
        app_id: str,
        api_key: str,
        project_number: str,
        storage_bucket: Optional[str] = None,
        on_token_refresh: Optional[Callable[[str], Any]] = None,
        **kwargs
    ):
        """
        Initialize FCM service with Firebase configuration.
        
        Args:
            project_id: Firebase project ID (from google-services.json)
            app_id: Mobile SDK app ID (from google-services.json)
            api_key: API key (from google-services.json)
            project_number: Project number/sender ID (from google-services.json)
            storage_bucket: Storage bucket URL (optional, from google-services.json)
            on_token_refresh: Callback when FCM token is refreshed
        """
        super().__init__(**kwargs)
        self.project_id = project_id
        self.app_id = app_id
        self.api_key = api_key
        self.project_number = project_number
        self.storage_bucket = storage_bucket
        if on_token_refresh:
            self.on_token_refresh = on_token_refresh
    
    async def get_fcm_token(self) -> Optional[str]:
        """
        Get the FCM registration token.
        
        This token should be sent to your backend server to send
        push notifications to this device.
        
        Returns:
            The FCM token string, or None if unavailable.
        
        Usage:
            token = await fcm.get_fcm_token()
            if token:
                # Send token to your backend
                await send_to_backend(token)
        """
        return await self._invoke_method("get_fcm_token")
    
    async def request_permissions(self) -> bool:
        """
        Request notification permissions (required for Android 13+).
        
        Returns:
            True if permissions granted, False otherwise.
        """
        return await self._invoke_method("request_permissions")
    
    async def has_permissions(self) -> bool:
        """
        Check if notification permissions are granted.
        
        Returns:
            True if permissions granted, False otherwise.
        """
        return await self._invoke_method("has_permissions")
    
    async def subscribe_to_topic(self, topic: str) -> bool:
        """
        Subscribe the device to a topic for group messaging.
        
        Args:
            topic: Topic name (e.g., "news", "updates")
            
        Returns:
            True if subscription successful, False otherwise.
        """
        return await self._invoke_method("subscribe_to_topic", {"topic": topic})
    
    async def unsubscribe_from_topic(self, topic: str) -> bool:
        """
        Unsubscribe the device from a topic.
        
        Args:
            topic: Topic name to unsubscribe from
            
        Returns:
            True if unsubscription successful, False otherwise.
        """
        return await self._invoke_method("unsubscribe_from_topic", {"topic": topic})
    
    async def delete_token(self) -> bool:
        """
        Delete the current FCM token.
        
        This is useful for logout scenarios. A new token will be
        generated on the next get_fcm_token() call.
        
        Returns:
            True if deletion successful, False otherwise.
        """
        return await self._invoke_method("delete_token")
