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
"""Tests for upload_enhanced_conversions_for_leads example."""

import io
import unittest
from unittest import mock

from examples.remarketing import upload_enhanced_conversions_for_leads as leads
from google.ads.googleads.client import GoogleAdsClient

from .test_utils import (
    NormalizationHelpersTestMixin,
    SHA256_ALEX2_GMAIL,
    SHA256_PHONE_E164,
)


class TestUploadEnhancedConversionsForLeads(
    NormalizationHelpersTestMixin, unittest.TestCase
):
    """Tests for normalization helpers and main flow in leads example."""

    module = leads

    def _create_client_with_mock_services(
        self, conversion_action_service, conversion_upload_service
    ):
        client = GoogleAdsClient(
            credentials=mock.MagicMock(),
            use_proto_plus=True,
        )

        def get_service_side_effect(name):
            if name == "ConversionActionService":
                return conversion_action_service
            if name == "ConversionUploadService":
                return conversion_upload_service
            raise AssertionError(f"Unexpected service requested: {name}")

        client.get_service = mock.MagicMock(side_effect=get_service_side_effect)
        return client

    def test_main_uploads_click_conversion_with_expected_identifiers(self):
        mock_conversion_action_service = mock.MagicMock()
        mock_conversion_action_service.conversion_action_path.return_value = (
            "customers/1234567890/conversionActions/456"
        )
        mock_upload_service = mock.MagicMock()
        client = self._create_client_with_mock_services(
            mock_conversion_action_service, mock_upload_service
        )

        result_entry = client.get_type("ClickConversionResult")
        result_entry.conversion_action = (
            "customers/1234567890/conversionActions/456"
        )
        result_entry.conversion_date_time = "2026-06-01 12:32:45-08:00"
        response = client.get_type("UploadClickConversionsResponse")
        response.results.append(result_entry)
        mock_upload_service.upload_click_conversions.return_value = response

        stdout = io.StringIO()
        with mock.patch("sys.stdout", stdout):
            leads.main(
                client=client,
                customer_id="1234567890",
                conversion_action_id="456",
                conversion_date_time="2026-06-01 12:32:45-08:00",
                conversion_value=42.5,
                order_id="lead-order-1",
                gclid="test-gclid",
                ad_user_data_consent="GRANTED",
                session_attributes_dict={"gad_source": "1"},
            )

        mock_upload_service.upload_click_conversions.assert_called_once()
        call_kwargs = (
            mock_upload_service.upload_click_conversions.call_args.kwargs
        )
        self.assertEqual(call_kwargs["customer_id"], "1234567890")
        self.assertTrue(call_kwargs["partial_failure"])
        self.assertEqual(len(call_kwargs["conversions"]), 1)

        conversion = call_kwargs["conversions"][0]
        self.assertEqual(
            conversion.conversion_action,
            "customers/1234567890/conversionActions/456",
        )
        self.assertEqual(
            conversion.conversion_date_time, "2026-06-01 12:32:45-08:00"
        )
        self.assertEqual(conversion.conversion_value, 42.5)
        self.assertEqual(conversion.currency_code, "USD")
        self.assertEqual(conversion.order_id, "lead-order-1")
        self.assertEqual(conversion.gclid, "test-gclid")
        self.assertEqual(
            conversion.consent.ad_user_data,
            client.enums.ConsentStatusEnum.GRANTED,
        )
        self.assertEqual(
            len(conversion.session_attributes_key_value_pairs.key_value_pairs),
            1,
        )
        pair = conversion.session_attributes_key_value_pairs.key_value_pairs[0]
        self.assertEqual(pair.session_attribute_key, "gad_source")
        self.assertEqual(pair.session_attribute_value, "1")

        self.assertEqual(len(conversion.user_identifiers), 2)
        email_id, phone_id = conversion.user_identifiers
        self.assertEqual(
            email_id.user_identifier_source,
            client.enums.UserIdentifierSourceEnum.FIRST_PARTY,
        )
        self.assertEqual(email_id.hashed_email, SHA256_ALEX2_GMAIL)
        self.assertEqual(phone_id.hashed_phone_number, SHA256_PHONE_E164)

        self.assertEqual(
            stdout.getvalue().strip(),
            "Uploaded conversion that occurred at 2026-06-01 12:32:45-08:00 "
            "to customers/1234567890/conversionActions/456.",
        )

    def test_main_prints_partial_failure_error(self):
        mock_conversion_action_service = mock.MagicMock()
        mock_conversion_action_service.conversion_action_path.return_value = (
            "customers/1234567890/conversionActions/456"
        )
        mock_upload_service = mock.MagicMock()
        client = self._create_client_with_mock_services(
            mock_conversion_action_service, mock_upload_service
        )

        response = client.get_type("UploadClickConversionsResponse")
        response.partial_failure_error.code = 3
        response.partial_failure_error.message = "Invalid click conversion."
        mock_upload_service.upload_click_conversions.return_value = response

        stdout = io.StringIO()
        with mock.patch("sys.stdout", stdout):
            leads.main(
                client=client,
                customer_id="1234567890",
                conversion_action_id="456",
                conversion_date_time="2026-06-01 12:32:45-08:00",
                conversion_value=42.5,
                order_id=None,
                gclid=None,
                ad_user_data_consent=None,
            )

        self.assertEqual(
            stdout.getvalue().strip(),
            "Partial error encountered: Invalid click conversion.",
        )

    def test_main_raises_value_error_when_both_session_attribute_inputs_set(
        self,
    ):
        client = mock.MagicMock()

        with self.assertRaises(ValueError):
            leads.main(
                client=client,
                customer_id="1234567890",
                conversion_action_id="456",
                conversion_date_time="2026-06-01 12:32:45-08:00",
                conversion_value=10.0,
                order_id=None,
                gclid=None,
                ad_user_data_consent=None,
                session_attributes_encoded="encoded-token",
                session_attributes_dict={"gad_source": "1"},
            )


if __name__ == "__main__":
    unittest.main()
