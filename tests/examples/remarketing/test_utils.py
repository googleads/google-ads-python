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
"""Shared test vectors and normalization tests for remarketing examples."""

# Precomputed UTF-8 SHA-256 hex digests for normalized test vectors.
SHA256_MARY_JANE = (
    "e3a62fcabda79e1b70db99ef77d0e0af36d27e3c48bce714fac085d5058d945a"
)
SHA256_DE_LA_CRUZ = (
    "341a715580af4bbc3c3bff363245177e84fbc38c4a77d3047edeb6bee38495aa"
)
SHA256_PHONE_E164 = (
    "c5383c2eeada28210d27f011bc127d4f9562cf38ff0c9bba33dd45ae79b9fe7c"
)
SHA256_ALEX2_GMAIL = (
    "3663dbed96fe29729d2e1ba646b09559bb3dec9c73124bb70a3bea135ee5546b"
)
SHA256_JANEDOE_GOOGLEMAIL = (
    "338abf9ef1c8793cadc7bcf51ed595338eb727ed9e06ce3d91d566d60b975937"
)
SHA256_NON_GMAIL = (
    "f109a2a632fbcea5fc82049f50beed3d8621bf9034399f437fb622222acccdac"
)
SHA256_GMAIL_COM_AU = (
    "c29fe01237251dc9819c62998ab22afa6ddb5561a92cc2f7532689c906857c46"
)
SHA256_SUB_GMAIL = (
    "ac235b1865e9771f525d8cf77753255f5b9b64a5e4d02cb1722534251da9e505"
)
SHA256_MULTI_AT = (
    "6f877fa31df550e08b64aba5566f94167dd7c50df37ed6e33e389b9ee7f62c80"
)
SHA256_NO_AT = (
    "a2598686ba7440dd1a92f18ab059cae1ff50982200a9350636b2bc8927398fbc"
)


class NormalizationHelpersTestMixin:
    """Shared unit tests for enhanced conversion normalization helpers.

    Subclasses must also inherit from ``unittest.TestCase`` and set ``module``
    to the example module under test.
    """

    module = None

    def test_normalize_and_hash_preserves_internal_spaces(self):
        result_first = self.module.normalize_and_hash("  Mary Jane  ")
        result_last = self.module.normalize_and_hash("  De La Cruz\t")

        self.assertEqual(result_first, SHA256_MARY_JANE)
        self.assertEqual(result_last, SHA256_DE_LA_CRUZ)

    def test_normalize_and_hash_phone_number_normalizes_to_e164(self):
        for phone in (
            "+1 (800) 555-0102",
            " +1 800\t5550102\n",
            "1-800-555-0102",
        ):
            with self.subTest(phone=phone):
                self.assertEqual(
                    self.module.normalize_and_hash_phone_number(phone),
                    SHA256_PHONE_E164,
                )

    def test_normalize_and_hash_phone_number_raises_on_invalid_e164(self):
        for phone in (
            "",
            "0123456789",
            "123",
            "+123456",
            "+1234567890123456",
            "abc",
        ):
            with self.subTest(phone=phone), self.assertRaises(ValueError):
                self.module.normalize_and_hash_phone_number(phone)

    def test_normalize_and_hash_email_strips_dots_and_plus_for_gmail_domains(
        self,
    ):
        gmail_hash = self.module.normalize_and_hash_email_address(
            "  Alex.2+MyAlias@Gmail.com "
        )
        googlemail_hash = self.module.normalize_and_hash_email_address(
            "Jane.Doe+Shopping+Extra@GOOGLEMAIL.COM"
        )

        self.assertEqual(gmail_hash, SHA256_ALEX2_GMAIL)
        self.assertEqual(googlemail_hash, SHA256_JANEDOE_GOOGLEMAIL)

    def test_normalize_and_hash_email_strips_spaces_around_at_before_matching(
        self,
    ):
        space_before_at = self.module.normalize_and_hash_email_address(
            "alex.2+tag @gmail.com"
        )
        space_after_at = self.module.normalize_and_hash_email_address(
            "alex.2+tag@ gmail.com"
        )

        self.assertEqual(space_before_at, SHA256_ALEX2_GMAIL)
        self.assertEqual(space_after_at, SHA256_ALEX2_GMAIL)

    def test_normalize_and_hash_email_preserves_dots_and_plus_for_other_domains(
        self,
    ):
        example_hash = self.module.normalize_and_hash_email_address(
            "user.name+NYC@Example.com"
        )
        cc_tld_hash = self.module.normalize_and_hash_email_address(
            "alex.2+tag@gmail.com.au"
        )
        subdomain_hash = self.module.normalize_and_hash_email_address(
            "alex.2+tag@sub.gmail.com"
        )

        self.assertEqual(example_hash, SHA256_NON_GMAIL)
        self.assertEqual(cc_tld_hash, SHA256_GMAIL_COM_AU)
        self.assertEqual(subdomain_hash, SHA256_SUB_GMAIL)

    def test_normalize_and_hash_email_skips_gmail_rules_on_invalid_at_count(
        self,
    ):
        multi_at_hash = self.module.normalize_and_hash_email_address(
            "alex.2+tag@gmail.com@example.com"
        )
        no_at_hash = self.module.normalize_and_hash_email_address("alex.2+tag")

        self.assertEqual(multi_at_hash, SHA256_MULTI_AT)
        self.assertEqual(no_at_hash, SHA256_NO_AT)
