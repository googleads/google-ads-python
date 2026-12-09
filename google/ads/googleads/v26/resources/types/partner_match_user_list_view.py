# -*- coding: utf-8 -*-
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
from __future__ import annotations


import proto  # type: ignore


__protobuf__ = proto.module(
    package="google.ads.googleads.v26.resources",
    marshal="google.ads.googleads.v26",
    manifest={
        "PartnerMatchUserListView",
    },
)


class PartnerMatchUserListView(proto.Message):
    r"""A Partner Match user list view. Provides performance
    statistics, such as impressions and media cost, for the Partner
    Match user lists that data partners provide to the customer and
    that the customer targets. An impression and its cost are
    attributed to every Partner Match user list that contains the
    user who was shown the ad, so summing metrics across user lists
    can count the same impression or cost more than once. Statistics
    are available from October 27, 2026.


    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        resource_name (str):
            Output only. The resource name of the Partner Match user
            list view. Partner Match user list view resource names have
            the form:

            ``customers/{customer_id}/partnerMatchUserListViews/{user_list_id}~{partner_customer_id}``
        user_list (str):
            Output only. The Partner Match user list.

            This field is a member of `oneof`_ ``_user_list``.
        partner_customer_id (int):
            Output only. The customer ID of the data
            partner that provides the user list.

            This field is a member of `oneof`_ ``_partner_customer_id``.
        partner_name (str):
            Output only. The name of the data partner
            that provides the user list.

            This field is a member of `oneof`_ ``_partner_name``.
    """

    resource_name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    user_list: str = proto.Field(
        proto.STRING,
        number=2,
        optional=True,
    )
    partner_customer_id: int = proto.Field(
        proto.INT64,
        number=3,
        optional=True,
    )
    partner_name: str = proto.Field(
        proto.STRING,
        number=4,
        optional=True,
    )


__all__ = tuple(sorted(__protobuf__.manifest))
