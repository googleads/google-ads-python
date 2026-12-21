#!/usr/bin/env python
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Configures customer lifecycle goals and campaign lifecycle goal configs.

This example creates and updates account-level customer lifecycle goals
(New Customer Acquisition, Customer Retention, and Loyalty Retention) using
GoalService, and attaches campaign-level configurations using
CampaignGoalConfigService.

Prerequisites:
  - An account can have at most one Goal per lifecycle goal type, and
    GoalService does not support removing goals. Re-running creation on an
    account that already has a goal of that type fails with
    GoalError.*_GOAL_ALREADY_EXISTS; query existing goals with GoogleAdsService
    and update them instead.
  - Pass a Performance Max or Shopping campaign ID when enabling
    --configure_retention_goal or --configure_loyalty_goal. Loyalty member
    benefits in PLAs are not supported on Search campaigns, and Customer
    Retention requires Customer Match user list eligibility.
  - If your account uses cross-account conversion tracking, configure
    account-level Goal resources in the conversion manager account while
    keeping CampaignGoalConfig resources in the client advertising account.
    This example targets a single --customer_id for both services.
"""

import argparse
import sys

from google.api_core import protobuf_helpers

from google.ads.googleads import util
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException
from google.ads.googleads.v26.resources.types.campaign_goal_config import (
    CampaignGoalConfig,
)
from google.ads.googleads.v26.resources.types.goal import Goal
from google.ads.googleads.v26.services.services.campaign_goal_config_service import (
    CampaignGoalConfigServiceClient,
)
from google.ads.googleads.v26.services.services.goal_service import (
    GoalServiceClient,
)
from google.ads.googleads.v26.services.types.campaign_goal_config_service import (
    CampaignGoalConfigOperation,
    MutateCampaignGoalConfigsResponse,
)
from google.ads.googleads.v26.services.types.goal_service import (
    GoalOperation,
    MutateGoalsResponse,
)


def main(
    client: GoogleAdsClient,
    customer_id: str,
    campaign_id: str,
    configure_retention_goal: bool = False,
    configure_loyalty_goal: bool = False,
) -> None:
    """Configures lifecycle goals and attaches campaign-level goal configs.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID (without hyphens).
        campaign_id: A campaign ID to attach the lifecycle goal config to.
        configure_retention_goal: Whether to also configure a Customer Retention
            goal and campaign config.
        configure_loyalty_goal: Whether to also configure a Loyalty Retention
            goal and campaign config.
    """
    campaign_resource_name: str = CampaignGoalConfigServiceClient.campaign_path(
        customer_id, campaign_id
    )

    # Note: Each helper below fetches its service client and sends a single
    # operation so the [START]/[END] snippets remain self-contained. In
    # production code, reuse GoalServiceClient and
    # CampaignGoalConfigServiceClient instances across calls and batch
    # independent GoalOperation or CampaignGoalConfigOperation items into a
    # single mutate request.
    nca_goal_resource_name: str = create_nca_goal(client, customer_id)
    update_nca_goal(client, customer_id, nca_goal_resource_name)
    create_campaign_nca_config(
        client, customer_id, nca_goal_resource_name, campaign_resource_name
    )

    if configure_retention_goal:
        retention_goal_resource_name: str = create_retention_goal(
            client, customer_id
        )
        create_campaign_retention_config(
            client,
            customer_id,
            retention_goal_resource_name,
            campaign_resource_name,
        )

    if configure_loyalty_goal:
        loyalty_goal_resource_name: str = create_loyalty_retention_goal(
            client, customer_id
        )
        create_campaign_loyalty_retention_config(
            client,
            customer_id,
            loyalty_goal_resource_name,
            campaign_resource_name,
        )


# [START create_nca_goal]
def create_nca_goal(client: GoogleAdsClient, customer_id: str) -> str:
    """Creates an account-level New Customer Acquisition (NCA) goal.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.

    Returns:
        The resource name of the created Goal.
    """
    goal_operation: GoalOperation = client.get_type("GoalOperation")
    goal: Goal = goal_operation.create

    # Do not set goal.goal_type; it is output-only and inferred from the
    # goal_settings field that you populate.
    value_settings = goal.new_customer_acquisition_goal_settings.value_settings
    value_settings.additional_value = 50.0
    # High lifetime value must be greater than additional_value.
    value_settings.additional_high_lifetime_value = 100.0

    goal_service: GoalServiceClient = client.get_service("GoalService")
    response: MutateGoalsResponse = goal_service.mutate_goals(
        customer_id=customer_id, operations=[goal_operation]
    )
    resource_name: str = response.results[0].resource_name
    print(f"Created New Customer Acquisition goal: '{resource_name}'.")
    return resource_name
    # [END create_nca_goal]


# [START update_nca_goal]
def update_nca_goal(
    client: GoogleAdsClient, customer_id: str, goal_resource_name: str
) -> None:
    """Updates value settings on an existing New Customer Acquisition goal.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.
        goal_resource_name: The resource name of the existing NCA Goal.
    """
    goal_operation: GoalOperation = client.get_type("GoalOperation")
    goal: Goal = goal_operation.update
    goal.resource_name = goal_resource_name

    value_settings = goal.new_customer_acquisition_goal_settings.value_settings
    value_settings.additional_value = 55.0
    value_settings.additional_high_lifetime_value = 110.0

    client.copy_from(
        goal_operation.update_mask,
        protobuf_helpers.field_mask(
            None, util.convert_proto_plus_to_protobuf(goal)
        ),
    )

    goal_service: GoalServiceClient = client.get_service("GoalService")
    response: MutateGoalsResponse = goal_service.mutate_goals(
        customer_id=customer_id, operations=[goal_operation]
    )
    print(
        "Updated New Customer Acquisition goal: "
        f"'{response.results[0].resource_name}'."
    )
    # [END update_nca_goal]


# [START create_retention_goal]
def create_retention_goal(client: GoogleAdsClient, customer_id: str) -> str:
    """Creates an account-level Customer Retention goal.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.

    Returns:
        The resource name of the created Goal.
    """
    goal_operation: GoalOperation = client.get_type("GoalOperation")
    goal: Goal = goal_operation.create

    # Do not set goal.goal_type; it is output-only and inferred from
    # retention_goal_settings.
    value_settings = goal.retention_goal_settings.value_settings
    value_settings.additional_value = 50.0
    # High lifetime value must be greater than additional_value.
    value_settings.additional_high_lifetime_value = 100.0

    goal_service: GoalServiceClient = client.get_service("GoalService")
    response: MutateGoalsResponse = goal_service.mutate_goals(
        customer_id=customer_id, operations=[goal_operation]
    )
    resource_name: str = response.results[0].resource_name
    print(f"Created Customer Retention goal: '{resource_name}'.")
    return resource_name
    # [END create_retention_goal]


# [START create_loyalty_retention_goal]
def create_loyalty_retention_goal(
    client: GoogleAdsClient, customer_id: str
) -> str:
    """Creates an account-level Loyalty Retention goal.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.

    Returns:
        The resource name of the created Goal.
    """
    goal_operation: GoalOperation = client.get_type("GoalOperation")
    goal: Goal = goal_operation.create

    # Do not set goal.goal_type; it is output-only and inferred from
    # loyalty_retention_goal_settings.
    goal.loyalty_retention_goal_settings.value_settings.value_multiplier = 1.5

    goal_service: GoalServiceClient = client.get_service("GoalService")
    response: MutateGoalsResponse = goal_service.mutate_goals(
        customer_id=customer_id, operations=[goal_operation]
    )
    resource_name: str = response.results[0].resource_name
    print(f"Created Loyalty Retention goal: '{resource_name}'.")
    return resource_name
    # [END create_loyalty_retention_goal]


# [START create_campaign_nca_config]
def create_campaign_nca_config(
    client: GoogleAdsClient,
    customer_id: str,
    goal_resource_name: str,
    campaign_resource_name: str,
) -> None:
    """Creates a CampaignGoalConfig for New Customer Acquisition (NCA).

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.
        goal_resource_name: The resource name of an existing NCA Goal.
        campaign_resource_name: The resource name of an existing Campaign.
    """
    operation: CampaignGoalConfigOperation = client.get_type(
        "CampaignGoalConfigOperation"
    )
    goal_config: CampaignGoalConfig = operation.create
    goal_config.campaign = campaign_resource_name
    goal_config.goal = goal_resource_name

    # Set the target option to target both new and existing customers.
    nca_settings = goal_config.campaign_new_customer_acquisition_settings
    nca_settings.target_option = (
        client.enums.CustomerLifecycleOptimizationModeEnum.TARGET_ALL
    )
    # Optionally override value settings. Set only additional_value so this
    # configuration works across all eligible campaign types.
    nca_settings.value_settings_override.additional_value = 60.0

    campaign_goal_config_service: CampaignGoalConfigServiceClient = (
        client.get_service("CampaignGoalConfigService")
    )
    response: MutateCampaignGoalConfigsResponse = (
        campaign_goal_config_service.mutate_campaign_goal_configs(
            customer_id=customer_id, operations=[operation]
        )
    )
    print(
        "Created campaign NCA goal config: "
        f"'{response.results[0].resource_name}'."
    )
    # [END create_campaign_nca_config]


# [START create_campaign_retention_config]
def create_campaign_retention_config(
    client: GoogleAdsClient,
    customer_id: str,
    goal_resource_name: str,
    campaign_resource_name: str,
) -> None:
    """Creates a CampaignGoalConfig for Customer Retention.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.
        goal_resource_name: The resource name of an existing Retention Goal.
        campaign_resource_name: The resource name of an existing Campaign.
    """
    operation: CampaignGoalConfigOperation = client.get_type(
        "CampaignGoalConfigOperation"
    )
    goal_config: CampaignGoalConfig = operation.create
    goal_config.campaign = campaign_resource_name
    goal_config.goal = goal_resource_name

    goal_config.campaign_retention_settings.target_option = (
        client.enums.CustomerLifecycleOptimizationModeEnum.TARGET_ALL
    )
    # To bid only for existing or lapsed customers (requires allowlist access,
    # disallows value overrides, and cannot be combined with NCA or Loyalty
    # Retention value configs on the same campaign), set TARGET_SPECIFIC:
    # goal_config.campaign_retention_settings.target_option = (
    #     client.enums.CustomerLifecycleOptimizationModeEnum.TARGET_SPECIFIC
    # )

    campaign_goal_config_service: CampaignGoalConfigServiceClient = (
        client.get_service("CampaignGoalConfigService")
    )
    response: MutateCampaignGoalConfigsResponse = (
        campaign_goal_config_service.mutate_campaign_goal_configs(
            customer_id=customer_id, operations=[operation]
        )
    )
    print(
        "Created campaign retention goal config: "
        f"'{response.results[0].resource_name}'."
    )
    # [END create_campaign_retention_config]


# [START create_campaign_loyalty_retention_config]
def create_campaign_loyalty_retention_config(
    client: GoogleAdsClient,
    customer_id: str,
    goal_resource_name: str,
    campaign_resource_name: str,
) -> None:
    """Creates a CampaignGoalConfig for Loyalty Retention.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: A client customer ID.
        goal_resource_name: The resource name of an existing Loyalty Goal.
        campaign_resource_name: The resource name of an existing Campaign.
    """
    operation: CampaignGoalConfigOperation = client.get_type(
        "CampaignGoalConfigOperation"
    )
    goal_config: CampaignGoalConfig = operation.create
    goal_config.campaign = campaign_resource_name
    goal_config.goal = goal_resource_name

    # Enable bid adjustments and targeted loyalty benefits in PLAs.
    # Note: show_targeted_loyalty_member_benefits_in_pla is supported for
    # Performance Max and Shopping campaigns, not Search campaigns.
    loyalty_settings = goal_config.campaign_loyalty_retention_settings
    loyalty_settings.enable_bid_adjustments_for_loyalty_members = True
    loyalty_settings.show_targeted_loyalty_member_benefits_in_pla = True

    campaign_goal_config_service: CampaignGoalConfigServiceClient = (
        client.get_service("CampaignGoalConfigService")
    )
    response: MutateCampaignGoalConfigsResponse = (
        campaign_goal_config_service.mutate_campaign_goal_configs(
            customer_id=customer_id, operations=[operation]
        )
    )
    print(
        "Created campaign loyalty retention goal config: "
        f"'{response.results[0].resource_name}'."
    )
    # [END create_campaign_loyalty_retention_config]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=(
            "Configures customer lifecycle goals and attaches campaign-level "
            "lifecycle goal configurations."
        )
    )
    # The following argument(s) should be provided to run the example.
    parser.add_argument(
        "-c",
        "--customer_id",
        type=str,
        required=True,
        help="The Google Ads customer ID (without hyphens).",
    )
    parser.add_argument(
        "-i",
        "--campaign_id",
        type=str,
        required=True,
        help=(
            "The ID of a supported campaign (for example, Performance Max or "
            "Shopping) to attach the lifecycle goal configuration to."
        ),
    )
    parser.add_argument(
        "-r",
        "--configure_retention_goal",
        action="store_true",
        help="Also configure a Customer Retention goal and campaign config.",
    )
    parser.add_argument(
        "-l",
        "--configure_loyalty_goal",
        action="store_true",
        help=(
            "Also configure a Loyalty Retention goal and campaign config "
            "(requires a Performance Max or Shopping campaign for PLA "
            "benefits)."
        ),
    )
    args = parser.parse_args()

    # GoogleAdsClient will read the google-ads.yaml configuration file in the
    # home directory if none is specified.
    googleads_client = GoogleAdsClient.load_from_storage(version="v26")

    try:
        main(
            googleads_client,
            args.customer_id,
            args.campaign_id,
            args.configure_retention_goal,
            args.configure_loyalty_goal,
        )
    except GoogleAdsException as ex:
        print(
            f'Request with ID "{ex.request_id}" failed with status '
            f'"{ex.error.code().name}" and includes the following errors:'
        )
        for error in ex.failure.errors:
            print(f'\tError with message "{error.message}".')
            if error.location:
                for field_path_element in error.location.field_path_elements:
                    print(f"\t\tOn field: {field_path_element.field_name}")
        sys.exit(1)
