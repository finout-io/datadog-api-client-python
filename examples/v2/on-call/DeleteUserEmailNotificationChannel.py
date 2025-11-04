"""
Delete email notification channel returns "No Content" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    api_instance.delete_user_email_notification_channel(
        user_id="00000000-0000-0000-0000-000000000000",
        email_id="45bb8fe5-dd96-42ad-83de-2241ea9f6ffc",
    )
