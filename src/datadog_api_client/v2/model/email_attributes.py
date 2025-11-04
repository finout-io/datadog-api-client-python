# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class EmailAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "active": (bool,),
            "address": (str,),
            "alias": (str,),
            "blocked": (bool,),
            "created_at": (datetime,),
            "formats": ([str],),
            "modified_at": (datetime,),
        }

    attribute_map = {
        "active": "active",
        "address": "address",
        "alias": "alias",
        "blocked": "blocked",
        "created_at": "created_at",
        "formats": "formats",
        "modified_at": "modified_at",
    }

    def __init__(
        self_,
        active: Union[bool, UnsetType] = unset,
        address: Union[str, UnsetType] = unset,
        alias: Union[str, UnsetType] = unset,
        blocked: Union[bool, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        formats: Union[List[str], UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for an on-call email.

        :param active: Whether the email is currently active.
        :type active: bool, optional

        :param address: Email address.
        :type address: str, optional

        :param alias: Optional display alias for the email.
        :type alias: str, optional

        :param blocked: Whether the email is blocked.
        :type blocked: bool, optional

        :param created_at: Creation time of the email resource.
        :type created_at: datetime, optional

        :param formats: Preferred content formats for notifications.
        :type formats: [str], optional

        :param modified_at: Last modification time of the email resource.
        :type modified_at: datetime, optional
        """
        if active is not unset:
            kwargs["active"] = active
        if address is not unset:
            kwargs["address"] = address
        if alias is not unset:
            kwargs["alias"] = alias
        if blocked is not unset:
            kwargs["blocked"] = blocked
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if formats is not unset:
            kwargs["formats"] = formats
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        super().__init__(kwargs)
