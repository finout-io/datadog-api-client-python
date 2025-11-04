"""
Update email notification channel returns "OK" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi
from datadog_api_client.v2.model.email import Email
from datadog_api_client.v2.model.email_attributes import EmailAttributes
from datadog_api_client.v2.model.email_data import EmailData
from datadog_api_client.v2.model.email_type import EmailType
from datetime import datetime
from dateutil.tz import tzutc

body = Email(
    data=EmailData(
        attributes=EmailAttributes(
            active=True,
            address="john.doe@datadoghq.com",
            alias="",
            blocked=False,
            created_at=datetime(2024, 4, 16, 23, 38, 50, 388642, tzinfo=tzutc()),
            formats=[
                "html",
            ],
            modified_at=datetime(2024, 4, 16, 23, 38, 50, 388642, tzinfo=tzutc()),
        ),
        id="45cd9fe5-dd96-42ad-83de-2242ea9f6efd",
        type=EmailType.EMAILS,
    ),
)

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    response = api_instance.update_user_email_notification_channel(
        user_id="00000000-0000-0000-0000-000000000000", email_id="45bb8fe5-dd96-42ad-83de-2241ea9f6ffc", body=body
    )

    print(response)
