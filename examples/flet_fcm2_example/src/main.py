import flet as ft
from flet_fcm2 import FletFCM


def main(page: ft.Page):
    page.title = "FCM2 Demo"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Initialize FCM with your Firebase config from google-services.json
    fcm = FletFCM(
        project_id="fcbd-test",
        app_id="1:116032474233:android:80069e09d19dd1c54498a8",
        api_key="AIzaSyABhp5O70qK2KdtlpZuzXe54Nyw2Vxnpyg",
        project_number="116032474233",
        storage_bucket="fcbd-test.firebasestorage.app",
    )

    token_text = ft.Text(value="Token: Not retrieved yet", selectable=True)
    status_text = ft.Text(value="Status: Ready")

    async def get_token_click(e):
        status_text.value = "Status: Getting token..."
        page.update()

        # Request permissions first (Android 13+)
        has_permission = await fcm.request_permissions()
        if not has_permission:
            status_text.value = "Status: Permission denied"
            page.update()
            return

        # Get FCM token
        token = await fcm.get_fcm_token()
        if token:
            token_text.value = f"Token: {token}"
            status_text.value = "Status: Token retrieved successfully!"
            print(f"FCM Token: {token}")
            # TODO: Send this token to your backend server
        else:
            status_text.value = "Status: Failed to get token"
        page.update()

    async def check_permissions_click(e):
        has_permission = await fcm.has_permissions()
        status_text.value = f"Status: Permissions {'granted' if has_permission else 'not granted'}"
        page.update()

    page.add(
        ft.Column(
            [
                ft.Text("Firebase Cloud Messaging Demo", size=24, weight=ft.FontWeight.BOLD),
                ft.SizedBox(height=20),
                ft.ElevatedButton("Get FCM Token", on_click=get_token_click),
                ft.ElevatedButton("Check Permissions", on_click=check_permissions_click),
                ft.SizedBox(height=20),
                token_text,
                ft.SizedBox(height=10),
                status_text,
                ft.SizedBox(height=30),
                ft.Text(
                    "Instructions:\n"
                    "1. Click 'Get FCM Token'\n"
                    "2. Copy the token\n"
                    "3. Send notification from your backend using this token\n"
                    "4. Notification will appear in system tray",
                    size=12,
                    color=ft.Colors.GREY_700,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )


ft.run(main)
