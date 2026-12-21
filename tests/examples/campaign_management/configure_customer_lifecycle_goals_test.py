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
import unittest
from unittest.mock import MagicMock, patch

import examples.campaign_management.configure_customer_lifecycle_goals as clg


class TestConfigureCustomerLifecycleGoals(unittest.TestCase):
    def setUp(self):
        self.customer_id = "1234567890"
        self.campaign_id = "987654321"
        self.campaign_rn = (
            f"customers/{self.customer_id}/campaigns/{self.campaign_id}"
        )
        self.goal_rn = f"customers/{self.customer_id}/goals/111"

    def test_create_nca_goal(self):
        mock_client = MagicMock()
        mock_goal_service = MagicMock()
        mock_goal_service.mutate_goals.return_value.results = [
            MagicMock(resource_name=self.goal_rn)
        ]
        mock_client.get_service.return_value = mock_goal_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op

        result = clg.create_nca_goal(mock_client, self.customer_id)

        self.assertEqual(result, self.goal_rn)
        mock_client.get_type.assert_called_once_with("GoalOperation")
        mock_client.get_service.assert_called_once_with("GoalService")
        vs = (
            mock_op.create.new_customer_acquisition_goal_settings.value_settings
        )
        self.assertEqual(vs.additional_value, 50.0)
        self.assertEqual(vs.additional_high_lifetime_value, 100.0)
        mock_goal_service.mutate_goals.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    @patch(
        "examples.campaign_management.configure_customer_lifecycle_goals"
        ".protobuf_helpers.field_mask"
    )
    @patch(
        "examples.campaign_management.configure_customer_lifecycle_goals"
        ".util.convert_proto_plus_to_protobuf"
    )
    def test_update_nca_goal(self, mock_convert_pb, mock_field_mask):
        mock_client = MagicMock()
        mock_goal_service = MagicMock()
        mock_goal_service.mutate_goals.return_value.results = [
            MagicMock(resource_name=self.goal_rn)
        ]
        mock_client.get_service.return_value = mock_goal_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op
        mock_raw_pb = MagicMock()
        mock_convert_pb.return_value = mock_raw_pb
        mock_mask = MagicMock()
        mock_field_mask.return_value = mock_mask

        clg.update_nca_goal(mock_client, self.customer_id, self.goal_rn)

        self.assertEqual(mock_op.update.resource_name, self.goal_rn)
        vs = (
            mock_op.update.new_customer_acquisition_goal_settings.value_settings
        )
        self.assertEqual(vs.additional_value, 55.0)
        self.assertEqual(vs.additional_high_lifetime_value, 110.0)
        mock_convert_pb.assert_called_once_with(mock_op.update)
        mock_field_mask.assert_called_once_with(None, mock_raw_pb)
        mock_client.copy_from.assert_called_once_with(
            mock_op.update_mask, mock_mask
        )
        mock_goal_service.mutate_goals.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    def test_create_retention_goal(self):
        mock_client = MagicMock()
        mock_goal_service = MagicMock()
        mock_goal_service.mutate_goals.return_value.results = [
            MagicMock(resource_name=self.goal_rn)
        ]
        mock_client.get_service.return_value = mock_goal_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op

        result = clg.create_retention_goal(mock_client, self.customer_id)

        self.assertEqual(result, self.goal_rn)
        vs = mock_op.create.retention_goal_settings.value_settings
        self.assertEqual(vs.additional_value, 50.0)
        self.assertEqual(vs.additional_high_lifetime_value, 100.0)
        mock_goal_service.mutate_goals.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    def test_create_loyalty_retention_goal(self):
        mock_client = MagicMock()
        mock_goal_service = MagicMock()
        mock_goal_service.mutate_goals.return_value.results = [
            MagicMock(resource_name=self.goal_rn)
        ]
        mock_client.get_service.return_value = mock_goal_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op

        result = clg.create_loyalty_retention_goal(
            mock_client, self.customer_id
        )

        self.assertEqual(result, self.goal_rn)
        vs = mock_op.create.loyalty_retention_goal_settings.value_settings
        self.assertEqual(vs.value_multiplier, 1.5)
        mock_goal_service.mutate_goals.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    def test_create_campaign_nca_config(self):
        mock_client = MagicMock()
        mock_cgc_service = MagicMock()
        mock_cgc_service.mutate_campaign_goal_configs.return_value.results = [
            MagicMock(
                resource_name="customers/1234567890/campaignGoalConfigs/1"
            )
        ]
        mock_client.get_service.return_value = mock_cgc_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op
        mock_client.enums.CustomerLifecycleOptimizationModeEnum.TARGET_ALL = (
            "TARGET_ALL"
        )

        clg.create_campaign_nca_config(
            mock_client, self.customer_id, self.goal_rn, self.campaign_rn
        )

        self.assertEqual(mock_op.create.campaign, self.campaign_rn)
        self.assertEqual(mock_op.create.goal, self.goal_rn)
        settings = mock_op.create.campaign_new_customer_acquisition_settings
        self.assertEqual(settings.target_option, "TARGET_ALL")
        self.assertEqual(
            settings.value_settings_override.additional_value, 60.0
        )
        mock_cgc_service.mutate_campaign_goal_configs.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    def test_create_campaign_retention_config(self):
        mock_client = MagicMock()
        mock_cgc_service = MagicMock()
        mock_cgc_service.mutate_campaign_goal_configs.return_value.results = [
            MagicMock(
                resource_name="customers/1234567890/campaignGoalConfigs/2"
            )
        ]
        mock_client.get_service.return_value = mock_cgc_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op
        mock_client.enums.CustomerLifecycleOptimizationModeEnum.TARGET_ALL = (
            "TARGET_ALL"
        )

        clg.create_campaign_retention_config(
            mock_client, self.customer_id, self.goal_rn, self.campaign_rn
        )

        self.assertEqual(mock_op.create.campaign, self.campaign_rn)
        self.assertEqual(mock_op.create.goal, self.goal_rn)
        self.assertEqual(
            mock_op.create.campaign_retention_settings.target_option,
            "TARGET_ALL",
        )
        mock_cgc_service.mutate_campaign_goal_configs.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    def test_create_campaign_loyalty_retention_config(self):
        mock_client = MagicMock()
        mock_cgc_service = MagicMock()
        mock_cgc_service.mutate_campaign_goal_configs.return_value.results = [
            MagicMock(
                resource_name="customers/1234567890/campaignGoalConfigs/3"
            )
        ]
        mock_client.get_service.return_value = mock_cgc_service
        mock_op = MagicMock()
        mock_client.get_type.return_value = mock_op

        clg.create_campaign_loyalty_retention_config(
            mock_client, self.customer_id, self.goal_rn, self.campaign_rn
        )

        self.assertEqual(mock_op.create.campaign, self.campaign_rn)
        self.assertEqual(mock_op.create.goal, self.goal_rn)
        settings = mock_op.create.campaign_loyalty_retention_settings
        self.assertTrue(settings.enable_bid_adjustments_for_loyalty_members)
        self.assertTrue(settings.show_targeted_loyalty_member_benefits_in_pla)
        mock_cgc_service.mutate_campaign_goal_configs.assert_called_once_with(
            customer_id=self.customer_id, operations=[mock_op]
        )

    @patch.object(clg, "create_campaign_loyalty_retention_config")
    @patch.object(clg, "create_loyalty_retention_goal")
    @patch.object(clg, "create_campaign_retention_config")
    @patch.object(clg, "create_retention_goal")
    @patch.object(clg, "create_campaign_nca_config")
    @patch.object(clg, "update_nca_goal")
    @patch.object(clg, "create_nca_goal")
    def test_main_default_flags(
        self,
        mock_create_nca,
        mock_update_nca,
        mock_create_camp_nca,
        mock_create_ret,
        mock_create_camp_ret,
        mock_create_loy,
        mock_create_camp_loy,
    ):
        mock_client = MagicMock()
        mock_create_nca.return_value = self.goal_rn

        clg.main(mock_client, self.customer_id, self.campaign_id)

        mock_client.get_service.assert_not_called()
        mock_create_nca.assert_called_once_with(mock_client, self.customer_id)
        mock_update_nca.assert_called_once_with(
            mock_client, self.customer_id, self.goal_rn
        )
        mock_create_camp_nca.assert_called_once_with(
            mock_client, self.customer_id, self.goal_rn, self.campaign_rn
        )
        mock_create_ret.assert_not_called()
        mock_create_camp_ret.assert_not_called()
        mock_create_loy.assert_not_called()
        mock_create_camp_loy.assert_not_called()

    @patch.object(clg, "create_campaign_loyalty_retention_config")
    @patch.object(clg, "create_loyalty_retention_goal")
    @patch.object(clg, "create_campaign_retention_config")
    @patch.object(clg, "create_retention_goal")
    @patch.object(clg, "create_campaign_nca_config")
    @patch.object(clg, "update_nca_goal")
    @patch.object(clg, "create_nca_goal")
    def test_main_with_retention_and_loyalty_flags(
        self,
        mock_create_nca,
        mock_update_nca,
        mock_create_camp_nca,
        mock_create_ret,
        mock_create_camp_ret,
        mock_create_loy,
        mock_create_camp_loy,
    ):
        mock_client = MagicMock()
        mock_create_nca.return_value = f"customers/{self.customer_id}/goals/1"
        mock_create_ret.return_value = f"customers/{self.customer_id}/goals/2"
        mock_create_loy.return_value = f"customers/{self.customer_id}/goals/3"

        clg.main(
            mock_client,
            self.customer_id,
            self.campaign_id,
            configure_retention_goal=True,
            configure_loyalty_goal=True,
        )

        mock_create_ret.assert_called_once_with(mock_client, self.customer_id)
        mock_create_camp_ret.assert_called_once_with(
            mock_client,
            self.customer_id,
            f"customers/{self.customer_id}/goals/2",
            self.campaign_rn,
        )
        mock_create_loy.assert_called_once_with(mock_client, self.customer_id)
        mock_create_camp_loy.assert_called_once_with(
            mock_client,
            self.customer_id,
            f"customers/{self.customer_id}/goals/3",
            self.campaign_rn,
        )
