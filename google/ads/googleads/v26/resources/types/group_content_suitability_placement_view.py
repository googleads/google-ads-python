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

from google.ads.googleads.v26.enums.types import (
    placement_type as gage_placement_type,
)


__protobuf__ = proto.module(
    package="google.ads.googleads.v26.resources",
    marshal="google.ads.googleads.v26",
    manifest={
        "GroupContentSuitabilityPlacementView",
    },
)


class GroupContentSuitabilityPlacementView(proto.Message):
    r"""A view for reviewing content suitability across placements where
    your ads showed, aggregated at the group level (website domains,
    mobile applications, and YouTube channels).

    This view returns impressions only. Unlike ``group_placement_view``,
    it is designed for brand safety and content suitability review and
    includes both targetable and non-targetable placements where your
    ads served, such as website domains on the Search Partners Network
    and channels of adjacent organic videos on feed surfaces like
    YouTube Shorts (where both the preceding and following placements
    may be reported).

    For a more granular breakdown by specific webpage URLs and YouTube
    videos, use ``detail_content_suitability_placement_view``.
    Low-traffic placements that do not meet minimum impression or
    interaction thresholds may be excluded.

    Attributes:
        resource_name (str):
            Output only. The resource name of the group content
            suitability placement view. Group content suitability
            placement view resource names have the form:

            ``customers/{customer_id}/groupContentSuitabilityPlacementViews/{placement_fingerprint}``
        display_name (str):
            Output only. The human-readable display name of the
            placement: domain name for websites (for example,
            ``example.com``), channel name for YouTube channels (for
            example, ``My Channel Name``), or localized app name for
            mobile applications (for example, ``Example App``).
        placement (str):
            Output only. The group-level placement identifier: website
            domain for websites (for example, ``example.com``), mobile
            application ID for mobile apps (for example,
            ``mobileapp::2-com.example.app``), or YouTube channel ID for
            YouTube channels (for example,
            ``UCL8ZULXASCc1I_oaOT0NaOQ``).
        placement_type (google.ads.googleads.v26.enums.types.PlacementTypeEnum.PlacementType):
            Output only. The type of the placement, such as ``WEBSITE``,
            ``YOUTUBE_CHANNEL``, or ``MOBILE_APPLICATION``.
        target_url (str):
            Output only. URL of the placement. This is a historical
            reporting field and does not indicate a targeting rule or
            guarantee that ads will serve on this URL in the future.
            Examples: website domain for websites (for example,
            ``example.com``), app store link for mobile apps (for
            example,
            ``https://play.google.com/store/apps/details?id=com.example.app``
            or ``https://itunes.apple.com/us/app/id123456789``), or
            YouTube channel URL for YouTube channels (for example,
            ``youtube.com/channel/UCL8ZULXASCc1I_oaOT0NaOQ``).
    """

    resource_name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    display_name: str = proto.Field(
        proto.STRING,
        number=2,
    )
    placement: str = proto.Field(
        proto.STRING,
        number=3,
    )
    placement_type: gage_placement_type.PlacementTypeEnum.PlacementType = (
        proto.Field(
            proto.ENUM,
            number=4,
            enum=gage_placement_type.PlacementTypeEnum.PlacementType,
        )
    )
    target_url: str = proto.Field(
        proto.STRING,
        number=5,
    )


__all__ = tuple(sorted(__protobuf__.manifest))
