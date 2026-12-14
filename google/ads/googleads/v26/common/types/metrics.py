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

from typing import MutableSequence

import proto  # type: ignore

from google.ads.googleads.v26.enums.types import interaction_event_type
from google.ads.googleads.v26.enums.types import lift_outcome
from google.ads.googleads.v26.enums.types import quality_score_bucket
from google.ads.googleads.v26.enums.types import reach_metric_state


__protobuf__ = proto.module(
    package="google.ads.googleads.v26.common",
    marshal="google.ads.googleads.v26",
    manifest={
        "Metrics",
        "SearchVolumeRange",
        "ReachMetricInfo",
    },
)


class Metrics(proto.Message):
    r"""Metrics data.

    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        absolute_top_impression_percentage (float):
            Search absolute top impression share is the
            percentage of your Search ad impressions that
            are shown in the absolute top Search position.

            This field is a member of `oneof`_ ``_absolute_top_impression_percentage``.
        active_view_cpm (float):
            Average cost of viewable impressions
            (``active_view_impressions``).

            This field is a member of `oneof`_ ``_active_view_cpm``.
        active_view_ctr (float):
            Active view measurable clicks divided by
            active view viewable impressions.
            This metric is reported only for the Display
            Network.

            This field is a member of `oneof`_ ``_active_view_ctr``.
        active_view_impressions (int):
            A measurement of the number of times your ad
            has become viewable on a Display Network site.

            This field is a member of `oneof`_ ``_active_view_impressions``.
        active_view_measurability (float):
            The ratio of impressions that were eligible
            to be measured by Active View over the number of
            served impressions.

            This field is a member of `oneof`_ ``_active_view_measurability``.
        active_view_measurable_cost_micros (int):
            The cost of the impressions you received that
            were measurable by Active View.

            This field is a member of `oneof`_ ``_active_view_measurable_cost_micros``.
        active_view_measurable_impressions (int):
            The number of times your ads are appearing on
            placements in positions where they can be seen.

            This field is a member of `oneof`_ ``_active_view_measurable_impressions``.
        active_view_viewability (float):
            The percentage of times when your ad appeared
            on an Active View enabled site (measurable
            impressions) and was viewable (viewable
            impressions).

            This field is a member of `oneof`_ ``_active_view_viewability``.
        all_conversions_from_interactions_rate (float):
            All conversions from interactions (as oppose
            to view through conversions) divided by the
            number of ad interactions.

            This field is a member of `oneof`_ ``_all_conversions_from_interactions_rate``.
        all_conversions_value (float):
            The value of all conversions.

            This field is a member of `oneof`_ ``_all_conversions_value``.
        all_conversions_value_by_conversion_date (float):
            The value of all conversions. When this column is selected
            with date, the values in date column means the conversion
            date. Details for the ``by_conversion_date`` columns are
            available at `Understand conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_all_conversions_value_by_conversion_date``.
        all_new_customer_lifetime_value (float):
            All of new customers' lifetime conversion value. If you have
            set up customer acquisition goal at either account level or
            campaign level, this will include the additional conversion
            value from new customers for both biddable and non-biddable
            conversions. If your campaign has adopted the customer
            acquisition goal and selected "bid higher for new
            customers", these values will be included in
            ``all_conversions_value``. See `About customer lifecycle
            goals <https://support.google.com/google-ads/answer/12080169>`__
            for more details.

            This field is a member of `oneof`_ ``_all_new_customer_lifetime_value``.
        all_conversions (float):
            The total number of conversions. This includes all
            conversions regardless of the value of
            include_in_conversions_metric.

            This field is a member of `oneof`_ ``_all_conversions``.
        all_conversions_by_conversion_date (float):
            The total number of conversions. This includes all
            conversions regardless of the value of
            include_in_conversions_metric. When this column is selected
            with date, the values in date column means the conversion
            date. Details for the ``by_conversion_date`` columns are
            available at `Understand conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_all_conversions_by_conversion_date``.
        all_conversions_value_per_cost (float):
            The value of all conversions divided by the
            total cost of ad interactions (such as clicks
            for text ads or views for video ads).

            This field is a member of `oneof`_ ``_all_conversions_value_per_cost``.
        all_conversions_from_click_to_call (float):
            The number of times people clicked the "Call"
            button to call a business during or after
            clicking an ad. This number doesn't include
            whether or not calls were connected, or the
            duration of any calls.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_click_to_call``.
        all_conversions_from_directions (float):
            The number of times people clicked a "Get
            directions" button to navigate to a business
            after clicking an ad.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_directions``.
        all_conversions_from_interactions_value_per_interaction (float):
            The value of all conversions from
            interactions divided by the total number of
            interactions.

            This field is a member of `oneof`_ ``_all_conversions_from_interactions_value_per_interaction``.
        all_conversions_from_menu (float):
            The number of times people clicked a link to
            view a business's menu after clicking an ad.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_menu``.
        all_conversions_from_order (float):
            The number of times people placed an order at
            a business after clicking an ad.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_order``.
        all_conversions_from_other_engagement (float):
            The number of other conversions (for example,
            posting a review or saving a location for a
            business) that occurred after people clicked an
            ad.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_other_engagement``.
        all_conversions_from_store_visit (float):
            Estimated number of times people visited a
            business after clicking an ad.
            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_store_visit``.
        all_conversions_from_store_website (float):
            The number of times people were taken to a
            business's URL after clicking an ad.

            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_all_conversions_from_store_website``.
        auction_insight_search_absolute_top_impression_percentage (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of times the
            ads of another participant showed in the
            absolute top position (Position 1) on the search
            results page. This percentage is computed only
            over the auctions that you appeared in the page.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_absolute_top_impression_percentage``.
        auction_insight_search_impression_share (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of impressions
            that another participant obtained, over the
            total number of impressions that your ads were
            eligible for. Any value below 0.1 is reported as
            0.0999.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_impression_share``.
        auction_insight_search_outranking_share (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of impressions
            that your ads outranked (showed above) another
            participant in the auction, compared to the
            total number of impressions that your ads were
            eligible for.
            Any value below 0.1 is reported as 0.0999.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_outranking_share``.
        auction_insight_search_overlap_rate (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of times
            another participant's ad received an impression
            when your ad also received an impression.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_overlap_rate``.
        auction_insight_search_position_above_rate (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of times
            another participant's ad was shown in a higher
            position than yours, when both of your ads were
            shown at the same page.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_position_above_rate``.
        auction_insight_search_top_impression_percentage (float):
            This metric is part of the Auction Insights
            report, and tells the percentage of times the
            ads of another participant showed adjacent to
            the top organic search results. This percentage
            is computed only over the auctions that you
            appeared in the page.

            This metric is not publicly available.

            This field is a member of `oneof`_ ``_auction_insight_search_top_impression_percentage``.
        average_cost (float):
            The average amount you pay per interaction.
            This amount is the total cost of your ads
            divided by the total number of interactions.

            This field is a member of `oneof`_ ``_average_cost``.
        average_cpc (float):
            The total cost of all clicks divided by the
            total number of clicks received.

            This field is a member of `oneof`_ ``_average_cpc``.
        average_cpe (float):
            The average amount that you've been charged
            for an ad engagement. This amount is the total
            cost of all ad engagements divided by the total
            number of ad engagements.

            This field is a member of `oneof`_ ``_average_cpe``.
        average_cpm (float):
            Average cost-per-thousand impressions (CPM).

            This field is a member of `oneof`_ ``_average_cpm``.
        trueview_average_cpv (float):
            The average amount you pay each time someone
            views your ad. The average CPV is defined by the
            total cost of all ad views divided by the number
            of TrueView views.

            This field is a member of `oneof`_ ``_trueview_average_cpv``.
        average_page_views (float):
            Average number of pages viewed per session.

            This field is a member of `oneof`_ ``_average_page_views``.
        average_time_on_site (float):
            Total duration of all sessions (in seconds) /
            number of sessions. Imported from Google
            Analytics.

            This field is a member of `oneof`_ ``_average_time_on_site``.
        benchmark_average_max_cpc (float):
            An indication of how other advertisers are
            bidding on similar products.

            This field is a member of `oneof`_ ``_benchmark_average_max_cpc``.
        biddable_app_install_conversions (float):
            Number of app installs.

            This field is a member of `oneof`_ ``_biddable_app_install_conversions``.
        biddable_app_post_install_conversions (float):
            Number of in-app actions.

            This field is a member of `oneof`_ ``_biddable_app_post_install_conversions``.
        biddable_cohort_app_post_install_conversions (float):
            Participated in-app actions. The number of in
            app actions that come directly or indirectly
            from the campaign.

            This field is a member of `oneof`_ ``_biddable_cohort_app_post_install_conversions``.
        benchmark_ctr (float):
            An indication on how other advertisers'
            Shopping ads for similar products are performing
            based on the frequency with which people who see
            their ad click on it.

            This field is a member of `oneof`_ ``_benchmark_ctr``.
        bounce_rate (float):
            Percentage of clicks where the user only
            visited a single page on your site. Imported
            from Google Analytics.

            This field is a member of `oneof`_ ``_bounce_rate``.
        clicks (int):
            The number of clicks.

            This field is a member of `oneof`_ ``_clicks``.
        control_clicks (int):
            The number of clicks on the control arm of an experiment.
            The treatment clicks value can be selected by using
            ``clicks``.

            This field is a member of `oneof`_ ``_control_clicks``.
        combined_clicks (int):
            The number of times your ad or your site's listing in the
            unpaid results was clicked. See `About measuring paid and
            organic search
            results <https://support.google.com/google-ads/answer/3097241>`__.

            This field is a member of `oneof`_ ``_combined_clicks``.
        combined_clicks_per_query (float):
            The number of times your ad or your site's listing in the
            unpaid results was clicked (combined_clicks) divided by
            combined_queries. See `About measuring paid and organic
            search
            results <https://support.google.com/google-ads/answer/3097241>`__
            for details.

            This field is a member of `oneof`_ ``_combined_clicks_per_query``.
        combined_queries (int):
            The number of searches that returned pages from your site in
            the unpaid results or showed one of your text ads. See
            `About measuring paid and organic search
            results <https://support.google.com/google-ads/answer/3097241>`__
            for details.

            This field is a member of `oneof`_ ``_combined_queries``.
        content_budget_lost_impression_share (float):
            The estimated percentage of times that your
            ad was eligible to show on the Display Network
            but didn't because your budget was too low.
            Note: Content budget lost impression share is
            reported in the range of 0 to 0.9. Any value
            above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_content_budget_lost_impression_share``.
        content_impression_share (float):
            The impressions you've received on the
            Display Network divided by the estimated number
            of impressions you were eligible to receive.

            Note: Content impression share is reported in
            the range of 0.1 to 1. Any value below 0.1 is
            reported as 0.0999.

            This field is a member of `oneof`_ ``_content_impression_share``.
        conversion_last_received_request_date_time (str):
            The last date/time a conversion tag for this
            conversion action successfully fired and was
            seen by Google Ads. This firing event may not
            have been the result of an attributable
            conversion (for example, because the tag was
            fired from a browser that did not previously
            click an ad from an appropriate advertiser). The
            date/time is in the customer's time zone.

            This field is a member of `oneof`_ ``_conversion_last_received_request_date_time``.
        conversion_last_conversion_date (str):
            The date of the most recent conversion for
            this conversion action. The date is in the
            customer's time zone.

            This field is a member of `oneof`_ ``_conversion_last_conversion_date``.
        content_rank_lost_impression_share (float):
            The estimated percentage of impressions on
            the Display Network that your ads didn't receive
            due to poor Ad Rank.

            Note: Content rank lost impression share is
            reported in the range of 0 to 0.9. Any value
            above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_content_rank_lost_impression_share``.
        conversions_from_interactions_rate (float):
            Conversions from interactions divided by the number of ad
            interactions (such as clicks for text ads or views for video
            ads). This only includes conversion actions which
            ``include_in_conversions_metric`` attribute is set to
            ``true``. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_conversions_from_interactions_rate``.
        conversions_value (float):
            The value of conversions. This only includes conversion
            actions which ``include_in_conversions_metric`` attribute is
            set to ``true``. If you use conversion-based bidding, your
            bid strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_conversions_value``.
        conversions_value_by_conversion_date (float):
            The value of conversions. This only includes conversion
            actions which ``include_in_conversions_metric`` attribute is
            set to ``true``. If you use conversion-based bidding, your
            bid strategies will optimize for these conversions. When
            this column is selected with date, the values in date column
            means the conversion date. Details for the
            ``by_conversion_date`` columns are available at `Understand
            conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_conversions_value_by_conversion_date``.
        new_customer_lifetime_value (float):
            New customers' lifetime conversion value. If you have set up
            customer acquisition goal at either account level or
            campaign level, this will include the additional conversion
            value from new customers for biddable conversions. If your
            campaign has adopted the customer acquisition goal and
            selected "bid higher for new customers", these values will
            be included in "conversions_value" for optimization. See
            `About customer lifecycle
            goals <https://support.google.com/google-ads/answer/12080169>`__
            for more details.

            This field is a member of `oneof`_ ``_new_customer_lifetime_value``.
        conversions_value_per_cost (float):
            The value of conversions divided by the cost of ad
            interactions. This only includes conversion actions which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_conversions_value_per_cost``.
        conversions_from_interactions_value_per_interaction (float):
            The value of conversions from interactions divided by the
            number of ad interactions. This only includes conversion
            actions which ``include_in_conversions_metric`` attribute is
            set to ``true``. If you use conversion-based bidding, your
            bid strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_conversions_from_interactions_value_per_interaction``.
        conversions (float):
            The number of conversions. This only includes conversion
            actions which ``include_in_conversions_metric`` attribute is
            set to ``true``. If you use conversion-based bidding, your
            bid strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_conversions``.
        conversions_by_conversion_date (float):
            The number of conversions. This only includes conversion
            actions which include_in_conversions_metric attribute is set
            to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions. When this
            column is selected with date, the values in date column
            means the conversion date. Details for the
            ``by_conversion_date`` columns are available at `Understand
            conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_conversions_by_conversion_date``.
        cost_micros (int):
            The sum of your cost-per-click (CPC) and
            cost-per-thousand impressions (CPM) costs during
            this period.

            This field is a member of `oneof`_ ``_cost_micros``.
        cost_per_all_conversions (float):
            The cost of ad interactions divided by all
            conversions.

            This field is a member of `oneof`_ ``_cost_per_all_conversions``.
        cost_per_conversion (float):
            The cost of ad interactions divided by conversions. This
            only includes conversion actions which
            ``include_in_conversions_metric`` attribute is set to
            ``true``. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_cost_per_conversion``.
        cost_per_current_model_attributed_conversion (float):
            The cost of ad interactions divided by current model
            attributed conversions. This only includes conversion
            actions which ``include_in_conversions_metric`` attribute is
            set to ``true``. If you use conversion-based bidding, your
            bid strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_cost_per_current_model_attributed_conversion``.
        cross_device_conversions (float):
            Conversions from when a customer clicks on a Google Ads ad
            on one device, then converts on a different device or
            browser. Cross-device conversions are already included in
            ``all_conversions``.

            This field is a member of `oneof`_ ``_cross_device_conversions``.
        cross_device_conversions_by_conversion_date (float):
            The number of cross-device conversions by conversion date.
            Details for the ``by_conversion_date`` columns are available
            at `Understand conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__

            This field is a member of `oneof`_ ``_cross_device_conversions_by_conversion_date``.
        cross_device_conversions_value (float):
            The sum of the value of cross-device
            conversions.

            This field is a member of `oneof`_ ``_cross_device_conversions_value``.
        cross_device_conversions_value_micros (int):
            The sum of the value of cross-device
            conversions, in micros.

            This field is a member of `oneof`_ ``_cross_device_conversions_value_micros``.
        cross_device_conversions_value_by_conversion_date (float):
            The sum of cross-device conversions value by conversion
            date. Details for the ``by_conversion_date`` columns are
            available at `Understand conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__

            This field is a member of `oneof`_ ``_cross_device_conversions_value_by_conversion_date``.
        ctr (float):
            The number of clicks your ad receives
            (Clicks) divided by the number of times your ad
            is shown (Impressions).

            This field is a member of `oneof`_ ``_ctr``.
        current_model_attributed_conversions (float):
            Shows how your historic conversions data would look under
            the attribution model you've currently selected. This only
            includes conversion actions which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_current_model_attributed_conversions``.
        current_model_attributed_conversions_from_interactions_rate (float):
            Current model attributed conversions from interactions
            divided by the number of ad interactions (such as clicks for
            text ads or views for video ads). This only includes
            conversion actions which include_in_conversions_metric
            attribute is set to true. If you use conversion-based
            bidding, your bid strategies will optimize for these
            conversions.

            This field is a member of `oneof`_ ``_current_model_attributed_conversions_from_interactions_rate``.
        current_model_attributed_conversions_from_interactions_value_per_interaction (float):
            The value of current model attributed conversions from
            interactions divided by the number of ad interactions. This
            only includes conversion actions which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_current_model_attributed_conversions_from_interactions_value_per_interaction``.
        current_model_attributed_conversions_value (float):
            The value of current model attributed conversions. This only
            includes conversion actions which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_current_model_attributed_conversions_value``.
        current_model_attributed_conversions_value_per_cost (float):
            The value of current model attributed conversions divided by
            the cost of ad interactions. This only includes conversion
            actions which include_in_conversions_metric attribute is set
            to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_current_model_attributed_conversions_value_per_cost``.
        engagement_rate (float):
            The frequency with which people engage with
            your ad after it's shown to them. This is the
            number of ad expansions divided by the number of
            times your ad is shown.

            This field is a member of `oneof`_ ``_engagement_rate``.
        engagements (int):
            The number of engagements.
            An engagement occurs when a viewer expands your
            Lightbox ad. Also, in the future, other ad types
            may support engagement metrics.

            This field is a member of `oneof`_ ``_engagements``.
        hotel_average_lead_value_micros (float):
            Average lead value based on clicks.

            This field is a member of `oneof`_ ``_hotel_average_lead_value_micros``.
        hotel_commission_rate_micros (int):
            Commission bid rate in micros. A 20%
            commission is represented as 200,000.

            This field is a member of `oneof`_ ``_hotel_commission_rate_micros``.
        hotel_expected_commission_cost (float):
            Expected commission cost. The result of multiplying the
            commission value times the hotel_commission_rate in
            advertiser currency.

            This field is a member of `oneof`_ ``_hotel_expected_commission_cost``.
        hotel_price_difference_percentage (float):
            The average price difference between the
            price offered by reporting hotel advertiser and
            the cheapest price offered by the competing
            advertiser.

            This field is a member of `oneof`_ ``_hotel_price_difference_percentage``.
        hotel_eligible_impressions (int):
            The number of impressions that hotel partners
            could have had given their feed performance.

            This field is a member of `oneof`_ ``_hotel_eligible_impressions``.
        historical_creative_quality_score (google.ads.googleads.v26.enums.types.QualityScoreBucketEnum.QualityScoreBucket):
            The creative historical quality score.
        historical_landing_page_quality_score (google.ads.googleads.v26.enums.types.QualityScoreBucketEnum.QualityScoreBucket):
            The quality of historical landing page
            experience.
        historical_quality_score (int):
            The historical quality score.

            This field is a member of `oneof`_ ``_historical_quality_score``.
        historical_search_predicted_ctr (google.ads.googleads.v26.enums.types.QualityScoreBucketEnum.QualityScoreBucket):
            The historical search predicted clickthrough
            rate (CTR).
        gmail_forwards (int):
            The number of times the ad was forwarded to
            someone else as a message.

            This field is a member of `oneof`_ ``_gmail_forwards``.
        gmail_saves (int):
            The number of times someone has saved your
            Gmail ad to their inbox as a message.

            This field is a member of `oneof`_ ``_gmail_saves``.
        gmail_secondary_clicks (int):
            The number of clicks to the landing page on
            the expanded state of Gmail ads.

            This field is a member of `oneof`_ ``_gmail_secondary_clicks``.
        impressions_from_store_reach (int):
            The number of times a business's
            location-based ad was shown.
            This metric applies to feed items only.

            This field is a member of `oneof`_ ``_impressions_from_store_reach``.
        impressions (int):
            The number of times your ad has appeared on a
            search results page or website on the Google
            Network.

            This field is a member of `oneof`_ ``_impressions``.
        interaction_rate (float):
            The frequency with which people interact with
            your ad after it is shown to them. This is the
            number of interactions divided by the number of
            times your ad is shown.

            This field is a member of `oneof`_ ``_interaction_rate``.
        interactions (int):
            The number of interactions.
            An interaction is the main user action
            associated with an ad format-clicks for text and
            shopping ads, views for video ads, and so on.

            This field is a member of `oneof`_ ``_interactions``.
        interaction_event_types (MutableSequence[google.ads.googleads.v26.enums.types.InteractionEventTypeEnum.InteractionEventType]):
            The types of payable and free interactions.
        invalid_click_rate (float):
            The percentage of clicks filtered out of your
            total number of clicks (filtered + non-filtered
            clicks) during the reporting period.

            This field is a member of `oneof`_ ``_invalid_click_rate``.
        invalid_clicks (int):
            Number of clicks Google considers
            illegitimate and doesn't charge you for.

            This field is a member of `oneof`_ ``_invalid_clicks``.
        general_invalid_click_rate (float):
            The percentage of clicks that have been filtered out of your
            total number of clicks (filtered + non-filtered clicks) due
            to being general invalid clicks. These are clicks Google
            considers illegitimate that are detected through routine
            means of filtration (that is, known invalid data-center
            traffic, bots and spiders or other crawlers, irregular
            patterns, etc). You're not charged for them, and they don't
            affect your account statistics. See `Filtering invalid
            traffic to ensure
            quality <https://support.google.com/campaignmanager/answer/6076504>`__.

            This field is a member of `oneof`_ ``_general_invalid_click_rate``.
        general_invalid_clicks (int):
            Number of general invalid clicks. These are a subset of your
            invalid clicks that are detected through routine means of
            filtration (such as known invalid data-center traffic, bots
            and spiders or other crawlers, irregular patterns, etc.).
            You're not charged for them, and they don't affect your
            account statistics. See `Filtering invalid traffic to ensure
            quality <https://support.google.com/campaignmanager/answer/6076504>`__.

            This field is a member of `oneof`_ ``_general_invalid_clicks``.
        message_chats (int):
            Number of message chats initiated for Click
            To Message impressions that were message
            tracking eligible.

            This field is a member of `oneof`_ ``_message_chats``.
        message_impressions (int):
            Number of Click To Message impressions that
            were message tracking eligible.

            This field is a member of `oneof`_ ``_message_impressions``.
        message_chat_rate (float):
            Number of message chats initiated (message_chats) divided by
            the number of message impressions (message_impressions).
            Rate at which a user initiates a message chat from an ad
            impression with a messaging option and message tracking
            enabled. Note that this rate can be more than 1.0 for a
            given message impression.

            This field is a member of `oneof`_ ``_message_chat_rate``.
        mobile_friendly_clicks_percentage (float):
            The percentage of mobile clicks that go to a
            mobile-friendly page.

            This field is a member of `oneof`_ ``_mobile_friendly_clicks_percentage``.
        optimization_score_uplift (float):
            Total optimization score uplift of all
            recommendations.

            This field is a member of `oneof`_ ``_optimization_score_uplift``.
        optimization_score_url (str):
            URL for the optimization score page in the Google Ads web
            interface. This metric can be selected from ``customer`` or
            ``campaign``, and can be segmented by
            ``segments.recommendation_type``.

            For example,
            ``SELECT metrics.optimization_score_url, segments.recommendation_type FROM customer``
            will return a URL for each unique (customer,
            recommendation_type) combination.

            This field is a member of `oneof`_ ``_optimization_score_url``.
        organic_clicks (int):
            The number of times someone clicked your site's listing in
            the unpaid results for a particular query. See `About
            measuring paid and organic search
            results <https://support.google.com/google-ads/answer/3097241>`__.

            This field is a member of `oneof`_ ``_organic_clicks``.
        organic_clicks_per_query (float):
            The number of times someone clicked your site's listing in
            the unpaid results (organic_clicks) divided by the total
            number of searches that returned pages from your site
            (organic_queries). See `About measuring paid and organic
            search
            results <https://support.google.com/google-ads/answer/3097241>`__.

            This field is a member of `oneof`_ ``_organic_clicks_per_query``.
        organic_impressions (int):
            The number of listings for your site in the unpaid search
            results. See `About measuring paid and organic search
            results <https://support.google.com/google-ads/answer/3097241>`__.

            This field is a member of `oneof`_ ``_organic_impressions``.
        organic_impressions_per_query (float):
            The number of times a page from your site was listed in the
            unpaid search results (``organic_impressions``) divided by
            the number of searches returning your site's listing in the
            unpaid results (``organic_queries``). See `About measuring
            paid and organic search
            results <https://support.google.com/google-ads/answer/3097241>`__.

            This field is a member of `oneof`_ ``_organic_impressions_per_query``.
        organic_queries (int):
            The total number of searches that returned your site's
            listing in the unpaid results. See `About measuring paid and
            organic search
            results <https://support.google.com/google-ads/answer/3097241>`__
            for details.

            This field is a member of `oneof`_ ``_organic_queries``.
        percent_new_visitors (float):
            Percentage of first-time sessions (from
            people who had never visited your site before).
            Imported from Google Analytics.

            This field is a member of `oneof`_ ``_percent_new_visitors``.
        phone_calls (int):
            Number of offline phone calls.

            This field is a member of `oneof`_ ``_phone_calls``.
        phone_impressions (int):
            Number of offline phone impressions.

            This field is a member of `oneof`_ ``_phone_impressions``.
        phone_through_rate (float):
            Number of phone calls received (``phone_calls``) divided by
            the number of times your phone number is shown
            (``phone_impressions``).

            This field is a member of `oneof`_ ``_phone_through_rate``.
        relative_ctr (float):
            Your clickthrough rate (CTR) divided by the
            average clickthrough rate of all advertisers on
            the websites that show your ads. Measures how
            your ads perform on Display Network sites
            compared to other ads on the same sites.

            This field is a member of `oneof`_ ``_relative_ctr``.
        search_absolute_top_impression_share (float):
            The percentage of the customer's Shopping or Search ad
            impressions that are shown in the absolute top position
            (Position 1). See `About top and absolute top
            metrics <https://support.google.com/google-ads/answer/7501826>`__

            for details. Any value below 0.1 is reported as 0.0999.

            This field is a member of `oneof`_ ``_search_absolute_top_impression_share``.
        search_budget_lost_absolute_top_impression_share (float):
            The estimated percentage of times your ad
            wasn't the very first ad among the top ads in
            the search results due to a low budget.

            Note: Search budget lost absolute top impression
            share is reported in the range of 0 to 0.9. Any
            value above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_search_budget_lost_absolute_top_impression_share``.
        search_budget_lost_impression_share (float):
            The estimated percentage of times that your
            ad was eligible to show on the Search Network
            but didn't because your budget was too low.

            Note: Search
            budget lost impression share is reported in the
            range of 0 to 0.9. Any value above 0.9 is
            reported as 0.9001.

            This field is a member of `oneof`_ ``_search_budget_lost_impression_share``.
        search_budget_lost_top_impression_share (float):
            The estimated percentage of times that your
            ad didn't show adjacent to the top organic
            search results due to a low budget.

            Note: Search budget lost top impression share is
            reported in the range of 0 to 0.9. Any value
            above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_search_budget_lost_top_impression_share``.
        search_click_share (float):
            The number of clicks you've received on the
            Search Network divided by the estimated number
            of clicks you were eligible to receive.

            Note: Search click share is reported in the
            range of 0.1 to 1. Any value below 0.1 is
            reported as 0.0999.

            This field is a member of `oneof`_ ``_search_click_share``.
        search_exact_match_impression_share (float):
            The impressions you've received divided by
            the estimated number of impressions you were
            eligible to receive on the Search Network for
            search terms that matched your keywords exactly
            (or were close variants of your keyword),
            regardless of your keyword match types.

            Note: Search exact match impression share is
            reported in the range of 0.1 to 1. Any value
            below 0.1 is reported as 0.0999.

            This field is a member of `oneof`_ ``_search_exact_match_impression_share``.
        search_impression_share (float):
            The impressions you've received on the Search
            Network divided by the estimated number of
            impressions you were eligible to receive.

            Note: Search impression share is reported in the
            range of 0.1 to 1. Any value below 0.1 is
            reported as 0.0999.

            This field is a member of `oneof`_ ``_search_impression_share``.
        search_rank_lost_absolute_top_impression_share (float):
            The estimated percentage of times your ad
            wasn't the very first ad among the top ads in
            the search results due to poor Ad Rank.

            Note: Search rank lost absolute top impression
            share is reported in the range of 0 to 0.9. Any
            value above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_search_rank_lost_absolute_top_impression_share``.
        search_rank_lost_impression_share (float):
            The estimated percentage of impressions on
            the Search Network that your ads didn't receive
            due to poor Ad Rank. Note: Search rank lost
            impression share is reported in the range of 0
            to 0.9. Any value above 0.9 is reported as
            0.9001.

            This field is a member of `oneof`_ ``_search_rank_lost_impression_share``.
        search_rank_lost_top_impression_share (float):
            The estimated percentage of times your ad
            didn't show adjacent to the top organic search
            results due to poor Ad Rank.

            Note: Search rank lost top impression share is
            reported in the range of 0 to 0.9. Any value
            above 0.9 is reported as 0.9001.

            This field is a member of `oneof`_ ``_search_rank_lost_top_impression_share``.
        search_top_impression_share (float):
            The impressions you've received among the top
            ads compared to the estimated number of
            impressions you were eligible to receive among
            the top ads. Note: Search top impression share
            is reported in the range of 0.1 to 1. Any value
            below 0.1 is reported as 0.0999.

            Top ads are typically above the top organic
            results, although they may show below the top
            organic results on certain queries.

            This field is a member of `oneof`_ ``_search_top_impression_share``.
        search_volume (google.ads.googleads.v26.common.types.SearchVolumeRange):
            Search volume range for a search term insight
            category.

            This field is a member of `oneof`_ ``_search_volume``.
        speed_score (int):
            A measure of how quickly your page loads
            after clicks on your mobile ads. The score is a
            range from 1 to 10, 10 being the fastest.

            This field is a member of `oneof`_ ``_speed_score``.
        average_target_cpa_micros (int):
            The average Target CPA, or unset if not
            available (for example, for campaigns that had
            traffic from portfolio bidding strategies or
            non-tCPA).

            This field is a member of `oneof`_ ``_average_target_cpa_micros``.
        average_target_roas (float):
            The average Target ROAS, or unset if not
            available (for example, for campaigns that had
            traffic from portfolio bidding strategies or
            non-tROAS).

            This field is a member of `oneof`_ ``_average_target_roas``.
        top_impression_percentage (float):
            The percentage of your ad impressions that
            are shown adjacent to the top organic search
            results.

            This field is a member of `oneof`_ ``_top_impression_percentage``.
        valid_accelerated_mobile_pages_clicks_percentage (float):
            The percentage of ad clicks to Accelerated
            Mobile Pages (AMP) landing pages that reach a
            valid AMP page.

            This field is a member of `oneof`_ ``_valid_accelerated_mobile_pages_clicks_percentage``.
        value_per_all_conversions (float):
            The value of all conversions divided by the
            number of all conversions.

            This field is a member of `oneof`_ ``_value_per_all_conversions``.
        value_per_all_conversions_by_conversion_date (float):
            The value of all conversions divided by the number of all
            conversions. When this column is selected with date, the
            values in date column means the conversion date. Details for
            the ``by_conversion_date`` columns are available at
            `Understand conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_value_per_all_conversions_by_conversion_date``.
        value_per_conversion (float):
            The value of conversions divided by the number of
            conversions. This only includes conversion actions for which
            the ``include_in_conversions_metric`` attribute is set to
            ``true``. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_value_per_conversion``.
        value_per_conversions_by_conversion_date (float):
            The value of conversions divided by the number of
            conversions. This only includes conversion actions for which
            the ``include_in_conversions_metric`` attribute is set to
            ``true``. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions. When this
            column is selected with date, the values in date column
            means the conversion date. Details for the
            ``by_conversion_date`` columns are available at `Understand
            conversions by time with new
            columns <https://support.google.com/google-ads/answer/9549009>`__.

            This field is a member of `oneof`_ ``_value_per_conversions_by_conversion_date``.
        value_per_current_model_attributed_conversion (float):
            The value of current model attributed conversions divided by
            the number of the conversions. This only includes conversion
            actions for which the ``include_in_conversions_metric``
            attribute is set to ``true``. If you use conversion-based
            bidding, your bid strategies will optimize for these
            conversions.

            This field is a member of `oneof`_ ``_value_per_current_model_attributed_conversion``.
        video_quartile_p100_rate (float):
            Percentage of impressions where the viewer
            watched all of your video.

            This field is a member of `oneof`_ ``_video_quartile_p100_rate``.
        video_quartile_p25_rate (float):
            Percentage of impressions where the viewer
            watched 25% of your video.

            This field is a member of `oneof`_ ``_video_quartile_p25_rate``.
        video_quartile_p50_rate (float):
            Percentage of impressions where the viewer
            watched 50% of your video.

            This field is a member of `oneof`_ ``_video_quartile_p50_rate``.
        video_quartile_p75_rate (float):
            Percentage of impressions where the viewer
            watched 75% of your video.

            This field is a member of `oneof`_ ``_video_quartile_p75_rate``.
        video_trueview_view_rate (float):
            The number of TrueView views your video ad
            receives divided by its number of impressions,
            including thumbnail impressions for TrueView
            in-display ads.

            This field is a member of `oneof`_ ``_video_trueview_view_rate``.
        video_trueview_views (int):
            The number of TrueView views your video ads
            received.

            This field is a member of `oneof`_ ``_video_trueview_views``.
        view_through_conversions (int):
            The total number of view-through conversions.
            These happen when a customer sees an image or
            rich media ad, then later completes a conversion
            on your site without interacting with (for
            example, clicking on) another ad.

            This field is a member of `oneof`_ ``_view_through_conversions``.
        sk_ad_network_installs (int):
            The number of iOS Store Kit Ad Network
            conversions.
        sk_ad_network_total_conversions (int):
            The total number of iOS Store Kit Ad Network
            conversions.
        publisher_purchased_clicks (int):
            Clicks from properties not owned by the
            publisher for which the traffic the publisher
            has paid for or acquired through incentivized
            activity
        publisher_organic_clicks (int):
            Clicks from properties for which the traffic
            the publisher has not paid for or acquired
            through incentivized activity
        publisher_unknown_clicks (int):
            Clicks from traffic which is not identified
            as "Publisher Purchased" or "Publisher Organic".
        all_conversions_from_location_asset_click_to_call (float):
            Number of call button clicks on any location
            surface after a chargeable ad event (click or
            impression). This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_click_to_call``.
        all_conversions_from_location_asset_directions (float):
            Number of driving directions clicks on any
            location surface after a chargeable ad event
            (click or impression). This measure is coming
            from Asset based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_directions``.
        all_conversions_from_location_asset_menu (float):
            Number of menu link clicks on any location
            surface after a chargeable ad event (click or
            impression). This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_menu``.
        all_conversions_from_location_asset_order (float):
            Number of order clicks on any location
            surface after a chargeable ad event (click or
            impression). This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_order``.
        all_conversions_from_location_asset_other_engagement (float):
            Number of other types of local action clicks
            on any location surface after a chargeable ad
            event (click or impression). This measure is
            coming from Asset based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_other_engagement``.
        all_conversions_from_location_asset_store_visits (float):
            Estimated number of visits to the business
            after a chargeable ad event (click or
            impression). This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_store_visits``.
        all_conversions_from_location_asset_website (float):
            Number of website URL clicks on any location
            surface after a chargeable ad event (click or
            impression). This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_all_conversions_from_location_asset_website``.
        eligible_impressions_from_location_asset_store_reach (int):
            Number of impressions in which the business
            location was shown or the location was used for
            targeting. This measure is coming from Asset
            based location.

            This field is a member of `oneof`_ ``_eligible_impressions_from_location_asset_store_reach``.
        view_through_conversions_from_location_asset_click_to_call (float):
            Number of call button clicks on any location
            surface after an impression. This measure is
            coming from Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_click_to_call``.
        view_through_conversions_from_location_asset_directions (float):
            Number of driving directions clicks on any
            location surface after an impression. This
            measure is coming from Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_directions``.
        view_through_conversions_from_location_asset_menu (float):
            Number of menu link clicks on any location
            surface after an impression. This measure is
            coming from Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_menu``.
        view_through_conversions_from_location_asset_order (float):
            Number of order clicks on any location
            surface after an impression. This measure is
            coming from Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_order``.
        view_through_conversions_from_location_asset_other_engagement (float):
            Number of other types of local action clicks
            on any location surface after an impression.
            This measure is coming from Asset based
            location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_other_engagement``.
        view_through_conversions_from_location_asset_store_visits (float):
            Estimated number of visits to the business
            after an impression. This measure is coming from
            Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_store_visits``.
        view_through_conversions_from_location_asset_website (float):
            Number of website URL clicks on any location
            surface after an impression. This measure is
            coming from Asset based location.

            This field is a member of `oneof`_ ``_view_through_conversions_from_location_asset_website``.
        orders (float):
            Orders is the total number of purchase
            conversions you received attributed to your ads.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            a conversion is attributed to previous
            interactions with your ads (clicks for text or
            Shopping ads, views for video ads etc.) it's
            counted as an order.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt in an
            order on your website. Even though they bought 2
            products, this would count as 1 order.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_orders``.
        average_order_value_micros (int):
            Average order value is the average revenue
            you made per order attributed to your ads.

            How it works: You report conversions with cart
            data for completed purchases on your website.
            Average order value is the total revenue from
            your orders divided by the total number of
            orders.

            Example: You received 3 orders which made $10,
            $15 and $20 worth of revenue. The average order
            value is $15 = ($10 + $15 + $20)/3.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_average_order_value_micros``.
        average_cart_size (float):
            Average cart size is the average number of
            products in each order attributed to your ads.

            How it works: You report conversions with cart
            data for completed purchases on your website.
            Average cart size is the total number of
            products sold divided by the total number of
            orders you received.

            Example: You received 2 orders, the first
            included 3 products and the second included 2.
            The average cart size is 2.5 products = (3+2)/2.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_average_cart_size``.
        cost_of_goods_sold_micros (int):
            Cost of goods sold (COGS) is the total cost
            of the products you sold in orders attributed to
            your ads.

            How it works: You can add a cost of goods sold
            value to every product in Merchant Center. If
            you report conversions with cart data, the
            products you sold are matched with their cost of
            goods sold value and this can be used to
            calculate the gross profit you made on each
            order.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat has a cost of goods sold value of $3, the
            shirt has a cost of goods sold value of $5. The
            cost of goods sold for this order is $8 = $3 +
            $5.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_cost_of_goods_sold_micros``.
        gross_profit_micros (int):
            Gross profit is the profit you made from
            orders attributed to your ads minus the cost of
            goods sold (COGS).

            How it works: Gross profit is the revenue you
            made from sales attributed to your ads minus
            cost of goods sold. Gross profit calculations
            only include products that have a cost of goods
            sold value in Merchant Center.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt in an
            order from your website. The hat is priced $10
            and the shirt is priced $20. The hat has a cost
            of goods sold value of $3, but the shirt has no
            cost of goods sold value. Gross profit for this
            order will only take into account the hat, so
            it's $7 = $10 - $3.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_gross_profit_micros``.
        gross_profit_margin (float):
            Gross profit margin is the percentage gross
            profit you made from orders attributed to your
            ads, after taking out the cost of goods sold
            (COGS).

            How it works: You report conversions with cart
            data for completed purchases on your website.
            Gross profit margin is the gross profit you made
            divided by your total revenue and multiplied by
            100%. Gross profit margin calculations only
            include products that have a cost of goods sold
            value in Merchant Center.

            Example: Someone bought a hat and a shirt in an
            order on your website. The hat is priced $10 and
            has a cost of goods sold value of $3. The shirt
            is priced $20 but has no cost of goods sold
            value. Gross profit margin for this order will
            only take into account the hat because it has a
            cost of goods sold value, so it's 70% = ($10 -
            $3)/$10 x 100%.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_gross_profit_margin``.
        revenue_micros (int):
            Revenue is the total amount you made from
            orders attributed to your ads.
            How it works: You report conversions with cart
            data for completed purchases on your website.
            Revenue is the total value of all the orders you
            received attributed to your ads, minus any
            discount.

            Example: Someone clicked on a Shopping ad  for a
            hat then bought the same hat and a shirt in an
            order from your website. The hat is priced $10
            and the shirt is priced $20. The entire order
            has a $5 discount. The revenue from this order
            is $25 = ($10 + $20) - $5.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_revenue_micros``.
        units_sold (float):
            Units sold is the total number of products
            sold from orders attributed to your ads.

            How it works: You report conversions with cart
            data for completed purchases on your website.
            Units sold is the total number of products sold
            from all orders attributed to your ads.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat, a shirt and a
            jacket. The units sold in this order is 3.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_units_sold``.
        cross_sell_cost_of_goods_sold_micros (int):
            Cross-sell cost of goods sold (COGS) is the
            total cost of products sold as a result of
            advertising a different product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            these products don't match then this is
            considered cross-sell. Cross-sell cost of goods
            sold is the total cost of the products sold that
            weren't advertised.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat has a cost of goods sold value of $3, the
            shirt has a cost of goods sold value of $5. The
            cross-sell cost of goods sold for this order is
            $5.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_cross_sell_cost_of_goods_sold_micros``.
        cross_sell_gross_profit_micros (int):
            Cross-sell gross profit is the profit you
            made from products sold as a result of
            advertising a different product, minus cost of
            goods sold (COGS).

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            purchase is a sold product. If these products
            don't match then this is considered cross-sell.
            Cross-sell gross profit is the revenue you made
            from cross-sell attributed to your ads minus the
            cost of the goods sold.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            shirt is priced $20 and has a cost of goods sold
            value of $5. The cross-sell gross profit of this
            order is $15 = $20 - $5.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_cross_sell_gross_profit_micros``.
        cross_sell_revenue_micros (int):
            Cross-sell revenue is the total amount you
            made from products sold as a result of
            advertising a different product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            these products don't match then this is
            considered cross-sell. Cross-sell revenue is the
            total value you made from cross-sell attributed
            to your ads.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat is priced $10 and the shirt is priced $20.
            The cross-sell revenue of this order is $20.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_cross_sell_revenue_micros``.
        cross_sell_units_sold (float):
            Cross-sell units sold is the total number of
            products sold as a result of advertising a
            different product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            these products don't match then this is
            considered cross-sell. Cross-sell units sold is
            the total number of cross-sold products from all
            orders attributed to your ads.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat, a shirt and a
            jacket. The cross-sell units sold in this order
            is 2.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_cross_sell_units_sold``.
        lead_cost_of_goods_sold_micros (int):
            Lead cost of goods sold (COGS) is the total
            cost of products sold as a result of advertising
            the same product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with has an
            associated product (see Shopping Ads) then this
            product is considered the advertised product.
            Any product included in the order the customer
            places is a sold product. If the advertised and
            sold products match, then the cost of these
            goods is counted under lead cost of goods sold.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat has a cost of goods sold value of $3, the
            shirt has a cost of goods sold value of $5. The
            lead cost of goods sold for this order is $3.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_lead_cost_of_goods_sold_micros``.
        lead_gross_profit_micros (int):
            Lead gross profit is the profit you made from
            products sold as a result of advertising the
            same product, minus cost of goods sold (COGS).

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            the advertised and sold products match, then the
            revenue you made from these sales minus the cost
            of goods sold is your lead gross profit.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat is priced $10 and has a cost of goods sold
            value of $3. The lead gross profit of this order
            is $7 = $10 - $3.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_lead_gross_profit_micros``.
        lead_revenue_micros (int):
            Lead revenue is the total amount you made
            from products sold as a result of advertising
            the same product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            the advertised and sold products match, then the
            total value you made from the sales of these
            products is shown under lead revenue.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat and a shirt. The
            hat is priced $10 and the shirt is priced $20.
            The lead revenue of this order is $10.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_lead_revenue_micros``.
        lead_units_sold (float):
            Lead units sold is the total number of
            products sold as a result of advertising the
            same product.

            How it works: You report conversions with cart
            data for completed purchases on your website. If
            the ad that was interacted with before the
            purchase has an associated product (see Shopping
            Ads) then this product is considered the
            advertised product. Any product included in the
            order the customer places is a sold product. If
            the advertised and sold products match, then the
            total number of these products sold is shown
            under lead units sold.

            Example: Someone clicked on a Shopping ad for a
            hat then bought the same hat, a shirt and a
            jacket. The lead units sold in this order is 1.

            This metric is only available if you report
            conversions with cart data.

            This field is a member of `oneof`_ ``_lead_units_sold``.
        unique_users (int):
            The number of unique users who saw your ad
            during the requested time period. This metric
            cannot be aggregated, and can only be requested
            for date ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users``.
        average_impression_frequency_per_user (float):
            The average number of times a unique user saw
            your ad during the requested time period. This
            metric cannot be aggregated, and can only be
            requested for date ranges of 92 days or less.
            Data is only available for the last 3 years.

            This field is a member of `oneof`_ ``_average_impression_frequency_per_user``.
        linked_entities_count (int):
            Number of linked resources in which the asset is used. This
            metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``.

            This field is a member of `oneof`_ ``_linked_entities_count``.
        linked_sample_entities (MutableSequence[str]):
            A list of up to 20 sample linked resources in which the
            asset is used. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``.
        asset_pinned_total_count (int):
            Number of total usages in which the asset is pinned. This
            metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_total_count``.
        asset_pinned_as_headline_position_one_count (int):
            Number of entities in which the asset is pinned to headline
            1. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_as_headline_position_one_count``.
        asset_pinned_as_headline_position_two_count (int):
            Number of entities in which the asset is pinned to headline
            2. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_as_headline_position_two_count``.
        asset_pinned_as_headline_position_three_count (int):
            Number of entities in which the asset is pinned to headline
            3. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_as_headline_position_three_count``.
        asset_pinned_as_description_position_one_count (int):
            Number of entities in which the asset is pinned to
            description 1. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_as_description_position_one_count``.
        asset_pinned_as_description_position_two_count (int):
            Number of entities in which the asset is pinned to
            description 2. This metric can only be selected with
            ``ChannelAggregateAssetView`` and
            ``CampaignAggregateAssetView``. This metric is only
            supported in Search channel.

            This field is a member of `oneof`_ ``_asset_pinned_as_description_position_two_count``.
        store_visits_last_click_model_attributed_conversions (float):
            The amount of business visits attributed by
            the last click model.

            This field is a member of `oneof`_ ``_store_visits_last_click_model_attributed_conversions``.
        results_conversions_purchase (float):
            The purchase conversion stats for the unified
            goals results.

            This field is a member of `oneof`_ ``_results_conversions_purchase``.
        video_trueview_view_rate_in_feed (float):
            The number of TrueView views divided by
            number of impressions that can potentially lead
            to TrueView views for in-feed formats.

            This field is a member of `oneof`_ ``_video_trueview_view_rate_in_feed``.
        video_trueview_view_rate_in_stream (float):
            The number of TrueView views divided by
            number of impressions that can potentially lead
            to TrueView views for in-stream formats.

            This field is a member of `oneof`_ ``_video_trueview_view_rate_in_stream``.
        video_trueview_view_rate_shorts (float):
            The number of TrueView views divided by
            number of impressions that can potentially lead
            to TrueView views for Shorts ads.

            This field is a member of `oneof`_ ``_video_trueview_view_rate_shorts``.
        coviewed_impressions (int):
            All co-viewed impressions represent the total number of
            people who saw your ad. This includes people who are signed
            into their Google Account, as well as other people who are
            watching the same ad on a connected TV. This metric is only
            available for the Campaign resource with adjusted_age_range
            and adjusted_gender segments. These segmentations are
            mandatory to get the all coviewed impressions.

            This field is a member of `oneof`_ ``_coviewed_impressions``.
        primary_impressions (int):
            Primary impression is counted each time your ad is served.
            This metric is only available for the Campaign resource with
            adjusted_age_range and adjusted_gender segments. These
            segmentations are mandatory to get the primary impressions.

            This field is a member of `oneof`_ ``_primary_impressions``.
        platform_comparable_conversions_from_interactions_rate (float):
            Platform comparable conversions from interactions divided by
            the number of ad interactions (such as clicks for text ads
            or views for video ads). This only includes conversion
            actions for which include_in_conversions_metric attribute is
            set to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_from_interactions_rate``.
        platform_comparable_conversions (float):
            The number of platform comparable conversions. This only
            includes conversion actions for which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions``.
        platform_comparable_conversions_value (float):
            The value of platform comparable conversions. This only
            includes conversion actions which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_value``.
        platform_comparable_conversions_value_per_cost (float):
            The value of conversions divided by the cost of ad
            interactions. This only includes conversion actions for
            which include_in_conversions_metric attribute is set to
            true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_value_per_cost``.
        platform_comparable_conversions_by_conversion_date (float):
            The number of platform comparable conversions. When this
            metric is segmented by date, the values in the date segment
            represent the conversion date. This only includes conversion
            actions for which include_in_conversions_metric attribute is
            set to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_by_conversion_date``.
        platform_comparable_conversions_value_by_conversion_date (float):
            The value of platform comparable conversions. When this
            metric is segmented by date, the values in the date segment
            represent the conversion date. This only includes conversion
            actions for which include_in_conversions_metric attribute is
            set to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_value_by_conversion_date``.
        platform_comparable_conversions_from_interactions_value_per_interaction (float):
            The value of platform comparable conversions from
            interactions divided by the number of ad interactions. This
            only includes conversion actions for which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_platform_comparable_conversions_from_interactions_value_per_interaction``.
        cost_per_platform_comparable_conversion (float):
            The cost of ad interactions divided by the number of
            platform comparable conversions. This only includes
            conversion actions for which include_in_conversions_metric
            attribute is set to true. If you use conversion-based
            bidding, your bid strategies will optimize for these
            conversions.

            This field is a member of `oneof`_ ``_cost_per_platform_comparable_conversion``.
        value_per_platform_comparable_conversion (float):
            The value of platform comparable conversions divided by the
            number of platform comparable conversions. This only
            includes conversion actions for which
            include_in_conversions_metric attribute is set to true. If
            you use conversion-based bidding, your bid strategies will
            optimize for these conversions.

            This field is a member of `oneof`_ ``_value_per_platform_comparable_conversion``.
        value_per_platform_comparable_conversions_by_conversion_date (float):
            The value of platform comparable conversions divided by the
            number of platform comparable conversions. When this metric
            is segmented by date, the values in the date segment
            represent the conversion date. This only includes conversion
            actions for which include_in_conversions_metric attribute is
            set to true. If you use conversion-based bidding, your bid
            strategies will optimize for these conversions.

            This field is a member of `oneof`_ ``_value_per_platform_comparable_conversions_by_conversion_date``.
        cost_converted_currency_per_platform_comparable_conversion (float):
            The cost of the platform comparable
            conversion in the currency of the authorized
            customer.

            This field is a member of `oneof`_ ``_cost_converted_currency_per_platform_comparable_conversion``.
        unique_users_two_plus (int):
            This metric counts the unique individuals who
            were shown your ad two or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_two_plus``.
        unique_users_three_plus (int):
            This metric counts the unique individuals who
            were shown your ad three or more times within
            the selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_three_plus``.
        unique_users_four_plus (int):
            This metric counts the unique individuals who
            were shown your ad four or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_four_plus``.
        unique_users_five_plus (int):
            This metric counts the unique individuals who
            were shown your ad five or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_five_plus``.
        unique_users_six_plus (int):
            This metric counts the unique individuals who
            were shown your ad six or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_six_plus``.
        unique_users_seven_plus (int):
            This metric counts the unique individuals who
            were shown your ad seven or more times within
            the selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_seven_plus``.
        unique_users_eight_plus (int):
            This metric counts the unique individuals who
            were shown your ad eight or more times within
            the selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_eight_plus``.
        unique_users_nine_plus (int):
            This metric counts the unique individuals who
            were shown your ad nine or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_nine_plus``.
        unique_users_ten_plus (int):
            This metric counts the unique individuals who
            were shown your ad ten or more times within the
            selected date range. This metric cannot be
            aggregated, and can only be requested for date
            ranges of 92 days or less. Data is only
            available for the last 3 years.

            This field is a member of `oneof`_ ``_unique_users_ten_plus``.
        value_adjustment (float):
            The conversion value rule adjustment from
            biddable conversions in all conversion
            categories.

            This field is a member of `oneof`_ ``_value_adjustment``.
        all_value_adjustment (float):
            The conversion value rule adjustment from all
            conversions in all conversion categories.

            This field is a member of `oneof`_ ``_all_value_adjustment``.
        clicks_unique_query_clusters (int):
            Unique query intent cluster count for clicks.

            This field is a member of `oneof`_ ``_clicks_unique_query_clusters``.
        conversions_unique_query_clusters (int):
            Unique query intent cluster count for
            conversions.

            This field is a member of `oneof`_ ``_conversions_unique_query_clusters``.
        impressions_unique_query_clusters (int):
            Unique query intent cluster count for
            impressions.

            This field is a member of `oneof`_ ``_impressions_unique_query_clusters``.
        video_watch_time_duration_millis (int):
            Total watch time duration in milliseconds for
            video impressions that started playing. For a
            small percentage of impressions, we may not be
            able to measure the watch time accurately. In
            such cases, we adjust the total time to account
            for any unmeasured time by applying the average
            watch time of impressions that were measured.

            This field is a member of `oneof`_ ``_video_watch_time_duration_millis``.
        average_video_watch_time_duration_millis (int):
            Average video watch time duration in
            milliseconds for video impressions that started
            playing.

            This field is a member of `oneof`_ ``_average_video_watch_time_duration_millis``.
        svr (int):
            This feature is available to allowlisted
            accounts only.

            This field is a member of `oneof`_ ``_svr``.
        active_view_audibility_measurable_impressions (int):
            The number of impressions for which Active
            View could measure if the ad was audible.

            This field is a member of `oneof`_ ``_active_view_audibility_measurable_impressions``.
        active_view_audibility_measurable_impressions_rate (float):
            The number of impressions for which Active
            View could measure if the ad was audible,
            divided by the total number of impressions with
            Active View audio enabled.

            This field is a member of `oneof`_ ``_active_view_audibility_measurable_impressions_rate``.
        active_view_audibility_invalid_measurable_impressions_rate (float):
            The number of impressions for which Active
            View could measure audibility, but that were
            filtered out by traffic quality filters, divided
            by the total number of impressions measurable
            for audibility.

            This field is a member of `oneof`_ ``_active_view_audibility_invalid_measurable_impressions_rate``.
        active_view_audibility_invalid_givt_measurable_impressions_rate (float):
            The number of impressions for which Active
            View could measure audibility, but that were
            filtered out by traffic quality filters, divided
            by the total number of impressions measurable
            for audibility. Only includes GIVT (general
            invalid traffic) impressions.

            This field is a member of `oneof`_ ``_active_view_audibility_invalid_givt_measurable_impressions_rate``.
        active_view_audible_impressions (int):
            The number of impressions that were audible
            (volume > 0%) at any point during the ad
            playback.

            This field is a member of `oneof`_ ``_active_view_audible_impressions``.
        active_view_audible_impressions_rate (float):
            The number of impressions that were audible
            (volume > 0%) at any point during the ad
            playback, divided by the total number of
            impressions measurable for audibility.

            This field is a member of `oneof`_ ``_active_view_audible_impressions_rate``.
        active_view_audible_two_seconds_impressions (int):
            The number of impressions that were audible
            for at least 2 seconds (cumulative).

            This field is a member of `oneof`_ ``_active_view_audible_two_seconds_impressions``.
        active_view_audible_two_seconds_impressions_rate (float):
            The number of impressions that were audible
            for at least 2 seconds (cumulative), divided by
            the total number of impressions measurable for
            audibility.

            This field is a member of `oneof`_ ``_active_view_audible_two_seconds_impressions_rate``.
        active_view_audible_thirty_seconds_impressions (int):
            The number of impressions that were audible
            for at least 30 seconds (cumulative).

            This field is a member of `oneof`_ ``_active_view_audible_thirty_seconds_impressions``.
        active_view_audible_thirty_seconds_impressions_rate (float):
            The number of impressions that were audible
            for at least 30 seconds (cumulative), divided by
            the total number of impressions measurable for
            audibility.

            This field is a member of `oneof`_ ``_active_view_audible_thirty_seconds_impressions_rate``.
        active_view_audible_quartile_p25_rate (float):
            The number of impressions that were audible
            at the first quartile of the ad playback,
            divided by the total number of impressions
            measurable for audibility.

            This field is a member of `oneof`_ ``_active_view_audible_quartile_p25_rate``.
        active_view_audible_quartile_p50_rate (float):
            The number of impressions that were audible
            at the second quartile of the ad playback,
            divided by the total number of impressions
            measurable for audibility.

            This field is a member of `oneof`_ ``_active_view_audible_quartile_p50_rate``.
        active_view_audible_quartile_p75_rate (float):
            The number of impressions that were audible
            at the third quartile of the ad playback,
            divided by the total number of impressions
            measurable for audibility.

            This field is a member of `oneof`_ ``_active_view_audible_quartile_p75_rate``.
        active_view_audible_quartile_p100_rate (float):
            The number of impressions that were audible
            at the fourth quartile of the ad playback,
            divided by the total number of impressions
            measurable for audibility.

            This field is a member of `oneof`_ ``_active_view_audible_quartile_p100_rate``.
        biddable_indirect_install_first_in_app_conversion_micros (int):
            The number of biddable first in app
            conversions where the app install was driven by
            interaction with a web campaign.

            This field is a member of `oneof`_ ``_biddable_indirect_install_first_in_app_conversion_micros``.
        all_average_cart_size (float):
            All average cart size is the average number of products in
            each order attributed to your ads. Includes the amount from
            the average_cart_size metric, plus avg. cart size from all
            your conversion actions, even if your campaigns are not
            actively optimizing towards them. It's calculated using
            product info from cart data to give more detail than
            conversion value alone.

            This field is a member of `oneof`_ ``_all_average_cart_size``.
        all_average_order_value_micros (int):
            All average order value is the average revenue you made per
            order attributed to your ads. Includes the amount from the
            average_order_value metric, plus avg. order value from all
            your conversion actions, even if your campaigns are not
            actively optimizing towards them. It's calculated using
            product info from cart data to give more detail than
            conversion value alone.

            This field is a member of `oneof`_ ``_all_average_order_value_micros``.
        all_cost_of_goods_sold_micros (int):
            All cost of goods sold is the total cost of the products you
            sold in orders attributed to your ads. Includes the amount
            from the cost_of_goods_sold_micros metric, plus cost of
            goods sold from all conversion actions, even if your
            campaigns are not actively optimizing towards them. It's
            calculated using product info from cart data to give more
            detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_cost_of_goods_sold_micros``.
        all_cross_sell_cost_of_goods_sold_micros (int):
            All cross-sell cost of goods sold is the total cost of
            products sold as a result of advertising a different
            product. Includes the amount from the
            cross_sell_cost_of_goods_sold_micros metric, plus cross-sell
            cost of goods sold from all your conversion actions, even if
            your campaigns are not actively optimizing towards them.
            It's calculated using product info from cart data to give
            more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_cross_sell_cost_of_goods_sold_micros``.
        all_cross_sell_gross_profit_micros (int):
            All cross-sell gross profit is the profit you made from
            products sold as a result of advertising a different
            product, minus cost of goods sold (COGS). Includes the
            amount from the cross_sell_gross_profit_micros metric, plus
            cross-sell gross profit from all your conversion actions,
            even if your campaigns are not actively optimizing towards
            them. It's calculated using product info from cart data to
            give more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_cross_sell_gross_profit_micros``.
        all_cross_sell_revenue_micros (int):
            All cross-sell revenue is the total amount you made from
            products sold as a result of advertising a different
            product. Includes the amount from the
            cross_sell_revenue_micros metric, plus cross-sell revenue
            from all your conversion actions, even if your campaigns are
            not actively optimizing towards them. It's calculated using
            product info from cart data to give more detail than
            conversion value alone.

            This field is a member of `oneof`_ ``_all_cross_sell_revenue_micros``.
        all_cross_sell_units_sold (float):
            All cross-sell units sold is the total number of products
            sold as a result of advertising a different product.
            Includes the amount shown in the cross_sell_units_sold
            metric, plus cross-sell units sold from all your conversion
            actions, even if your campaigns are not actively optimizing
            towards them. It's calculated using product info from cart
            data to give more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_cross_sell_units_sold``.
        all_gross_profit_margin (float):
            All gross profit margin is the percentage gross profit you
            made from orders attributed to your ads, after taking out
            the cost of goods sold (COGS). This value is between 0.0 and
            1.0, where 1.0 means 100%. Includes the amount from the
            gross_profit_margin metric, plus gross profit margin across
            all conversion actions, even if your campaigns are not
            actively optimizing towards them. It's calculated using
            product info from cart data to give more detail than
            conversion value alone.

            This field is a member of `oneof`_ ``_all_gross_profit_margin``.
        all_gross_profit_micros (int):
            All gross profit is the total profit made from orders
            attributed to your ads minus the cost of goods sold (COGS).
            Includes the amount from the gross_profit_micros metric,
            plus gross profit from all your conversion actions, even if
            your campaigns are not actively optimizing towards them.
            It's calculated using product info from cart data to give
            more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_gross_profit_micros``.
        all_lead_cost_of_goods_sold_micros (int):
            All lead cost of goods sold is the total cost of products
            sold as a result of advertising the same product. Includes
            the amount shown in the lead_cost_of_goods_sold_micros
            metric, plus lead cost of goods sold from all your
            conversion actions, even if your campaigns are not actively
            optimizing towards them. It's calculated using product info
            from cart data to give more detail than conversion value
            alone.

            This field is a member of `oneof`_ ``_all_lead_cost_of_goods_sold_micros``.
        all_lead_gross_profit_micros (int):
            All lead gross profit is the profit you made from products
            sold as a result of advertising the same product, minus cost
            of goods sold (COGS). Includes the amount from the
            lead_gross_profit_micros metric, plus lead gross profit from
            all your conversion actions, even if your campaigns are not
            actively optimizing towards them. It's calculated using
            product info from cart data to give more detail than
            conversion value alone.

            This field is a member of `oneof`_ ``_all_lead_gross_profit_micros``.
        all_lead_revenue_micros (int):
            All lead revenue is the total amount you made from products
            sold as a result of advertising the same product. Includes
            the amount shown in the lead_revenue_micros metric, plus
            lead revenue from all your conversion actions, even if your
            campaigns are not actively optimizing towards them. It's
            calculated using product info from cart data to give more
            detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_lead_revenue_micros``.
        all_lead_units_sold (float):
            All lead units sold is the total number of products sold as
            a result of advertising the same product. Includes the
            amount shown in the lead_units_sold metric, plus lead units
            sold from all your conversion actions, even if your
            campaigns are not actively optimizing towards them. It's
            calculated using product info from cart data to give more
            detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_lead_units_sold``.
        all_orders (float):
            All orders is total number of purchase
            conversions attributed to your ads. Includes the
            amount from the orders metric, plus orders from
            all your conversion actions, even if your
            campaigns are not actively optimizing towards
            them.
            It's calculated using product info from cart
            data to give more detail than conversion value
            alone.

            This field is a member of `oneof`_ ``_all_orders``.
        all_revenue_micros (int):
            All revenue is the total you made from orders attributed to
            your ads. Includes the amount from the revenue_micros
            metric, plus revenue from all your conversion actions, even
            if your campaigns are not actively optimizing towards them.
            It's calculated using product info from cart data to give
            more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_revenue_micros``.
        all_units_sold (float):
            All units sold is the total number of products sold from
            orders attributed to your ads. Includes the amount from the
            units_sold metric, plus units sold from all your conversion
            actions, even if your campaigns are not actively optimizing
            towards them. It's calculated using product info from cart
            data to give more detail than conversion value alone.

            This field is a member of `oneof`_ ``_all_units_sold``.
        control_cost_per_conversion (float):
            The cost per conversion metric on the control arm of the
            experiment. The treatment cost per conversion value can be
            selected by using ``cost_per_conversion``.

            This field is a member of `oneof`_ ``_control_cost_per_conversion``.
        cost_per_conversion_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on cost per conversion.

            Together with ``cost_per_conversion_change_point_estimate``,
            they describe a confidence interval with a prescribed
            confidence level for the difference being estimated. The
            quantity being estimated is (treatment / control - 1). This
            field specifies the radius of the confidence interval, which
            is centered at
            ``cost_per_conversion_change_point_estimate``.

            This field is a member of `oneof`_ ``_cost_per_conversion_margin_of_error``.
        cost_per_conversion_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on cost per conversion.
            Ranges from 0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on cost per conversion,
            is 3%.

            This field is a member of `oneof`_ ``_cost_per_conversion_p_value``.
        cost_per_conversion_change_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on cost per conversion change.

            Together with ``cost_per_conversion_margin_of_error``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment / control - 1). This field specifies
            the point estimate, which is the center of the confidence
            interval:
            ``(cost_per_conversion_change_point_estimate - cost_per_conversion_margin_of_error, cost_per_conversion_change_point_estimate + cost_per_conversion_margin_of_error)``.

            This field is a member of `oneof`_ ``_cost_per_conversion_change_point_estimate``.
        control_conversions (float):
            The conversions metric on the control arm of the experiment.
            The treatment conversions value can be selected by using
            ``conversions``.

            This field is a member of `oneof`_ ``_control_conversions``.
        conversions_absolute_change_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on conversions absolute change.

            Together with
            ``conversions_absolute_change_point_estimate``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment - control). This field specifies the
            radius of the confidence interval, which is centered at
            ``conversions_absolute_change_point_estimate``.

            This field is a member of `oneof`_ ``_conversions_absolute_change_margin_of_error``.
        conversions_absolute_change_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on conversions absolute
            change. Ranges from 0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on conversions absolute
            change, is 3%.

            This field is a member of `oneof`_ ``_conversions_absolute_change_p_value``.
        conversions_absolute_change_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on conversions absolute change.

            Together with
            ``conversions_absolute_change_margin_of_error``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment - control). This field specifies the
            point estimate, which is the center of the confidence
            interval:
            ``(conversions_absolute_change_point_estimate - conversions_absolute_change_margin_of_error, conversions_absolute_change_point_estimate + conversions_absolute_change_margin_of_error)``.

            This field is a member of `oneof`_ ``_conversions_absolute_change_point_estimate``.
        control_conversion_value_per_cost (float):
            The conversion value per cost metric on the control arm of
            the experiment. The treatment conversion value per cost
            value can be selected by using
            ``conversions_value_per_cost``.

            This field is a member of `oneof`_ ``_control_conversion_value_per_cost``.
        conversion_value_per_cost_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on conversion value per cost.

            Together with
            ``conversion_value_per_cost_change_point_estimate``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment / control - 1). This field specifies
            the radius of the confidence interval, which is centered at
            ``conversion_value_per_cost_change_point_estimate``.

            This field is a member of `oneof`_ ``_conversion_value_per_cost_margin_of_error``.
        conversion_value_per_cost_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on conversion value per
            cost. Ranges from 0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on conversion value per
            cost, is 3%.

            This field is a member of `oneof`_ ``_conversion_value_per_cost_p_value``.
        conversion_value_per_cost_change_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on conversion value per cost change.

            Together with ``conversion_value_per_cost_margin_of_error``,
            they describe a confidence interval with a prescribed
            confidence level for the difference being estimated. The
            quantity being estimated is (treatment / control - 1). This
            field specifies the point estimate, which is the center of
            the confidence interval:
            ``(conversion_value_per_cost_change_point_estimate - conversion_value_per_cost_margin_of_error, conversion_value_per_cost_change_point_estimate + conversion_value_per_cost_margin_of_error)``.

            This field is a member of `oneof`_ ``_conversion_value_per_cost_change_point_estimate``.
        control_cost_micros (int):
            The cost metric on the control arm of the experiment. The
            treatment cost value can be selected by using
            ``cost_micros``.

            This field is a member of `oneof`_ ``_control_cost_micros``.
        cost_micros_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on cost.

            Together with ``cost_micros_change_point_estimate``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment / control - 1). This field specifies
            the radius of the confidence interval, which is centered at
            ``cost_micros_change_point_estimate``.

            This field is a member of `oneof`_ ``_cost_micros_margin_of_error``.
        cost_micros_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on cost. Ranges from 0
            to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on cost, is 3%.

            This field is a member of `oneof`_ ``_cost_micros_p_value``.
        cost_micros_change_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on cost change.

            Together with ``cost_micros_margin_of_error``, they describe
            a confidence interval with a prescribed confidence level for
            the difference being estimated. The quantity being estimated
            is (treatment / control - 1). This field specifies the point
            estimate, which is the center of the confidence interval:
            ``(cost_micros_change_point_estimate - cost_micros_margin_of_error, cost_micros_change_point_estimate + cost_micros_margin_of_error)``.

            This field is a member of `oneof`_ ``_cost_micros_change_point_estimate``.
        control_impressions (int):
            The impressions metric on the control arm of the experiment.
            The treatment impressions value can be selected by using
            ``impressions``.

            This field is a member of `oneof`_ ``_control_impressions``.
        impressions_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on impressions.

            Together with ``impressions_point_estimate``, they describe
            a confidence interval with a prescribed confidence level for
            the difference being estimated. The quantity being estimated
            is (treatment / control - 1). This field specifies the
            radius of the confidence interval, which is centered at
            ``impressions_point_estimate``.

            This field is a member of `oneof`_ ``_impressions_margin_of_error``.
        impressions_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on impressions. Ranges
            from 0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on impressions, is 3%.

            This field is a member of `oneof`_ ``_impressions_p_value``.
        impressions_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on impressions.

            Together with ``impressions_margin_of_error``, they describe
            a confidence interval with a prescribed confidence level for
            the difference being estimated. The quantity being estimated
            is (treatment / control - 1). This field specifies the point
            estimate, which is the center of the confidence interval:
            ``(impressions_point_estimate - impressions_margin_of_error, impressions_point_estimate + impressions_margin_of_error)``.

            This field is a member of `oneof`_ ``_impressions_point_estimate``.
        clicks_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on clicks.

            Together with ``clicks_point_estimate``, they describe a
            confidence interval with a prescribed confidence level for
            the difference being estimated. The quantity being estimated
            is (treatment / control - 1). This field specifies the
            radius of the confidence interval, which is centered at
            ``clicks_point_estimate``.

            This field is a member of `oneof`_ ``_clicks_margin_of_error``.
        clicks_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on clicks. Ranges from
            0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on clicks, is 3%.

            This field is a member of `oneof`_ ``_clicks_p_value``.
        clicks_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on clicks.

            Together with ``clicks_margin_of_error``, they describe a
            confidence interval with a prescribed confidence level for
            the difference being estimated. The quantity being estimated
            is (treatment / control - 1). This field specifies the point
            estimate, which is the center of the confidence interval:
            ``(clicks_point_estimate - clicks_margin_of_error, clicks_point_estimate + clicks_margin_of_error)``.

            This field is a member of `oneof`_ ``_clicks_point_estimate``.
        control_conversion_value (float):
            The conversion value metric on the control arm of the
            experiment. The treatment conversion value can be selected
            by using ``conversions_value``.

            This field is a member of `oneof`_ ``_control_conversion_value``.
        conversion_value_margin_of_error (float):
            The margin of error when estimating the experiment's effect
            on conversion value.

            Together with ``conversion_value_change_point_estimate``,
            they describe a confidence interval with a prescribed
            confidence level for the difference being estimated. The
            quantity being estimated is (treatment / control - 1). This
            field specifies the radius of the confidence interval, which
            is centered at ``conversion_value_change_point_estimate``.

            This field is a member of `oneof`_ ``_conversion_value_margin_of_error``.
        conversion_value_p_value (float):
            The p-value for the null hypothesis that the
            experiment has no effect on conversion value.
            Ranges from 0 to 1.

            Say if the p-value is 0.03, that means the
            probability of observing the data, if the
            experiment has no effect on conversion value, is
            3%.

            This field is a member of `oneof`_ ``_conversion_value_p_value``.
        conversion_value_change_point_estimate (float):
            The point estimate when estimating the experiment's effect
            on conversion value change.

            Together with ``conversion_value_margin_of_error``, they
            describe a confidence interval with a prescribed confidence
            level for the difference being estimated. The quantity being
            estimated is (treatment / control - 1). This field specifies
            the point estimate, which is the center of the confidence
            interval:
            ``(conversion_value_change_point_estimate - conversion_value_margin_of_error, conversion_value_change_point_estimate + conversion_value_margin_of_error)``.

            This field is a member of `oneof`_ ``_conversion_value_change_point_estimate``.
        incremental_conversions (float):
            The estimated number of additional
            conversions directly attributable to the ad
            campaign.

            This field is a member of `oneof`_ ``_incremental_conversions``.
        incremental_conversions_winner_score (float):
            The probability that this experiment arm is
            the winner for incremental conversions. This
            value is between 0.0 and 1.0.

            This field is a member of `oneof`_ ``_incremental_conversions_winner_score``.
        incremental_conversion_value (float):
            The estimated additional conversion value the
            ads generated. Measures the incremental revenue
            or value from your campaigns.

            This field is a member of `oneof`_ ``_incremental_conversion_value``.
        incremental_conversion_value_winner_score (float):
            The probability that this experiment arm is
            the winner for incremental conversion value.
            This value is between 0.0 and 1.0.

            This field is a member of `oneof`_ ``_incremental_conversion_value_winner_score``.
        conversion_lift_baseline_conversions (float):
            Represents the number of conversions that
            would have occurred naturally without ad
            exposure, based on the behavior of the control
            group. Often referred to as "Control"
            conversions.

            This field is a member of `oneof`_ ``_conversion_lift_baseline_conversions``.
        conversion_lift_baseline_conversion_value (float):
            Represents the baseline conversion value from
            users not exposed to the ads.

            This field is a member of `oneof`_ ``_conversion_lift_baseline_conversion_value``.
        conversion_lift_exposed_conversions (float):
            Represents the total conversions from users
            who were exposed to the ads. Also referred to as
            "Treatment" conversions.

            This field is a member of `oneof`_ ``_conversion_lift_exposed_conversions``.
        conversion_lift_exposed_conversion_value (float):
            Represents the total conversion value from
            users exposed to the ads.

            This field is a member of `oneof`_ ``_conversion_lift_exposed_conversion_value``.
        cost_per_incremental_conversion (float):
            The estimated cost incurred for each
            additional conversion generated by the campaign.
            This is the Incremental Cost Per Acquisition
            (iCPA).

            This field is a member of `oneof`_ ``_cost_per_incremental_conversion``.
        cost_per_incremental_conversion_winner_score (float):
            The probability that this experiment arm is
            the winner for cost per incremental conversion.
            This value is between 0.0 and 1.0.

            This field is a member of `oneof`_ ``_cost_per_incremental_conversion_winner_score``.
        cost_per_incremental_conversion_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for
            cost_per_incremental_conversion. The lowest likely cost you
            paid per incremental conversion.

            This field is a member of `oneof`_ ``_cost_per_incremental_conversion_p90_lower_bound``.
        cost_per_incremental_conversion_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for
            cost_per_incremental_conversion. The highest likely cost you
            paid per incremental conversion.

            This field is a member of `oneof`_ ``_cost_per_incremental_conversion_p90_upper_bound``.
        incremental_conversions_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for
            incremental_conversions. The "conservative" estimate of your
            success. It is the minimum number of additional sales you
            can be 90% sure were caused by your ads.

            This field is a member of `oneof`_ ``_incremental_conversions_p90_lower_bound``.
        incremental_conversions_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for
            incremental_conversions. The "optimistic" estimate of your
            success. It is the maximum number of additional sales likely
            driven by your ads.

            This field is a member of `oneof`_ ``_incremental_conversions_p90_upper_bound``.
        incremental_conversions_p_value (float):
            The conversions p-value provides a measure of
            the statistical significance for the detected
            lift in conversions. It calculates the
            likelihood that your incremental conversions
            were driven by ad performance rather than being
            a merely random occurrence.

            This field is a member of `oneof`_ ``_incremental_conversions_p_value``.
        incremental_conversion_value_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for
            incremental_conversion_value. Shows the minimum amount of
            extra revenue ($) you can be 90% certain was generated by
            the campaign.

            This field is a member of `oneof`_ ``_incremental_conversion_value_p90_lower_bound``.
        incremental_conversion_value_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for
            incremental_conversion_value. The highest amount of extra
            revenue ($) likely generated by the campaign.

            This field is a member of `oneof`_ ``_incremental_conversion_value_p90_upper_bound``.
        incremental_conversion_value_p_value (float):
            The conversions value p-value provides a
            measure of the statistical significance for the
            detected lift in conversions value. It
            calculates the likelihood that your incremental
            conversion value was driven by ad performance
            rather than being a merely random occurrence.

            This field is a member of `oneof`_ ``_incremental_conversion_value_p_value``.
        incremental_conversion_value_per_cost (float):
            The incremental return on ad spend (iROAS),
            calculated as the additional conversion value
            generated per unit of campaign cost. Measures
            the return on your ad spend in terms of
            incremental value.

            This field is a member of `oneof`_ ``_incremental_conversion_value_per_cost``.
        incremental_conversion_value_per_cost_winner_score (float):
            The probability that this experiment arm is
            the winner for incremental conversion value per
            cost. This value is between 0.0 and 1.0.

            This field is a member of `oneof`_ ``_incremental_conversion_value_per_cost_winner_score``.
        incremental_conversion_value_per_cost_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for incremental conversion value per
            cost. The "Guaranteed" return. Even if the data
            is noisy, you can be 90% sure your return was at
            least this high.

            This field is a member of `oneof`_ ``_incremental_conversion_value_per_cost_p90_lower_bound``.
        incremental_conversion_value_per_cost_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for incremental conversion value per
            cost. The "Potential" return. The maximum likely
            revenue generated for every dollar spent.

            This field is a member of `oneof`_ ``_incremental_conversion_value_per_cost_p90_upper_bound``.
        relative_conversion_lift (float):
            The percentage increase in conversions in the
            exposed group compared to the control group.

            This field is a member of `oneof`_ ``_relative_conversion_lift``.
        relative_conversion_lift_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for
            relative_conversion_lift. The minimum percentage increase
            you can be 90% sure occurred.

            This field is a member of `oneof`_ ``_relative_conversion_lift_p90_lower_bound``.
        relative_conversion_lift_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for
            relative_conversion_lift. The maximum percentage increase
            you can be 90% sure occurred.

            This field is a member of `oneof`_ ``_relative_conversion_lift_p90_upper_bound``.
        relative_conversion_value_lift (float):
            The percentage increase in conversion value
            in the exposed group compared to the control
            group.

            This field is a member of `oneof`_ ``_relative_conversion_value_lift``.
        relative_conversion_value_lift_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for
            relative_conversion_value_lift. The lowest likely percentage
            of incremental revenue the ads generated.

            This field is a member of `oneof`_ ``_relative_conversion_value_lift_p90_lower_bound``.
        relative_conversion_value_lift_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for
            relative_conversion_value_lift. The highest likely
            percentage of incremental revenue the ads generated.

            This field is a member of `oneof`_ ``_relative_conversion_value_lift_p90_upper_bound``.
        absolute_brand_lift (float):
            These metrics estimate the additional brand
            lift directly attributable to the ad campaign.

            This field is a member of `oneof`_ ``_absolute_brand_lift``.
        absolute_brand_lift_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for absolute brand lift. The "conservative"
            estimate of your success. It is the minimum
            increase you can be 90% sure was caused by your
            ads.

            This field is a member of `oneof`_ ``_absolute_brand_lift_p90_lower_bound``.
        absolute_brand_lift_p90_upper_bound (float):
            Upper bound of the 90% confidence interval
            for absolute brand lift. The "optimistic"
            estimate of your success. It is the maximum
            increase likely driven by your ads.

            This field is a member of `oneof`_ ``_absolute_brand_lift_p90_upper_bound``.
        absolute_brand_lift_p_value (float):
            The p-value provides a measure of the
            statistical significance for the detected brand
            lift. It calculates the likelihood that your
            incremental lift was driven by ad performance
            rather than being a merely random occurrence.
            Achieving a low score of 0.10 indicates 90%
            confidence that your advertising efforts
            directly generated the additional lift.

            This field is a member of `oneof`_ ``_absolute_brand_lift_p_value``.
        brand_lift_baseline_positive_response_rate (float):
            Represents the rate of positive responses
            that would have occurred naturally without ad
            exposure, based on the behavior of the control
            group. Also referred to as "Control" responses.
            Provides the baseline level of brand perception
            that occurred naturally.

            This field is a member of `oneof`_ ``_brand_lift_baseline_positive_response_rate``.
        brand_lift_baseline_positive_response_rate_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for the baseline positive response rate.
            Represents the conservative baseline rate of
            positive brand responses you could expect
            naturally without ad exposure.

            This field is a member of `oneof`_ ``_brand_lift_baseline_positive_response_rate_p90_lower_bound``.
        brand_lift_baseline_positive_response_rate_p90_upper_bound (float):
            Upper bound of the 90% confidence interval
            for the baseline positive response rate.
            Represents the optimistic baseline rate of
            positive brand responses expected naturally
            without ad exposure.

            This field is a member of `oneof`_ ``_brand_lift_baseline_positive_response_rate_p90_upper_bound``.
        brand_lift_exposed_positive_responder_fractional_cookies (float):
            Estimated unique users showing interest in
            the exposed group. This value is "fractional"
            because it represents a statistical estimate
            rather than a raw headcount.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_responder_fractional_cookies``.
        brand_lift_exposed_positive_responder_fractional_cookies_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for the estimated number of unique
            cookies within the ad-exposed group that are
            estimated to have a positive brand attitude, as
            measured by the Brand Lift survey.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_responder_fractional_cookies_p90_lower_bound``.
        brand_lift_exposed_positive_responder_fractional_cookies_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for the estimated number of unique
            cookies within the ad-exposed group that are
            estimated to have experienced a positive shift
            in brand attitude, as measured by the Brand Lift
            survey.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_responder_fractional_cookies_p90_upper_bound``.
        brand_lift_exposed_positive_response_rate (float):
            Represents the rate of positive responses
            from users who were exposed to the ads. Also
            referred to as "Treatment" responses. Shows
            total positive response rate when users were
            exposed to your ads.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_response_rate``.
        brand_lift_exposed_positive_response_rate_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for the exposed positive response rate.
            Represents the conservative estimate of positive
            brand responses among users exposed to your ads.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_response_rate_p90_lower_bound``.
        brand_lift_exposed_positive_response_rate_p90_upper_bound (float):
            Upper bound of the 90% confidence interval
            for the exposed positive response rate.
            Represents the maximum estimate of positive
            brand responses among users exposed to your ads.

            This field is a member of `oneof`_ ``_brand_lift_exposed_positive_response_rate_p90_upper_bound``.
        brand_lift_responses_exposed (float):
            The number of survey responses from users who
            were exposed to the ads.

            This field is a member of `oneof`_ ``_brand_lift_responses_exposed``.
        brand_lift_responses_suppressed (float):
            Brand lift responses suppressed.

            This field is a member of `oneof`_ ``_brand_lift_responses_suppressed``.
        brand_lift_suppressed_positive_responder_fractional_cookies (float):
            Estimated unique users showing interest in
            the control/suppressed group. This value is
            "fractional" because it represents a statistical
            estimate.

            This field is a member of `oneof`_ ``_brand_lift_suppressed_positive_responder_fractional_cookies``.
        brand_lift_suppressed_positive_responder_fractional_cookies_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for the estimated number of fractional cookies
            within the control group that are categorized as
            positive responders. This lower bound provides a
            statistically supported minimum value for the
            total fractional cookies in the control group
            showing a positive brand attitude.

            This field is a member of `oneof`_ ``_brand_lift_suppressed_positive_responder_fractional_cookies_p90_lower_bound``.
        brand_lift_suppressed_positive_responder_fractional_cookies_p90_upper_bound (float):
            Represents the upper bound of the 90%
            confidence interval for the estimated number of
            fractional cookies within the control group that
            are categorized as positive responders. This
            upper bound provides a statistically supported
            maximum value for the total fractional cookies
            in the control group showing a positive brand
            attitude.

            This field is a member of `oneof`_ ``_brand_lift_suppressed_positive_responder_fractional_cookies_p90_upper_bound``.
        brand_lift_total_responses (float):
            The total number of survey responses
            collected across both the exposed and control
            groups.

            This field is a member of `oneof`_ ``_brand_lift_total_responses``.
        cost_per_lifted_cookie (float):
            The estimated cost incurred for each
            additional person moved to a positive brand
            state by the campaign. Helps assess the
            cost-effectiveness of your ad spend in driving
            brand growth.

            This field is a member of `oneof`_ ``_cost_per_lifted_cookie``.
        cost_per_lifted_cookie_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for the cost per lifted cookie. Represents the
            optimistic (lowest cost) estimate for moving a
            user to a positive brand state.

            This field is a member of `oneof`_ ``_cost_per_lifted_cookie_p90_lower_bound``.
        cost_per_lifted_cookie_p90_upper_bound (float):
            Upper bound of the 90% confidence interval
            for the cost per lifted cookie. Represents the
            conservative (highest cost) estimate for moving
            a user to a positive brand state.

            This field is a member of `oneof`_ ``_cost_per_lifted_cookie_p90_upper_bound``.
        fractional_lifted_cookies (float):
            Estimated number of unique users who were
            moved to a positive brand state directly by the
            campaign (that is, lifted users).

            This field is a member of `oneof`_ ``_fractional_lifted_cookies``.
        fractional_lifted_cookies_p90_lower_bound (float):
            The lower bound of the 90% confidence interval for the
            fractional_lifted_cookies metric. This value represents a
            statistically conservative estimate of the minimum number of
            cookies for whom a positive Brand Lift is attributed to the
            ad exposure.

            This field is a member of `oneof`_ ``_fractional_lifted_cookies_p90_lower_bound``.
        fractional_lifted_cookies_p90_upper_bound (float):
            The upper bound of the 90% confidence interval for the
            fractional_lifted_cookies metric. This value represents a
            statistically optimistic estimate of the maximum number of
            cookies that may have experienced a positive Brand Lift.

            This field is a member of `oneof`_ ``_fractional_lifted_cookies_p90_upper_bound``.
        headroom_brand_lift (float):
            The increase in positive brand responses
            relative to the total potential growth
            remaining.

            This field is a member of `oneof`_ ``_headroom_brand_lift``.
        headroom_brand_lift_p90_lower_bound (float):
            Lower bound of the 90% confidence interval
            for headroom brand lift. The minimum growth rate
            relative to remaining brand potential you can be
            90% confident was driven by your ads.

            This field is a member of `oneof`_ ``_headroom_brand_lift_p90_lower_bound``.
        headroom_brand_lift_p90_upper_bound (float):
            Upper bound of the 90% confidence interval
            for headroom brand lift. The maximum growth rate
            relative to remaining brand potential likely
            driven by your ads.

            This field is a member of `oneof`_ ``_headroom_brand_lift_p90_upper_bound``.
        relative_brand_lift (float):
            The percentage increase in positive responses
            in the exposed group compared to the control
            group.

            This field is a member of `oneof`_ ``_relative_brand_lift``.
        relative_brand_lift_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for Relative Brand Lift. Represents the
            minimum percentage increase in positive brand
            perception among users who were exposed to the
            ads, relative to the baseline positive response
            rate observed in the control group.

            This field is a member of `oneof`_ ``_relative_brand_lift_p90_lower_bound``.
        relative_brand_lift_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for Relative Brand Lift. Represents the
            maximum percentage increase in positive brand
            perception in the ad-exposed group, relative to
            the control group's baseline positive response
            rate, at a 90% confidence level.

            This field is a member of `oneof`_ ``_relative_brand_lift_p90_upper_bound``.
        youtube_comments (int):
            The number of comments on YouTube Shorts
            videos attributed to ad impressions.

            This field is a member of `oneof`_ ``_youtube_comments``.
        youtube_likes (int):
            The number of likes on YouTube Shorts videos
            attributed to ad impressions.

            This field is a member of `oneof`_ ``_youtube_likes``.
        youtube_shares (int):
            The number of shares on YouTube Shorts videos
            attributed to ad impressions.

            This field is a member of `oneof`_ ``_youtube_shares``.
        original_conversion_value (float):
            The original conversion value from biddable
            conversions. This is the unadjusted value of
            conversions before any value rule adjustments,
            such as conversion value rules or lifecycle
            goals adjustments are applied.

            This field is a member of `oneof`_ ``_original_conversion_value``.
        vertical_ads_potential_impressions (int):
            Potential impressions representing the total
            view-capped eligible impressions available
            across the query context.

            This field is a member of `oneof`_ ``_vertical_ads_potential_impressions``.
        vertical_ads_average_booking_value_micros (int):
            Click-weighted average daily rate in micros,
            including taxes and fees, over the total length
            of stay.

            This field is a member of `oneof`_ ``_vertical_ads_average_booking_value_micros``.
        vertical_ads_price_difference_percentage (float):
            Percentage delta comparing the advertiser's
            offered price against the lowest competing price
            for the same property.

            This field is a member of `oneof`_ ``_vertical_ads_price_difference_percentage``.
        relative_search_lift (float):
            The difference in search query volume between
            the exposed and control groups, expressed as a
            fraction of search queries in the control group.
            This indicates the percentage increase in search
            activity driven by ad exposure.

            This field is a member of `oneof`_ ``_relative_search_lift``.
        relative_search_lift_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for relative search lift. Represents a
            statistically conservative estimate of the
            minimum percentage increase in search activity
            attributable to ad exposure.

            This field is a member of `oneof`_ ``_relative_search_lift_p90_lower_bound``.
        relative_search_lift_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for relative search lift. Represents a
            statistically optimistic estimate of the maximum
            percentage increase in search activity
            attributable to ad exposure.

            This field is a member of `oneof`_ ``_relative_search_lift_p90_upper_bound``.
        incremental_searches_p_value (float):
            The p-value for incremental searches.
            Represents the statistical probability that the
            observed increase in search queries occurred by
            chance rather than being caused by the ad
            exposure.

            This field is a member of `oneof`_ ``_incremental_searches_p_value``.
        search_lift_cost_micros (int):
            The total cost (in micros) of ad impressions
            served for this Search Lift measurement slice
            during the study flight. One million is
            equivalent to one unit of currency.

            This field is a member of `oneof`_ ``_search_lift_cost_micros``.
        search_lift_impressions (int):
            The total number of ad impressions served for
            this Search Lift measurement slice during the
            study flight.

            This field is a member of `oneof`_ ``_search_lift_impressions``.
        normalized_incremental_searches (float):
            The estimated number of incremental search
            queries driven by ad exposure, normalized across
            exposed and control groups. This metric is only
            reported when lift is statistically positive.

            This field is a member of `oneof`_ ``_normalized_incremental_searches``.
        normalized_incremental_searches_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for normalized incremental searches.
            Represents a statistically conservative estimate
            of the minimum additional search queries driven
            by ad exposure.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_p90_lower_bound``.
        normalized_incremental_searches_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for normalized incremental searches.
            Represents a statistically optimistic estimate
            of the maximum additional search queries driven
            by ad exposure.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_p90_upper_bound``.
        normalized_incremental_searches_per_cost (float):
            The estimated number of incremental search
            queries generated per unit of ad spend (in
            advertiser currency). Measures the cost
            efficiency of the campaign in driving search
            behavior. Only reported when lift is
            statistically positive.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_cost``.
        normalized_incremental_searches_per_cost_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for normalized incremental searches per
            cost.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_cost_p90_lower_bound``.
        normalized_incremental_searches_per_cost_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for normalized incremental searches per
            cost.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_cost_p90_upper_bound``.
        normalized_incremental_searches_per_impression (float):
            The estimated number of incremental search
            queries generated per ad impression. Measures
            the effectiveness of each ad exposure in driving
            search behavior. Only reported when lift is
            statistically positive.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_impression``.
        normalized_incremental_searches_per_impression_p90_lower_bound (float):
            The lower bound of the 90% confidence
            interval for normalized incremental searches per
            impression.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_impression_p90_lower_bound``.
        normalized_incremental_searches_per_impression_p90_upper_bound (float):
            The upper bound of the 90% confidence
            interval for normalized incremental searches per
            impression.

            This field is a member of `oneof`_ ``_normalized_incremental_searches_per_impression_p90_upper_bound``.
        unique_users_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad at
            least once within the selected date range.

            This field is a member of `oneof`_ ``_unique_users_info``.
        unique_users_two_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad two
            or more times within the selected date range.

            This field is a member of `oneof`_ ``_unique_users_two_plus_info``.
        unique_users_three_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            three or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_three_plus_info``.
        unique_users_four_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            four or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_four_plus_info``.
        unique_users_five_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            five or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_five_plus_info``.
        unique_users_six_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad six
            or more times within the selected date range.

            This field is a member of `oneof`_ ``_unique_users_six_plus_info``.
        unique_users_seven_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            seven or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_seven_plus_info``.
        unique_users_eight_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            eight or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_eight_plus_info``.
        unique_users_nine_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad
            nine or more times within the selected date
            range.

            This field is a member of `oneof`_ ``_unique_users_nine_plus_info``.
        unique_users_ten_plus_info (google.ads.googleads.v26.common.types.ReachMetricInfo):
            Additional information (e.g. quality of reach
            data) about the metric representing the number
            of unique individuals who were shown your ad ten
            or more times within the selected date range.

            This field is a member of `oneof`_ ``_unique_users_ten_plus_info``.
        partner_match_impressions (int):
            The number of impressions of ads shown to users in Partner
            Match user lists. An impression is counted for every Partner
            Match user list that contains the user who was shown the ad,
            so summing this metric across user lists can count the same
            impression more than once. This metric is only available in
            the ``partner_match_user_list_view`` report.

            This field is a member of `oneof`_ ``_partner_match_impressions``.
        partner_match_cost_micros (int):
            The media cost of ads shown to users in Partner Match user
            lists, in micros of the customer's currency. The cost is
            counted for every Partner Match user list that contains the
            user who was shown the ad, so summing this metric across
            user lists can count the same cost more than once. This
            metric is only available in the
            ``partner_match_user_list_view`` report.

            This field is a member of `oneof`_ ``_partner_match_cost_micros``.
        search_lift_outcome (google.ads.googleads.v26.enums.types.LiftOutcomeEnum.LiftOutcome):
            The statistical outcome of a Search Lift
            study query.
        conversion_lift_outcome (google.ads.googleads.v26.enums.types.LiftOutcomeEnum.LiftOutcome):
            The statistical outcome of a Conversion Lift
            or A/B + Lift study query.
        brand_lift_outcome (google.ads.googleads.v26.enums.types.LiftOutcomeEnum.LiftOutcome):
            The statistical outcome of a Brand Lift study
            query.
    """

    absolute_top_impression_percentage: float = proto.Field(
        proto.DOUBLE,
        number=183,
        optional=True,
    )
    active_view_cpm: float = proto.Field(
        proto.DOUBLE,
        number=184,
        optional=True,
    )
    active_view_ctr: float = proto.Field(
        proto.DOUBLE,
        number=185,
        optional=True,
    )
    active_view_impressions: int = proto.Field(
        proto.INT64,
        number=186,
        optional=True,
    )
    active_view_measurability: float = proto.Field(
        proto.DOUBLE,
        number=187,
        optional=True,
    )
    active_view_measurable_cost_micros: int = proto.Field(
        proto.INT64,
        number=188,
        optional=True,
    )
    active_view_measurable_impressions: int = proto.Field(
        proto.INT64,
        number=189,
        optional=True,
    )
    active_view_viewability: float = proto.Field(
        proto.DOUBLE,
        number=190,
        optional=True,
    )
    all_conversions_from_interactions_rate: float = proto.Field(
        proto.DOUBLE,
        number=191,
        optional=True,
    )
    all_conversions_value: float = proto.Field(
        proto.DOUBLE,
        number=192,
        optional=True,
    )
    all_conversions_value_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=240,
        optional=True,
    )
    all_new_customer_lifetime_value: float = proto.Field(
        proto.DOUBLE,
        number=294,
        optional=True,
    )
    all_conversions: float = proto.Field(
        proto.DOUBLE,
        number=193,
        optional=True,
    )
    all_conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=241,
        optional=True,
    )
    all_conversions_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=194,
        optional=True,
    )
    all_conversions_from_click_to_call: float = proto.Field(
        proto.DOUBLE,
        number=195,
        optional=True,
    )
    all_conversions_from_directions: float = proto.Field(
        proto.DOUBLE,
        number=196,
        optional=True,
    )
    all_conversions_from_interactions_value_per_interaction: float = (
        proto.Field(
            proto.DOUBLE,
            number=197,
            optional=True,
        )
    )
    all_conversions_from_menu: float = proto.Field(
        proto.DOUBLE,
        number=198,
        optional=True,
    )
    all_conversions_from_order: float = proto.Field(
        proto.DOUBLE,
        number=199,
        optional=True,
    )
    all_conversions_from_other_engagement: float = proto.Field(
        proto.DOUBLE,
        number=200,
        optional=True,
    )
    all_conversions_from_store_visit: float = proto.Field(
        proto.DOUBLE,
        number=201,
        optional=True,
    )
    all_conversions_from_store_website: float = proto.Field(
        proto.DOUBLE,
        number=202,
        optional=True,
    )
    auction_insight_search_absolute_top_impression_percentage: float = (
        proto.Field(
            proto.DOUBLE,
            number=258,
            optional=True,
        )
    )
    auction_insight_search_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=259,
        optional=True,
    )
    auction_insight_search_outranking_share: float = proto.Field(
        proto.DOUBLE,
        number=260,
        optional=True,
    )
    auction_insight_search_overlap_rate: float = proto.Field(
        proto.DOUBLE,
        number=261,
        optional=True,
    )
    auction_insight_search_position_above_rate: float = proto.Field(
        proto.DOUBLE,
        number=262,
        optional=True,
    )
    auction_insight_search_top_impression_percentage: float = proto.Field(
        proto.DOUBLE,
        number=263,
        optional=True,
    )
    average_cost: float = proto.Field(
        proto.DOUBLE,
        number=203,
        optional=True,
    )
    average_cpc: float = proto.Field(
        proto.DOUBLE,
        number=204,
        optional=True,
    )
    average_cpe: float = proto.Field(
        proto.DOUBLE,
        number=205,
        optional=True,
    )
    average_cpm: float = proto.Field(
        proto.DOUBLE,
        number=206,
        optional=True,
    )
    trueview_average_cpv: float = proto.Field(
        proto.DOUBLE,
        number=405,
        optional=True,
    )
    average_page_views: float = proto.Field(
        proto.DOUBLE,
        number=208,
        optional=True,
    )
    average_time_on_site: float = proto.Field(
        proto.DOUBLE,
        number=209,
        optional=True,
    )
    benchmark_average_max_cpc: float = proto.Field(
        proto.DOUBLE,
        number=210,
        optional=True,
    )
    biddable_app_install_conversions: float = proto.Field(
        proto.DOUBLE,
        number=254,
        optional=True,
    )
    biddable_app_post_install_conversions: float = proto.Field(
        proto.DOUBLE,
        number=255,
        optional=True,
    )
    biddable_cohort_app_post_install_conversions: float = proto.Field(
        proto.DOUBLE,
        number=378,
        optional=True,
    )
    benchmark_ctr: float = proto.Field(
        proto.DOUBLE,
        number=211,
        optional=True,
    )
    bounce_rate: float = proto.Field(
        proto.DOUBLE,
        number=212,
        optional=True,
    )
    clicks: int = proto.Field(
        proto.INT64,
        number=131,
        optional=True,
    )
    control_clicks: int = proto.Field(
        proto.INT64,
        number=443,
        optional=True,
    )
    combined_clicks: int = proto.Field(
        proto.INT64,
        number=156,
        optional=True,
    )
    combined_clicks_per_query: float = proto.Field(
        proto.DOUBLE,
        number=157,
        optional=True,
    )
    combined_queries: int = proto.Field(
        proto.INT64,
        number=158,
        optional=True,
    )
    content_budget_lost_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=159,
        optional=True,
    )
    content_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=160,
        optional=True,
    )
    conversion_last_received_request_date_time: str = proto.Field(
        proto.STRING,
        number=161,
        optional=True,
    )
    conversion_last_conversion_date: str = proto.Field(
        proto.STRING,
        number=162,
        optional=True,
    )
    content_rank_lost_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=163,
        optional=True,
    )
    conversions_from_interactions_rate: float = proto.Field(
        proto.DOUBLE,
        number=164,
        optional=True,
    )
    conversions_value: float = proto.Field(
        proto.DOUBLE,
        number=165,
        optional=True,
    )
    conversions_value_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=242,
        optional=True,
    )
    new_customer_lifetime_value: float = proto.Field(
        proto.DOUBLE,
        number=293,
        optional=True,
    )
    conversions_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=166,
        optional=True,
    )
    conversions_from_interactions_value_per_interaction: float = proto.Field(
        proto.DOUBLE,
        number=167,
        optional=True,
    )
    conversions: float = proto.Field(
        proto.DOUBLE,
        number=168,
        optional=True,
    )
    conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=243,
        optional=True,
    )
    cost_micros: int = proto.Field(
        proto.INT64,
        number=169,
        optional=True,
    )
    cost_per_all_conversions: float = proto.Field(
        proto.DOUBLE,
        number=170,
        optional=True,
    )
    cost_per_conversion: float = proto.Field(
        proto.DOUBLE,
        number=171,
        optional=True,
    )
    cost_per_current_model_attributed_conversion: float = proto.Field(
        proto.DOUBLE,
        number=172,
        optional=True,
    )
    cross_device_conversions: float = proto.Field(
        proto.DOUBLE,
        number=173,
        optional=True,
    )
    cross_device_conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=372,
        optional=True,
    )
    cross_device_conversions_value: float = proto.Field(
        proto.DOUBLE,
        number=253,
        optional=True,
    )
    cross_device_conversions_value_micros: int = proto.Field(
        proto.INT64,
        number=312,
        optional=True,
    )
    cross_device_conversions_value_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=373,
        optional=True,
    )
    ctr: float = proto.Field(
        proto.DOUBLE,
        number=174,
        optional=True,
    )
    current_model_attributed_conversions: float = proto.Field(
        proto.DOUBLE,
        number=175,
        optional=True,
    )
    current_model_attributed_conversions_from_interactions_rate: float = (
        proto.Field(
            proto.DOUBLE,
            number=176,
            optional=True,
        )
    )
    current_model_attributed_conversions_from_interactions_value_per_interaction: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=177,
        optional=True,
    )
    current_model_attributed_conversions_value: float = proto.Field(
        proto.DOUBLE,
        number=178,
        optional=True,
    )
    current_model_attributed_conversions_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=179,
        optional=True,
    )
    engagement_rate: float = proto.Field(
        proto.DOUBLE,
        number=180,
        optional=True,
    )
    engagements: int = proto.Field(
        proto.INT64,
        number=181,
        optional=True,
    )
    hotel_average_lead_value_micros: float = proto.Field(
        proto.DOUBLE,
        number=213,
        optional=True,
    )
    hotel_commission_rate_micros: int = proto.Field(
        proto.INT64,
        number=256,
        optional=True,
    )
    hotel_expected_commission_cost: float = proto.Field(
        proto.DOUBLE,
        number=257,
        optional=True,
    )
    hotel_price_difference_percentage: float = proto.Field(
        proto.DOUBLE,
        number=214,
        optional=True,
    )
    hotel_eligible_impressions: int = proto.Field(
        proto.INT64,
        number=215,
        optional=True,
    )
    historical_creative_quality_score: (
        quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket
    ) = proto.Field(
        proto.ENUM,
        number=80,
        enum=quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket,
    )
    historical_landing_page_quality_score: (
        quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket
    ) = proto.Field(
        proto.ENUM,
        number=81,
        enum=quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket,
    )
    historical_quality_score: int = proto.Field(
        proto.INT64,
        number=216,
        optional=True,
    )
    historical_search_predicted_ctr: (
        quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket
    ) = proto.Field(
        proto.ENUM,
        number=83,
        enum=quality_score_bucket.QualityScoreBucketEnum.QualityScoreBucket,
    )
    gmail_forwards: int = proto.Field(
        proto.INT64,
        number=217,
        optional=True,
    )
    gmail_saves: int = proto.Field(
        proto.INT64,
        number=218,
        optional=True,
    )
    gmail_secondary_clicks: int = proto.Field(
        proto.INT64,
        number=219,
        optional=True,
    )
    impressions_from_store_reach: int = proto.Field(
        proto.INT64,
        number=220,
        optional=True,
    )
    impressions: int = proto.Field(
        proto.INT64,
        number=221,
        optional=True,
    )
    interaction_rate: float = proto.Field(
        proto.DOUBLE,
        number=222,
        optional=True,
    )
    interactions: int = proto.Field(
        proto.INT64,
        number=223,
        optional=True,
    )
    interaction_event_types: MutableSequence[
        interaction_event_type.InteractionEventTypeEnum.InteractionEventType
    ] = proto.RepeatedField(
        proto.ENUM,
        number=100,
        enum=interaction_event_type.InteractionEventTypeEnum.InteractionEventType,
    )
    invalid_click_rate: float = proto.Field(
        proto.DOUBLE,
        number=224,
        optional=True,
    )
    invalid_clicks: int = proto.Field(
        proto.INT64,
        number=225,
        optional=True,
    )
    general_invalid_click_rate: float = proto.Field(
        proto.DOUBLE,
        number=370,
        optional=True,
    )
    general_invalid_clicks: int = proto.Field(
        proto.INT64,
        number=371,
        optional=True,
    )
    message_chats: int = proto.Field(
        proto.INT64,
        number=226,
        optional=True,
    )
    message_impressions: int = proto.Field(
        proto.INT64,
        number=227,
        optional=True,
    )
    message_chat_rate: float = proto.Field(
        proto.DOUBLE,
        number=228,
        optional=True,
    )
    mobile_friendly_clicks_percentage: float = proto.Field(
        proto.DOUBLE,
        number=229,
        optional=True,
    )
    optimization_score_uplift: float = proto.Field(
        proto.DOUBLE,
        number=247,
        optional=True,
    )
    optimization_score_url: str = proto.Field(
        proto.STRING,
        number=248,
        optional=True,
    )
    organic_clicks: int = proto.Field(
        proto.INT64,
        number=230,
        optional=True,
    )
    organic_clicks_per_query: float = proto.Field(
        proto.DOUBLE,
        number=231,
        optional=True,
    )
    organic_impressions: int = proto.Field(
        proto.INT64,
        number=232,
        optional=True,
    )
    organic_impressions_per_query: float = proto.Field(
        proto.DOUBLE,
        number=233,
        optional=True,
    )
    organic_queries: int = proto.Field(
        proto.INT64,
        number=234,
        optional=True,
    )
    percent_new_visitors: float = proto.Field(
        proto.DOUBLE,
        number=235,
        optional=True,
    )
    phone_calls: int = proto.Field(
        proto.INT64,
        number=236,
        optional=True,
    )
    phone_impressions: int = proto.Field(
        proto.INT64,
        number=237,
        optional=True,
    )
    phone_through_rate: float = proto.Field(
        proto.DOUBLE,
        number=238,
        optional=True,
    )
    relative_ctr: float = proto.Field(
        proto.DOUBLE,
        number=239,
        optional=True,
    )
    search_absolute_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=136,
        optional=True,
    )
    search_budget_lost_absolute_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=137,
        optional=True,
    )
    search_budget_lost_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=138,
        optional=True,
    )
    search_budget_lost_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=139,
        optional=True,
    )
    search_click_share: float = proto.Field(
        proto.DOUBLE,
        number=140,
        optional=True,
    )
    search_exact_match_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=141,
        optional=True,
    )
    search_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=142,
        optional=True,
    )
    search_rank_lost_absolute_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=143,
        optional=True,
    )
    search_rank_lost_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=144,
        optional=True,
    )
    search_rank_lost_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=145,
        optional=True,
    )
    search_top_impression_share: float = proto.Field(
        proto.DOUBLE,
        number=146,
        optional=True,
    )
    search_volume: "SearchVolumeRange" = proto.Field(
        proto.MESSAGE,
        number=295,
        optional=True,
        message="SearchVolumeRange",
    )
    speed_score: int = proto.Field(
        proto.INT64,
        number=147,
        optional=True,
    )
    average_target_cpa_micros: int = proto.Field(
        proto.INT64,
        number=290,
        optional=True,
    )
    average_target_roas: float = proto.Field(
        proto.DOUBLE,
        number=250,
        optional=True,
    )
    top_impression_percentage: float = proto.Field(
        proto.DOUBLE,
        number=148,
        optional=True,
    )
    valid_accelerated_mobile_pages_clicks_percentage: float = proto.Field(
        proto.DOUBLE,
        number=149,
        optional=True,
    )
    value_per_all_conversions: float = proto.Field(
        proto.DOUBLE,
        number=150,
        optional=True,
    )
    value_per_all_conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=244,
        optional=True,
    )
    value_per_conversion: float = proto.Field(
        proto.DOUBLE,
        number=151,
        optional=True,
    )
    value_per_conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=245,
        optional=True,
    )
    value_per_current_model_attributed_conversion: float = proto.Field(
        proto.DOUBLE,
        number=152,
        optional=True,
    )
    video_quartile_p100_rate: float = proto.Field(
        proto.DOUBLE,
        number=132,
        optional=True,
    )
    video_quartile_p25_rate: float = proto.Field(
        proto.DOUBLE,
        number=133,
        optional=True,
    )
    video_quartile_p50_rate: float = proto.Field(
        proto.DOUBLE,
        number=134,
        optional=True,
    )
    video_quartile_p75_rate: float = proto.Field(
        proto.DOUBLE,
        number=135,
        optional=True,
    )
    video_trueview_view_rate: float = proto.Field(
        proto.DOUBLE,
        number=406,
        optional=True,
    )
    video_trueview_views: int = proto.Field(
        proto.INT64,
        number=407,
        optional=True,
    )
    view_through_conversions: int = proto.Field(
        proto.INT64,
        number=155,
        optional=True,
    )
    sk_ad_network_installs: int = proto.Field(
        proto.INT64,
        number=246,
    )
    sk_ad_network_total_conversions: int = proto.Field(
        proto.INT64,
        number=292,
    )
    publisher_purchased_clicks: int = proto.Field(
        proto.INT64,
        number=264,
    )
    publisher_organic_clicks: int = proto.Field(
        proto.INT64,
        number=265,
    )
    publisher_unknown_clicks: int = proto.Field(
        proto.INT64,
        number=266,
    )
    all_conversions_from_location_asset_click_to_call: float = proto.Field(
        proto.DOUBLE,
        number=267,
        optional=True,
    )
    all_conversions_from_location_asset_directions: float = proto.Field(
        proto.DOUBLE,
        number=268,
        optional=True,
    )
    all_conversions_from_location_asset_menu: float = proto.Field(
        proto.DOUBLE,
        number=269,
        optional=True,
    )
    all_conversions_from_location_asset_order: float = proto.Field(
        proto.DOUBLE,
        number=270,
        optional=True,
    )
    all_conversions_from_location_asset_other_engagement: float = proto.Field(
        proto.DOUBLE,
        number=271,
        optional=True,
    )
    all_conversions_from_location_asset_store_visits: float = proto.Field(
        proto.DOUBLE,
        number=272,
        optional=True,
    )
    all_conversions_from_location_asset_website: float = proto.Field(
        proto.DOUBLE,
        number=273,
        optional=True,
    )
    eligible_impressions_from_location_asset_store_reach: int = proto.Field(
        proto.INT64,
        number=274,
        optional=True,
    )
    view_through_conversions_from_location_asset_click_to_call: float = (
        proto.Field(
            proto.DOUBLE,
            number=275,
            optional=True,
        )
    )
    view_through_conversions_from_location_asset_directions: float = (
        proto.Field(
            proto.DOUBLE,
            number=276,
            optional=True,
        )
    )
    view_through_conversions_from_location_asset_menu: float = proto.Field(
        proto.DOUBLE,
        number=277,
        optional=True,
    )
    view_through_conversions_from_location_asset_order: float = proto.Field(
        proto.DOUBLE,
        number=278,
        optional=True,
    )
    view_through_conversions_from_location_asset_other_engagement: float = (
        proto.Field(
            proto.DOUBLE,
            number=279,
            optional=True,
        )
    )
    view_through_conversions_from_location_asset_store_visits: float = (
        proto.Field(
            proto.DOUBLE,
            number=280,
            optional=True,
        )
    )
    view_through_conversions_from_location_asset_website: float = proto.Field(
        proto.DOUBLE,
        number=281,
        optional=True,
    )
    orders: float = proto.Field(
        proto.DOUBLE,
        number=296,
        optional=True,
    )
    average_order_value_micros: int = proto.Field(
        proto.INT64,
        number=297,
        optional=True,
    )
    average_cart_size: float = proto.Field(
        proto.DOUBLE,
        number=298,
        optional=True,
    )
    cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=299,
        optional=True,
    )
    gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=300,
        optional=True,
    )
    gross_profit_margin: float = proto.Field(
        proto.DOUBLE,
        number=301,
        optional=True,
    )
    revenue_micros: int = proto.Field(
        proto.INT64,
        number=302,
        optional=True,
    )
    units_sold: float = proto.Field(
        proto.DOUBLE,
        number=303,
        optional=True,
    )
    cross_sell_cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=304,
        optional=True,
    )
    cross_sell_gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=305,
        optional=True,
    )
    cross_sell_revenue_micros: int = proto.Field(
        proto.INT64,
        number=306,
        optional=True,
    )
    cross_sell_units_sold: float = proto.Field(
        proto.DOUBLE,
        number=307,
        optional=True,
    )
    lead_cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=308,
        optional=True,
    )
    lead_gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=309,
        optional=True,
    )
    lead_revenue_micros: int = proto.Field(
        proto.INT64,
        number=310,
        optional=True,
    )
    lead_units_sold: float = proto.Field(
        proto.DOUBLE,
        number=311,
        optional=True,
    )
    unique_users: int = proto.Field(
        proto.INT64,
        number=319,
        optional=True,
    )
    average_impression_frequency_per_user: float = proto.Field(
        proto.DOUBLE,
        number=320,
        optional=True,
    )
    linked_entities_count: int = proto.Field(
        proto.INT64,
        number=341,
        optional=True,
    )
    linked_sample_entities: MutableSequence[str] = proto.RepeatedField(
        proto.STRING,
        number=342,
    )
    asset_pinned_total_count: int = proto.Field(
        proto.INT64,
        number=348,
        optional=True,
    )
    asset_pinned_as_headline_position_one_count: int = proto.Field(
        proto.INT64,
        number=349,
        optional=True,
    )
    asset_pinned_as_headline_position_two_count: int = proto.Field(
        proto.INT64,
        number=350,
        optional=True,
    )
    asset_pinned_as_headline_position_three_count: int = proto.Field(
        proto.INT64,
        number=351,
        optional=True,
    )
    asset_pinned_as_description_position_one_count: int = proto.Field(
        proto.INT64,
        number=352,
        optional=True,
    )
    asset_pinned_as_description_position_two_count: int = proto.Field(
        proto.INT64,
        number=353,
        optional=True,
    )
    store_visits_last_click_model_attributed_conversions: float = proto.Field(
        proto.DOUBLE,
        number=365,
        optional=True,
    )
    results_conversions_purchase: float = proto.Field(
        proto.DOUBLE,
        number=366,
        optional=True,
    )
    video_trueview_view_rate_in_feed: float = proto.Field(
        proto.DOUBLE,
        number=408,
        optional=True,
    )
    video_trueview_view_rate_in_stream: float = proto.Field(
        proto.DOUBLE,
        number=409,
        optional=True,
    )
    video_trueview_view_rate_shorts: float = proto.Field(
        proto.DOUBLE,
        number=410,
        optional=True,
    )
    coviewed_impressions: int = proto.Field(
        proto.INT64,
        number=380,
        optional=True,
    )
    primary_impressions: int = proto.Field(
        proto.INT64,
        number=381,
        optional=True,
    )
    platform_comparable_conversions_from_interactions_rate: float = proto.Field(
        proto.DOUBLE,
        number=382,
        optional=True,
    )
    platform_comparable_conversions: float = proto.Field(
        proto.DOUBLE,
        number=383,
        optional=True,
    )
    platform_comparable_conversions_value: float = proto.Field(
        proto.DOUBLE,
        number=384,
        optional=True,
    )
    platform_comparable_conversions_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=385,
        optional=True,
    )
    platform_comparable_conversions_by_conversion_date: float = proto.Field(
        proto.DOUBLE,
        number=386,
        optional=True,
    )
    platform_comparable_conversions_value_by_conversion_date: float = (
        proto.Field(
            proto.DOUBLE,
            number=387,
            optional=True,
        )
    )
    platform_comparable_conversions_from_interactions_value_per_interaction: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=388,
        optional=True,
    )
    cost_per_platform_comparable_conversion: float = proto.Field(
        proto.DOUBLE,
        number=389,
        optional=True,
    )
    value_per_platform_comparable_conversion: float = proto.Field(
        proto.DOUBLE,
        number=390,
        optional=True,
    )
    value_per_platform_comparable_conversions_by_conversion_date: float = (
        proto.Field(
            proto.DOUBLE,
            number=391,
            optional=True,
        )
    )
    cost_converted_currency_per_platform_comparable_conversion: float = (
        proto.Field(
            proto.DOUBLE,
            number=392,
            optional=True,
        )
    )
    unique_users_two_plus: int = proto.Field(
        proto.INT64,
        number=393,
        optional=True,
    )
    unique_users_three_plus: int = proto.Field(
        proto.INT64,
        number=394,
        optional=True,
    )
    unique_users_four_plus: int = proto.Field(
        proto.INT64,
        number=395,
        optional=True,
    )
    unique_users_five_plus: int = proto.Field(
        proto.INT64,
        number=396,
        optional=True,
    )
    unique_users_six_plus: int = proto.Field(
        proto.INT64,
        number=556,
        optional=True,
    )
    unique_users_seven_plus: int = proto.Field(
        proto.INT64,
        number=557,
        optional=True,
    )
    unique_users_eight_plus: int = proto.Field(
        proto.INT64,
        number=558,
        optional=True,
    )
    unique_users_nine_plus: int = proto.Field(
        proto.INT64,
        number=559,
        optional=True,
    )
    unique_users_ten_plus: int = proto.Field(
        proto.INT64,
        number=397,
        optional=True,
    )
    value_adjustment: float = proto.Field(
        proto.DOUBLE,
        number=398,
        optional=True,
    )
    all_value_adjustment: float = proto.Field(
        proto.DOUBLE,
        number=399,
        optional=True,
    )
    clicks_unique_query_clusters: int = proto.Field(
        proto.INT64,
        number=400,
        optional=True,
    )
    conversions_unique_query_clusters: int = proto.Field(
        proto.INT64,
        number=401,
        optional=True,
    )
    impressions_unique_query_clusters: int = proto.Field(
        proto.INT64,
        number=402,
        optional=True,
    )
    video_watch_time_duration_millis: int = proto.Field(
        proto.INT64,
        number=403,
        optional=True,
    )
    average_video_watch_time_duration_millis: int = proto.Field(
        proto.INT64,
        number=404,
        optional=True,
    )
    svr: int = proto.Field(
        proto.INT64,
        number=411,
        optional=True,
    )
    active_view_audibility_measurable_impressions: int = proto.Field(
        proto.INT64,
        number=412,
        optional=True,
    )
    active_view_audibility_measurable_impressions_rate: float = proto.Field(
        proto.DOUBLE,
        number=413,
        optional=True,
    )
    active_view_audibility_invalid_measurable_impressions_rate: float = (
        proto.Field(
            proto.DOUBLE,
            number=414,
            optional=True,
        )
    )
    active_view_audibility_invalid_givt_measurable_impressions_rate: float = (
        proto.Field(
            proto.DOUBLE,
            number=415,
            optional=True,
        )
    )
    active_view_audible_impressions: int = proto.Field(
        proto.INT64,
        number=416,
        optional=True,
    )
    active_view_audible_impressions_rate: float = proto.Field(
        proto.DOUBLE,
        number=417,
        optional=True,
    )
    active_view_audible_two_seconds_impressions: int = proto.Field(
        proto.INT64,
        number=418,
        optional=True,
    )
    active_view_audible_two_seconds_impressions_rate: float = proto.Field(
        proto.DOUBLE,
        number=419,
        optional=True,
    )
    active_view_audible_thirty_seconds_impressions: int = proto.Field(
        proto.INT64,
        number=420,
        optional=True,
    )
    active_view_audible_thirty_seconds_impressions_rate: float = proto.Field(
        proto.DOUBLE,
        number=421,
        optional=True,
    )
    active_view_audible_quartile_p25_rate: float = proto.Field(
        proto.DOUBLE,
        number=422,
        optional=True,
    )
    active_view_audible_quartile_p50_rate: float = proto.Field(
        proto.DOUBLE,
        number=423,
        optional=True,
    )
    active_view_audible_quartile_p75_rate: float = proto.Field(
        proto.DOUBLE,
        number=424,
        optional=True,
    )
    active_view_audible_quartile_p100_rate: float = proto.Field(
        proto.DOUBLE,
        number=425,
        optional=True,
    )
    biddable_indirect_install_first_in_app_conversion_micros: int = proto.Field(
        proto.INT64,
        number=426,
        optional=True,
    )
    all_average_cart_size: float = proto.Field(
        proto.DOUBLE,
        number=427,
        optional=True,
    )
    all_average_order_value_micros: int = proto.Field(
        proto.INT64,
        number=428,
        optional=True,
    )
    all_cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=429,
        optional=True,
    )
    all_cross_sell_cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=430,
        optional=True,
    )
    all_cross_sell_gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=431,
        optional=True,
    )
    all_cross_sell_revenue_micros: int = proto.Field(
        proto.INT64,
        number=432,
        optional=True,
    )
    all_cross_sell_units_sold: float = proto.Field(
        proto.DOUBLE,
        number=433,
        optional=True,
    )
    all_gross_profit_margin: float = proto.Field(
        proto.DOUBLE,
        number=434,
        optional=True,
    )
    all_gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=435,
        optional=True,
    )
    all_lead_cost_of_goods_sold_micros: int = proto.Field(
        proto.INT64,
        number=436,
        optional=True,
    )
    all_lead_gross_profit_micros: int = proto.Field(
        proto.INT64,
        number=437,
        optional=True,
    )
    all_lead_revenue_micros: int = proto.Field(
        proto.INT64,
        number=438,
        optional=True,
    )
    all_lead_units_sold: float = proto.Field(
        proto.DOUBLE,
        number=439,
        optional=True,
    )
    all_orders: float = proto.Field(
        proto.DOUBLE,
        number=440,
        optional=True,
    )
    all_revenue_micros: int = proto.Field(
        proto.INT64,
        number=441,
        optional=True,
    )
    all_units_sold: float = proto.Field(
        proto.DOUBLE,
        number=442,
        optional=True,
    )
    control_cost_per_conversion: float = proto.Field(
        proto.DOUBLE,
        number=446,
        optional=True,
    )
    cost_per_conversion_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=447,
        optional=True,
    )
    cost_per_conversion_p_value: float = proto.Field(
        proto.DOUBLE,
        number=448,
        optional=True,
    )
    cost_per_conversion_change_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=449,
        optional=True,
    )
    control_conversions: float = proto.Field(
        proto.DOUBLE,
        number=450,
        optional=True,
    )
    conversions_absolute_change_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=451,
        optional=True,
    )
    conversions_absolute_change_p_value: float = proto.Field(
        proto.DOUBLE,
        number=452,
        optional=True,
    )
    conversions_absolute_change_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=453,
        optional=True,
    )
    control_conversion_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=454,
        optional=True,
    )
    conversion_value_per_cost_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=455,
        optional=True,
    )
    conversion_value_per_cost_p_value: float = proto.Field(
        proto.DOUBLE,
        number=456,
        optional=True,
    )
    conversion_value_per_cost_change_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=457,
        optional=True,
    )
    control_cost_micros: int = proto.Field(
        proto.INT64,
        number=458,
        optional=True,
    )
    cost_micros_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=459,
        optional=True,
    )
    cost_micros_p_value: float = proto.Field(
        proto.DOUBLE,
        number=460,
        optional=True,
    )
    cost_micros_change_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=461,
        optional=True,
    )
    control_impressions: int = proto.Field(
        proto.INT64,
        number=462,
        optional=True,
    )
    impressions_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=463,
        optional=True,
    )
    impressions_p_value: float = proto.Field(
        proto.DOUBLE,
        number=464,
        optional=True,
    )
    impressions_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=465,
        optional=True,
    )
    clicks_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=466,
        optional=True,
    )
    clicks_p_value: float = proto.Field(
        proto.DOUBLE,
        number=467,
        optional=True,
    )
    clicks_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=468,
        optional=True,
    )
    control_conversion_value: float = proto.Field(
        proto.DOUBLE,
        number=469,
        optional=True,
    )
    conversion_value_margin_of_error: float = proto.Field(
        proto.DOUBLE,
        number=470,
        optional=True,
    )
    conversion_value_p_value: float = proto.Field(
        proto.DOUBLE,
        number=471,
        optional=True,
    )
    conversion_value_change_point_estimate: float = proto.Field(
        proto.DOUBLE,
        number=472,
        optional=True,
    )
    incremental_conversions: float = proto.Field(
        proto.DOUBLE,
        number=473,
        optional=True,
    )
    incremental_conversions_winner_score: float = proto.Field(
        proto.DOUBLE,
        number=601,
        optional=True,
    )
    incremental_conversion_value: float = proto.Field(
        proto.DOUBLE,
        number=474,
        optional=True,
    )
    incremental_conversion_value_winner_score: float = proto.Field(
        proto.DOUBLE,
        number=602,
        optional=True,
    )
    conversion_lift_baseline_conversions: float = proto.Field(
        proto.DOUBLE,
        number=475,
        optional=True,
    )
    conversion_lift_baseline_conversion_value: float = proto.Field(
        proto.DOUBLE,
        number=476,
        optional=True,
    )
    conversion_lift_exposed_conversions: float = proto.Field(
        proto.DOUBLE,
        number=477,
        optional=True,
    )
    conversion_lift_exposed_conversion_value: float = proto.Field(
        proto.DOUBLE,
        number=478,
        optional=True,
    )
    cost_per_incremental_conversion: float = proto.Field(
        proto.DOUBLE,
        number=479,
        optional=True,
    )
    cost_per_incremental_conversion_winner_score: float = proto.Field(
        proto.DOUBLE,
        number=603,
        optional=True,
    )
    cost_per_incremental_conversion_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=480,
        optional=True,
    )
    cost_per_incremental_conversion_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=481,
        optional=True,
    )
    incremental_conversions_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=482,
        optional=True,
    )
    incremental_conversions_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=483,
        optional=True,
    )
    incremental_conversions_p_value: float = proto.Field(
        proto.DOUBLE,
        number=484,
        optional=True,
    )
    incremental_conversion_value_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=485,
        optional=True,
    )
    incremental_conversion_value_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=486,
        optional=True,
    )
    incremental_conversion_value_p_value: float = proto.Field(
        proto.DOUBLE,
        number=487,
        optional=True,
    )
    incremental_conversion_value_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=488,
        optional=True,
    )
    incremental_conversion_value_per_cost_winner_score: float = proto.Field(
        proto.DOUBLE,
        number=604,
        optional=True,
    )
    incremental_conversion_value_per_cost_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=489,
        optional=True,
    )
    incremental_conversion_value_per_cost_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=490,
        optional=True,
    )
    relative_conversion_lift: float = proto.Field(
        proto.DOUBLE,
        number=491,
        optional=True,
    )
    relative_conversion_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=492,
        optional=True,
    )
    relative_conversion_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=493,
        optional=True,
    )
    relative_conversion_value_lift: float = proto.Field(
        proto.DOUBLE,
        number=494,
        optional=True,
    )
    relative_conversion_value_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=495,
        optional=True,
    )
    relative_conversion_value_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=496,
        optional=True,
    )
    absolute_brand_lift: float = proto.Field(
        proto.DOUBLE,
        number=497,
        optional=True,
    )
    absolute_brand_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=498,
        optional=True,
    )
    absolute_brand_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=499,
        optional=True,
    )
    absolute_brand_lift_p_value: float = proto.Field(
        proto.DOUBLE,
        number=500,
        optional=True,
    )
    brand_lift_baseline_positive_response_rate: float = proto.Field(
        proto.DOUBLE,
        number=501,
        optional=True,
    )
    brand_lift_baseline_positive_response_rate_p90_lower_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=502,
            optional=True,
        )
    )
    brand_lift_baseline_positive_response_rate_p90_upper_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=503,
            optional=True,
        )
    )
    brand_lift_exposed_positive_responder_fractional_cookies: float = (
        proto.Field(
            proto.DOUBLE,
            number=504,
            optional=True,
        )
    )
    brand_lift_exposed_positive_responder_fractional_cookies_p90_lower_bound: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=505,
        optional=True,
    )
    brand_lift_exposed_positive_responder_fractional_cookies_p90_upper_bound: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=506,
        optional=True,
    )
    brand_lift_exposed_positive_response_rate: float = proto.Field(
        proto.DOUBLE,
        number=507,
        optional=True,
    )
    brand_lift_exposed_positive_response_rate_p90_lower_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=508,
            optional=True,
        )
    )
    brand_lift_exposed_positive_response_rate_p90_upper_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=509,
            optional=True,
        )
    )
    brand_lift_responses_exposed: float = proto.Field(
        proto.DOUBLE,
        number=510,
        optional=True,
    )
    brand_lift_responses_suppressed: float = proto.Field(
        proto.DOUBLE,
        number=511,
        optional=True,
    )
    brand_lift_suppressed_positive_responder_fractional_cookies: float = (
        proto.Field(
            proto.DOUBLE,
            number=512,
            optional=True,
        )
    )
    brand_lift_suppressed_positive_responder_fractional_cookies_p90_lower_bound: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=513,
        optional=True,
    )
    brand_lift_suppressed_positive_responder_fractional_cookies_p90_upper_bound: (
        float
    ) = proto.Field(
        proto.DOUBLE,
        number=514,
        optional=True,
    )
    brand_lift_total_responses: float = proto.Field(
        proto.DOUBLE,
        number=515,
        optional=True,
    )
    cost_per_lifted_cookie: float = proto.Field(
        proto.DOUBLE,
        number=516,
        optional=True,
    )
    cost_per_lifted_cookie_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=517,
        optional=True,
    )
    cost_per_lifted_cookie_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=518,
        optional=True,
    )
    fractional_lifted_cookies: float = proto.Field(
        proto.DOUBLE,
        number=519,
        optional=True,
    )
    fractional_lifted_cookies_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=520,
        optional=True,
    )
    fractional_lifted_cookies_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=521,
        optional=True,
    )
    headroom_brand_lift: float = proto.Field(
        proto.DOUBLE,
        number=522,
        optional=True,
    )
    headroom_brand_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=523,
        optional=True,
    )
    headroom_brand_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=524,
        optional=True,
    )
    relative_brand_lift: float = proto.Field(
        proto.DOUBLE,
        number=525,
        optional=True,
    )
    relative_brand_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=526,
        optional=True,
    )
    relative_brand_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=527,
        optional=True,
    )
    youtube_comments: int = proto.Field(
        proto.INT64,
        number=528,
        optional=True,
    )
    youtube_likes: int = proto.Field(
        proto.INT64,
        number=529,
        optional=True,
    )
    youtube_shares: int = proto.Field(
        proto.INT64,
        number=530,
        optional=True,
    )
    original_conversion_value: float = proto.Field(
        proto.DOUBLE,
        number=531,
        optional=True,
    )
    vertical_ads_potential_impressions: int = proto.Field(
        proto.INT64,
        number=532,
        optional=True,
    )
    vertical_ads_average_booking_value_micros: int = proto.Field(
        proto.INT64,
        number=533,
        optional=True,
    )
    vertical_ads_price_difference_percentage: float = proto.Field(
        proto.DOUBLE,
        number=534,
        optional=True,
    )
    relative_search_lift: float = proto.Field(
        proto.DOUBLE,
        number=535,
        optional=True,
    )
    relative_search_lift_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=536,
        optional=True,
    )
    relative_search_lift_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=537,
        optional=True,
    )
    incremental_searches_p_value: float = proto.Field(
        proto.DOUBLE,
        number=538,
        optional=True,
    )
    search_lift_cost_micros: int = proto.Field(
        proto.INT64,
        number=539,
        optional=True,
    )
    search_lift_impressions: int = proto.Field(
        proto.INT64,
        number=540,
        optional=True,
    )
    normalized_incremental_searches: float = proto.Field(
        proto.DOUBLE,
        number=541,
        optional=True,
    )
    normalized_incremental_searches_p90_lower_bound: float = proto.Field(
        proto.DOUBLE,
        number=542,
        optional=True,
    )
    normalized_incremental_searches_p90_upper_bound: float = proto.Field(
        proto.DOUBLE,
        number=543,
        optional=True,
    )
    normalized_incremental_searches_per_cost: float = proto.Field(
        proto.DOUBLE,
        number=544,
        optional=True,
    )
    normalized_incremental_searches_per_cost_p90_lower_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=545,
            optional=True,
        )
    )
    normalized_incremental_searches_per_cost_p90_upper_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=546,
            optional=True,
        )
    )
    normalized_incremental_searches_per_impression: float = proto.Field(
        proto.DOUBLE,
        number=547,
        optional=True,
    )
    normalized_incremental_searches_per_impression_p90_lower_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=548,
            optional=True,
        )
    )
    normalized_incremental_searches_per_impression_p90_upper_bound: float = (
        proto.Field(
            proto.DOUBLE,
            number=549,
            optional=True,
        )
    )
    unique_users_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=550,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_two_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=551,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_three_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=552,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_four_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=553,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_five_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=554,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_six_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=560,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_seven_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=561,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_eight_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=562,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_nine_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=563,
        optional=True,
        message="ReachMetricInfo",
    )
    unique_users_ten_plus_info: "ReachMetricInfo" = proto.Field(
        proto.MESSAGE,
        number=555,
        optional=True,
        message="ReachMetricInfo",
    )
    partner_match_impressions: int = proto.Field(
        proto.INT64,
        number=567,
        optional=True,
    )
    partner_match_cost_micros: int = proto.Field(
        proto.INT64,
        number=568,
        optional=True,
    )
    search_lift_outcome: lift_outcome.LiftOutcomeEnum.LiftOutcome = proto.Field(
        proto.ENUM,
        number=569,
        enum=lift_outcome.LiftOutcomeEnum.LiftOutcome,
    )
    conversion_lift_outcome: lift_outcome.LiftOutcomeEnum.LiftOutcome = (
        proto.Field(
            proto.ENUM,
            number=570,
            enum=lift_outcome.LiftOutcomeEnum.LiftOutcome,
        )
    )
    brand_lift_outcome: lift_outcome.LiftOutcomeEnum.LiftOutcome = proto.Field(
        proto.ENUM,
        number=571,
        enum=lift_outcome.LiftOutcomeEnum.LiftOutcome,
    )


class SearchVolumeRange(proto.Message):
    r"""Search volume range.
    Actual search volume falls within this range.


    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        min_ (int):
            Lower bound of search volume.

            This field is a member of `oneof`_ ``_min``.
        max_ (int):
            Upper bound of search volume.

            This field is a member of `oneof`_ ``_max``.
    """

    min_: int = proto.Field(
        proto.INT64,
        number=1,
        optional=True,
    )
    max_: int = proto.Field(
        proto.INT64,
        number=2,
        optional=True,
    )


class ReachMetricInfo(proto.Message):
    r"""Container for storing the additional information about ad
    reach.

    Attributes:
        reach_metric_states (MutableSequence[google.ads.googleads.v26.enums.types.ReachMetricStateEnum.ReachMetricState]):
            The state of the reach metric, providing
            additional information on reach metrics.
    """

    reach_metric_states: MutableSequence[
        reach_metric_state.ReachMetricStateEnum.ReachMetricState
    ] = proto.RepeatedField(
        proto.ENUM,
        number=1,
        enum=reach_metric_state.ReachMetricStateEnum.ReachMetricState,
    )


__all__ = tuple(sorted(__protobuf__.manifest))
