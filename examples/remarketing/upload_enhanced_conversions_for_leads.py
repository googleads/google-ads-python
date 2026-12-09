#!/usr/bin/env python
# Copyright 2021 Google LLC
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
"""Uploads an enhanced conversion for leads by uploading a ClickConversion.

The click conversion has hashed, first-party user-provided data from your
website lead forms. This includes user identifiers, and optionally, a click ID
and order ID. With this information, Google can tie the conversion to the ad
that drove the lead.
"""

import argparse
import hashlib
import re
import sys
from typing import Dict, Optional, Union

from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException
from google.ads.googleads.v24.common.types.offline_user_data import (
    UserIdentifier,
)
from google.ads.googleads.v24.services.services.conversion_action_service import (
    ConversionActionServiceClient,
)
from google.ads.googleads.v24.services.services.conversion_upload_service import (
    ConversionUploadServiceClient,
)
from google.ads.googleads.v24.services.types.conversion_upload_service import (
    ClickConversion,
    ClickConversionResult,
    SessionAttributeKeyValuePair,
    UploadClickConversionsResponse,
)


def main(
    client: GoogleAdsClient,
    customer_id: str,
    conversion_action_id: str,
    conversion_date_time: str,
    conversion_value: float,
    order_id: Optional[str],
    gclid: Optional[str],
    ad_user_data_consent: Optional[str],
    session_attributes_encoded: Optional[str] = None,
    session_attributes_dict: Optional[Dict[str, str]] = None,
) -> None:
    """The main method that creates all necessary entities for the example.

    Args:
        client: An initialized GoogleAdsClient instance.
        customer_id: The client customer ID string.
        conversion_action_id: The ID of the conversion action to upload to.
        conversion_date_time: The date and time of the conversion.
        conversion_value: The value of the conversion.
        order_id: The unique ID (transaction ID) of the conversion.
        gclid: The Google click ID for the click.
        ad_user_data_consent: The consent status for ad user data for all
            members in the job.
        session_attributes_encoded: a str token of encoded session atttributes.
            Only one of session_attributes_encoded or session_attributes_dict
            should be passed.
        session_attributes_dict: a dict[str, str] of session attribute
            key value pairs. Only one of session_attributes_encoded or
            session_attributes_dict should be passed.
    """
    if session_attributes_encoded and session_attributes_dict:
        raise ValueError(
            "Only one of 'session_attributes_encoded' or "
            "'session_attributes_dict' can be set."
        )

    # [START add_user_identifiers]
    # Extract user email and phone from the raw data, normalize and hash it,
    # then wrap it in UserIdentifier objects. Create a separate UserIdentifier
    # object for each. The data in this example is hardcoded, but in your
    # application you might read the raw data from an input file.

    # IMPORTANT: Since the identifier attribute of UserIdentifier
    # (https://developers.google.com/google-ads/api/reference/rpc/latest/UserIdentifier)
    # is a oneof
    # (https://protobuf.dev/programming-guides/proto3/#oneof-features), you must
    # set only ONE of hashed_email, hashed_phone_number, mobile_id,
    # third_party_user_id, or address_info. Setting more than one of these
    # attributes on the same UserIdentifier will clear all the other members of
    # the oneof. For example, the following code is INCORRECT and will result in
    # a UserIdentifier with ONLY a hashed_phone_number:
    #
    # incorrectly_populated_user_identifier = client.get_type("UserIdentifier")
    # incorrectly_populated_user_identifier.hashed_email = "...""
    # incorrectly_populated_user_identifier.hashed_phone_number = "...""

    raw_record: Dict[str, Union[str, float]] = {
        # Email address that includes a period (.) and plus (+) suffix before
        # the Gmail domain.
        "email": "alex.2+myalias@gmail.com",
        # Phone number to be converted to E.164 format, with a leading '+' as
        # required.
        "phone": "+1 (800) 555-0102",
        # This example lets you input conversion details as arguments,
        # but in reality you might store this data alongside other user data,
        # so we include it in this sample user record.
        "order_id": order_id,
        "gclid": gclid,
        "conversion_action_id": conversion_action_id,
        "conversion_date_time": conversion_date_time,
        "conversion_value": conversion_value,
        "currency_code": "USD",
        "ad_user_data_consent": ad_user_data_consent,
    }

    # Constructs the click conversion.
    click_conversion: ClickConversion = client.get_type("ClickConversion")
    # Creates a user identifier using the hashed email address, using the
    # normalize and hash method specifically for email addresses.
    email_identifier: UserIdentifier = client.get_type("UserIdentifier")
    # Optional: Specifies the user identifier source.
    email_identifier.user_identifier_source = (
        client.enums.UserIdentifierSourceEnum.FIRST_PARTY
    )
    # Uses the normalize and hash method specifically for email addresses.
    email_identifier.hashed_email = normalize_and_hash_email_address(
        raw_record["email"]
    )
    # Adds the user identifier to the conversion.
    click_conversion.user_identifiers.append(email_identifier)

    # Checks if the record has a phone number, and if so, adds a UserIdentifier
    # for it.
    if raw_record.get("phone") is not None:
        phone_identifier: UserIdentifier = client.get_type("UserIdentifier")
        phone_identifier.hashed_phone_number = normalize_and_hash_phone_number(
            raw_record["phone"]
        )
        # Adds the phone identifier to the conversion adjustment.
        click_conversion.user_identifiers.append(phone_identifier)
        # [END add_user_identifiers]

    # [START add_conversion_details]
    # Add details of the conversion.
    # Gets the conversion action resource name.
    conversion_action_service: ConversionActionServiceClient = (
        client.get_service("ConversionActionService")
    )
    click_conversion.conversion_action = (
        conversion_action_service.conversion_action_path(
            customer_id, raw_record["conversion_action_id"]
        )
    )
    click_conversion.conversion_date_time = raw_record["conversion_date_time"]
    click_conversion.conversion_value = raw_record["conversion_value"]
    click_conversion.currency_code = raw_record["currency_code"]

    # Sets the order ID if provided.
    if raw_record.get("order_id"):
        click_conversion.order_id = raw_record["order_id"]

    # Sets the gclid if provided.
    if raw_record.get("gclid"):
        click_conversion.gclid = raw_record["gclid"]

    # Specifies whether user consent was obtained for the data you are
    # uploading. For more details, see:
    # https://www.google.com/about/company/user-consent-policy
    if raw_record["ad_user_data_consent"]:
        click_conversion.consent.ad_user_data = client.enums.ConsentStatusEnum[
            raw_record["ad_user_data_consent"]
        ]

    # [START add_session_attributes]
    # Set one of the session_attributes_encoded or
    # session_attributes_key_value_pairs fields if either are provided.
    # The session attribute fields are only available to allowlisted users.
    # To include these fields in conversion imports, upgrade to the Data Manager API.
    if session_attributes_encoded:
        click_conversion.session_attributes_encoded = session_attributes_encoded
    elif session_attributes_dict:
        for key, value in session_attributes_dict.items():
            pair: SessionAttributeKeyValuePair = client.get_type(
                "SessionAttributeKeyValuePair"
            )
            pair.session_attribute_key = key
            pair.session_attribute_value = value
            click_conversion.session_attributes_key_value_pairs.key_value_pairs.append(
                pair
            )
            # [END add_session_attributes]
            # [END add_conversion_details]

    # [START upload_conversion]
    # Creates the conversion upload service client.
    conversion_upload_service: ConversionUploadServiceClient = (
        client.get_service("ConversionUploadService")
    )
    # Uploads the click conversion. Partial failure should always be set to
    # True.
    # NOTE: This request only uploads a single conversion, but if you have
    # multiple conversions to upload, it's most efficient to upload them in a
    # single request. See the following for per-request limits for reference:
    # https://developers.google.com/google-ads/api/docs/best-practices/quotas#conversion_upload_service
    response: UploadClickConversionsResponse = (
        conversion_upload_service.upload_click_conversions(
            customer_id=customer_id,
            conversions=[click_conversion],
            # Enables partial failure (must be true).
            partial_failure=True,
        )
    )
    # [END upload_conversion]

    # Prints any partial errors returned.
    # To review the overall health of your recent uploads, see:
    # https://developers.google.com/google-ads/api/docs/conversions/upload-summaries
    if response.partial_failure_error:
        print(
            "Partial error encountered: "
            f"{response.partial_failure_error.message}"
        )
    else:
        # Prints the result.
        result: ClickConversionResult = response.results[0]
        print(
            "Uploaded conversion that occurred at "
            f"{result.conversion_date_time} "
            f"to {result.conversion_action}."
        )


# [START normalize_and_hash]
def normalize_and_hash_email_address(email_address: str) -> str:
    """Returns the result of normalizing and hashing an email address.

    For this use case, Google Ads requires removal of any '.' characters or
    trailing '+' and characters that follow it from the username portion of the
    email address if the domain is 'gmail.com' or 'googlemail.com'.

    Args:
        email_address: An email address to normalize.

    Returns:
        A normalized (lowercase, removed whitespace) and SHA-256 hashed string.
    """
    # Removes all whitespace (leading, trailing, and intermediate) from the
    # email address.
    normalized_email: str = re.sub(r"\s+", "", email_address.lower())
    email_parts: list[str] = normalized_email.split("@", 1)
    if len(email_parts) == 2 and email_parts[1] in (
        "gmail.com",
        "googlemail.com",
    ):
        # Removes any '.' characters from the portion of the email address
        # before the domain if the domain is gmail.com or googlemail.com.
        email_parts[0] = email_parts[0].replace(".", "")
        # Removes any '+' and all characters that follow it from the portion of
        # the email address before the domain if the domain is gmail.com or
        # googlemail.com.
        email_parts[0] = re.sub(r"\+.*", "", email_parts[0])
        normalized_email = "@".join(email_parts)

    return normalize_and_hash(normalized_email)


def normalize_and_hash_phone_number(phone_number: str) -> str:
    """Returns the result of normalizing and hashing a phone number.

    For this use case, Google Ads requires phone numbers to be in E.164 format.

    Args:
        phone_number: A phone number to normalize.

    Returns:
        A normalized (E.164 format) and SHA-256 hashed string.

    Raises:
        ValueError: If the phone number is not in E.164 format after
            normalization.
    """
    # Removes non-digit characters and prepends a leading '+' sign.
    digits_only: str = re.sub(r"[^0-9]", "", phone_number)
    formatted_phone: str = f"+{digits_only}"
    if not re.fullmatch(r"^\+[1-9]\d{6,14}$", formatted_phone):
        raise ValueError(
            f"Phone number must be in E.164 format: {phone_number}"
        )

    return normalize_and_hash(formatted_phone)


def normalize_and_hash(s: str) -> str:
    """Normalizes and hashes a string with SHA-256.

    Private customer data must be hashed during upload, as described at:
    https://support.google.com/google-ads/answer/7474263

    Args:
        s: The string to perform this operation on.

    Returns:
        A normalized (lowercase, removed whitespace) and SHA-256 hashed string.
    """
    return hashlib.sha256(s.strip().lower().encode()).hexdigest()
    # [END normalize_and_hash]


if __name__ == "__main__":
    # GoogleAdsClient will read the google-ads.yaml configuration file in the
    # home directory if none is specified.
    googleads_client: GoogleAdsClient = GoogleAdsClient.load_from_storage(
        version="v24"
    )

    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="Imports offline call conversion values for calls related "
        "to your ads."
    )
    # The following argument(s) should be provided to run the example.
    parser.add_argument(
        "-c",
        "--customer_id",
        type=str,
        required=True,
        help="The Google Ads customer ID.",
    )
    parser.add_argument(
        "-a",
        "--conversion_action_id",
        type=str,
        required=True,
        help="The ID of the conversion action to upload to.",
    )
    parser.add_argument(
        "-d",
        "--conversion_date_time",
        type=str,
        required=True,
        help="The date time at which the conversion occurred. Must be after "
        "the click time, and must include the time zone offset.  The format is "
        "'yyyy-mm-dd hh:mm:ss+|-hh:mm', e.g. '2019-01-01 12:32:45-08:00'.",
    )
    parser.add_argument(
        "-v",
        "--conversion_value",
        type=float,
        required=True,
        help="The value of the conversion.",
    )
    parser.add_argument(
        "-o",
        "--order_id",
        type=str,
        help="the unique ID (transaction ID) of the conversion.",
    )
    parser.add_argument(
        "-g",
        "--gclid",
        type=str,
        help="the Google click ID (gclid) for the click.",
    )
    parser.add_argument(
        "-n",
        "--ad_user_data_consent",
        type=str,
        choices=[
            e.name
            for e in googleads_client.enums.ConsentStatusEnum
            if e.name not in ("UNSPECIFIED", "UNKNOWN")
        ],
        help=(
            "The data consent status for ad user data for all members in "
            "the job."
        ),
    )
    # A mutually exclusive group means that session_attributes_encoded and
    # session_attributes_key_value_pairs cannot be passed in at the same time.
    session_attributes = parser.add_mutually_exclusive_group()
    session_attributes.add_argument(
        "-e",
        "--session_attributes_encoded",
        type=str,
        default=None,
        help=("A session attributes token."),
    )
    session_attributes.add_argument(
        "-k",
        "--session_attributes_key_value_pairs",
        nargs="+",
        type=str,
        default=None,
        help=(
            "A space-delimited list of session attribute key value pairs. Each "
            "pair should be separated by an equal sign, for example: "
            "'-k gad_campaignid=12345 gad_source=1'"
        ),
    )
    args: argparse.Namespace = parser.parse_args()

    session_attributes_dict: Optional[Dict[str, str]] = None
    if args.session_attributes_key_value_pairs:
        # Convert the string-based input to a dict
        session_attributes_dict = dict(
            pair.split("=") for pair in args.session_attributes_key_value_pairs
        )

    try:
        main(
            googleads_client,
            args.customer_id,
            args.conversion_action_id,
            args.conversion_date_time,
            args.conversion_value,
            args.order_id,
            args.gclid,
            args.ad_user_data_consent,
            # Only one of 'session_attributes_encoded' or
            # 'session_attributes_dict' can be passed at a time. If both are
            # passed the example will fail with a ValueError.
            session_attributes_encoded=args.session_attributes_encoded,
            session_attributes_dict=session_attributes_dict,
        )
    except GoogleAdsException as ex:
        print(
            f"Request with ID '{ex.request_id}'' failed with status "
            f"'{ex.error.code().name}' and includes the following errors:"
        )
        for error in ex.failure.errors:
            print(f"\tError with message '{error.message}'.")
            if error.location:
                for field_path_element in error.location.field_path_elements:
                    print(f"\t\tOn field: {field_path_element.field_name}")
        sys.exit(1)
