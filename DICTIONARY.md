# CMS DMEPOS Market Saturation and Utilization

Complete exact Durable Medical Equipment category from the current official State/County and CBSA distributions, released 2025-12-01 and revised 2026-06. 58,202 DME records in two tables. CBSA has annual periods 2015–2025; State/County has source-specific annual and overlapping rolling periods 2020–2025.

All source fields are VARCHAR. Exact source spelling, identifiers, blanks, suppression descriptors and precision are preserved. See source metadata and official dictionaries; no undocumented numeric coercion.

## market_cbsa

| Source field | Storage |
|---|---|
| `reference_period` | VARCHAR, exact original text |
| `type_of_service` | VARCHAR, exact original text |
| `aggregation_level` | VARCHAR, exact original text |
| `cbsa` | VARCHAR, exact original text |
| `cbsatitle` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries` | VARCHAR, exact original text |
| `number_of_providers` | VARCHAR, exact original text |
| `average_number_of_users_per_provider` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries` | VARCHAR, exact original text |
| `number_of_users` | VARCHAR, exact original text |
| `average_number_of_providers_per_cbsa` | VARCHAR, exact original text |
| `number_of_dual_eligible_users` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries` | VARCHAR, exact original text |
| `total_payment` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_dual_color` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_description` | VARCHAR, exact original text |
| `number_of_providers_dual_color` | VARCHAR, exact original text |
| `number_of_providers_description` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_dual_color` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_description` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_dual_color` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_description` | VARCHAR, exact original text |
| `number_of_users_dual_color` | VARCHAR, exact original text |
| `number_of_users_description` | VARCHAR, exact original text |
| `average_number_of_providers_per_cbsa_dual_color` | VARCHAR, exact original text |
| `average_number_of_providers_per_cbsa_description` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_dual_color` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_description` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_dual_color` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_description` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_dual_color` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_dual_color_description` | VARCHAR, exact original text |
| `total_payment_dual_color` | VARCHAR, exact original text |
| `total_payment_description` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_change` | VARCHAR, exact original text |
| `number_of_providers_change` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_change` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_change` | VARCHAR, exact original text |
| `number_of_users_change` | VARCHAR, exact original text |
| `average_number_of_providers_per_cbsa_change` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_change` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_change` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_change` | VARCHAR, exact original text |
| `total_payment_change` | VARCHAR, exact original text |

## market_state_county

| Source field | Storage |
|---|---|
| `reference_period` | VARCHAR, exact original text |
| `type_of_service` | VARCHAR, exact original text |
| `aggregation_level` | VARCHAR, exact original text |
| `state` | VARCHAR, exact original text |
| `county` | VARCHAR, exact original text |
| `state_fips` | VARCHAR, exact original text |
| `county_fips` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries` | VARCHAR, exact original text |
| `number_of_providers` | VARCHAR, exact original text |
| `average_number_of_users_per_provider` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries` | VARCHAR, exact original text |
| `number_of_users` | VARCHAR, exact original text |
| `average_number_of_providers_per_county` | VARCHAR, exact original text |
| `number_of_dual_eligible_users` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries` | VARCHAR, exact original text |
| `total_payment` | VARCHAR, exact original text |
| `moratorium` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_dual_color` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_description` | VARCHAR, exact original text |
| `number_of_providers_dual_color` | VARCHAR, exact original text |
| `number_of_providers_description` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_dual_color` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_description` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_dual_color` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_description` | VARCHAR, exact original text |
| `number_of_users_dual_color` | VARCHAR, exact original text |
| `	number_of_users_description` | VARCHAR, exact original text |
| `average_number_of_providers_per_county_dual_color` | VARCHAR, exact original text |
| `average_number_of_providers_per_county_description` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_dual_color` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_description` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_dual_color` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_description` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_dual_color` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_description` | VARCHAR, exact original text |
| `total_payment_dual_color` | VARCHAR, exact original text |
| `total_payment_description` | VARCHAR, exact original text |
| `number_of_fee_for_service_beneficiaries_change` | VARCHAR, exact original text |
| `number_of_providers_change` | VARCHAR, exact original text |
| `average_number_of_users_per_provider_change` | VARCHAR, exact original text |
| `percentage_of_users_out_of_ffs_beneficiaries_change` | VARCHAR, exact original text |
| `number_of_users_change` | VARCHAR, exact original text |
| `average_number_of_providers_per_county_change` | VARCHAR, exact original text |
| `number_of_dual_eligible_users_change` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_total_users_change` | VARCHAR, exact original text |
| `percentage_of_dual_eligible_users_out_of_dual_eligible_ffs_beneficiaries_change` | VARCHAR, exact original text |
| `total_payment_change` | VARCHAR, exact original text |

market_cbsa period counts:

[["2015-01-01 to 2015-12-31", 945], ["2016-01-01 to 2016-12-31", 945], ["2017-01-01 to 2017-12-31", 944], ["2018-01-01 to 2018-12-31", 944], ["2019-01-01 to 2019-12-31", 945], ["2020-01-01 to 2020-12-31", 942], ["2021-01-01 to 2021-12-31", 943], ["2022-01-01 to 2022-12-31", 932], ["2023-01-01 to 2023-12-31", 933], ["2024-01-01 to 2024-12-31", 933], ["2025-01-01 to 2025-12-31", 933]]

market_state_county period counts:

[["2020-01-01 to 2020-12-31", 3191], ["2020-04-01 to 2021-03-31", 3191], ["2020-07-01 to 2021-06-30", 3191], ["2020-10-01 to 2021-09-30", 3191], ["2021-01-01 to 2021-12-31", 3191], ["2021-04-01 to 2022-03-31", 3191], ["2021-07-01 to 2022-06-30", 3191], ["2021-10-01 to 2022-09-30", 3191], ["2022-01-01 to 2022-12-31", 3190], ["2022-04-01 to 2023-03-31", 3191], ["2022-07-01 to 2023-06-30", 3191], ["2022-10-01 to 2023-09-30", 3191], ["2023-01-01 to 2023-12-31", 3190], ["2024-01-01 to 2024-12-31", 3190], ["2025-01-01 to 2025-12-31", 3192]]
