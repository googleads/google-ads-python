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
"""Tests for upload_enhanced_conversions_for_web example."""

import io
import unittest
from unittest import mock

from examples.remarketing import upload_enhanced_conversions_for_web as web
from google.ads.googleads.client import GoogleAdsClient

from .test_utils import (
    NormalizationHelpersTestMixin,
    SHA256_ALEX2_GMAIL,
    SHA256_PHONE_E164,
)

# Precomputed UTF-8 SHA-256 hex digests for normalized test vectors.
SHA256_ALEX = "4135aa9dc1b842a653dea846903ddb95bfb8c5a10c504a7fa16e10bc31d1fdf0"
SHA256_QUINN = (
    "c512ca0c5c1e71be19f3356821e56732b5fb3ac894b0dbc5846d0b6920106fb3"
)


class TestUploadEnhancedConversionsForWeb(
    NormalizationHelpersTestMixin, unittest.TestCase
):
    """Tests for normalization helpers and main flow in web example."""

    module = web

    def _create_client_with_mock_services(
        self, conversion_action_service, adjustment_upload_service
    ):
        client = GoogleAdsClient(
            credentials=mock.MagicMock(),
            use_proto_plus=True,
        )

        def get_service_side_effect(name):
            if name == "ConversionActionService":
                return conversion_action_service
            if name == "ConversionAdjustmentUploadService":
                return adjustment_upload_service
            raise AssertionError(f"Unexpected service requested: {name}")

        client.get_service = mock.MagicMock(side_effect=get_service_side_effect)
        return client

    def test_main_uploads_enhancement_with_expected_identifiers(self):
        mock_conversion_action_service = mock.MagicMock()
        mock_conversion_action_service.conversion_action_path.return_value = (
            "customers/1234567890/conversionActions/456"
        )
        mock_adjustment_service = mock.MagicMock()
        client = self._create_client_with_mock_services(
            mock_conversion_action_service, mock_adjustment_service
        )

        result_entry = client.get_type("ConversionAdjustmentResult")
        result_entry.conversion_action = (
            "customers/1234567890/conversionActions/456"
        )
        result_entry.order_id = "order-789"
        response = client.get_type("UploadConversionAdjustmentsResponse")
        response.results.append(result_entry)
        upload_mock = mock_adjustment_service.upload_conversion_adjustments
        upload_mock.return_value = response

        stdout = io.StringIO()
        with mock.patch("sys.stdout", stdout):
            web.main(
                client=client,
                customer_id="1234567890",
                conversion_action_id="456",
                order_id="order-789",
                conversion_date_time="2026-06-01 12:32:45-08:00",
                user_agent="Mozilla/5.0",
            )

        upload_mock.assert_called_once()
        call_kwargs = upload_mock.call_args.kwargs
        self.assertEqual(call_kwargs["customer_id"], "1234567890")
        self.assertTrue(call_kwargs["partial_failure"])
        self.assertEqual(len(call_kwargs["conversion_adjustments"]), 1)

        adjustment = call_kwargs["conversion_adjustments"][0]
        self.assertEqual(
            adjustment.adjustment_type,
            client.enums.ConversionAdjustmentTypeEnum.ENHANCEMENT,
        )
        self.assertEqual(
            adjustment.conversion_action,
            "customers/1234567890/conversionActions/456",
        )
        self.assertEqual(adjustment.order_id, "order-789")
        self.assertEqual(
            adjustment.gclid_date_time_pair.conversion_date_time,
            "2026-06-01 12:32:45-08:00",
        )
        self.assertEqual(adjustment.user_agent, "Mozilla/5.0")

        self.assertEqual(len(adjustment.user_identifiers), 3)
        email_id, phone_id, address_id = adjustment.user_identifiers
        self.assertEqual(
            email_id.user_identifier_source,
            client.enums.UserIdentifierSourceEnum.FIRST_PARTY,
        )
        self.assertEqual(email_id.hashed_email, SHA256_ALEX2_GMAIL)
        self.assertEqual(phone_id.hashed_phone_number, SHA256_PHONE_E164)
        self.assertEqual(address_id.address_info.hashed_first_name, SHA256_ALEX)
        self.assertEqual(address_id.address_info.hashed_last_name, SHA256_QUINN)
        self.assertEqual(address_id.address_info.country_code, "US")
        self.assertEqual(address_id.address_info.postal_code, "94045")

        self.assertEqual(
            stdout.getvalue().strip(),
            "Uploaded conversion adjustment of "
            "customers/1234567890/conversionActions/456 "
            "for order ID order-789.",
        )

    def test_main_prints_partial_failure_error(self):
        mock_conversion_action_service = mock.MagicMock()
        mock_conversion_action_service.conversion_action_path.return_value = (
            "customers/1234567890/conversionActions/456"
        )
        mock_adjustment_service = mock.MagicMock()
        client = self._create_client_with_mock_services(
            mock_conversion_action_service, mock_adjustment_service
        )

        response = client.get_type("UploadConversionAdjustmentsResponse")
        response.partial_failure_error.code = 3
        response.partial_failure_error.message = "Invalid order ID."
        mock_adjustment_service.upload_conversion_adjustments.return_value = (
            response
        )

        stdout = io.StringIO()
        with mock.patch("sys.stdout", stdout):
            web.main(
                client=client,
                customer_id="1234567890",
                conversion_action_id="456",
                order_id="bad-order",
                conversion_date_time=None,
                user_agent=None,
            )

        self.assertEqual(
            stdout.getvalue().strip(),
            "Partial error encountered: Invalid order ID.",
        )


if __name__ == "__main__":
    unittest.main()
