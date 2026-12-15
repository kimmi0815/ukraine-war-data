# Data dictionary · v1.0.0

[Machine-readable schema and SHA-256 hashes](catalog.json) · [Sources](NOTICE.md)

The same table names apply to CSV and Parquet. A blank CSV field maps to null. Dates are inclusive, in local reporting calendars. Dates of events, publication and snapshot collection can differ.

## Calendar tables

**daily** has one row per date. Use `date` to join contacts, area and ru_reports. For ua_reports use `target_date`.

- `ua_claim_ru_increment` is the Ukrainian report's increment for Russian personnel. `ru_claim_ua_sum` is the sum of selected Russian daily headline numbers for Ukrainian personnel. Both carry the qualifications described below.
- `contacts` is the GSUA combat engagement count. `attacks_repelled` is the earlier attack-repulsion measure. They are separate indicators.
- `occupied_km2` is area in square kilometres from [DeepStateMap.live](https://deepstatemap.live/). `change_km2` is today minus yesterday, only where both dates have measurements. A positive difference means a larger mapped area.
- `ual_deaths` and `ual_missing` count eligible UALosses records. `missing_direct` (1,903 records) and `missing_linked` (80,287) partition the latter. Counts end at the last accepted date in each series. Within that window, zero means no eligible row dated that day. Reporting delays and selection affect both.

**weekly** (Saturday–Friday) and **monthly** (calendar) use `period_start`, `period_end` and `days` within the observed window. End periods can be short. Each `*_subtotal` uses only the days represented by `*_days`. For `ua_claim_ru_subtotal`, coverage is `ua_days`. For `ru_claim_ua_sum`, coverage is `ru_daily_days + ru_period_days`. The latter uses selected non-overlapping period reports wholly within the window in place of daily reports. A cross-boundary period is never prorated. Weekly values need not sum to a calendar month. Do not add multi-day and daily releases.

## Personnel reports

**ua_reports** · One row per comparison day. `report_date` is the morning report date, `target_date` the previous day, a comparison convention. `personnel_increment` comes from an explicit figure in the report (`official_stated`) or secondary compilation (`alternate_increment`). Four early dates have irregular cumulative reporting and the final day lacks the next morning's figure. `cumulative_reported_mirror` is a secondary running total. `official_cumulative_checked` is filled where checked in primary material. Associated URL columns identify the sources. Revisions can make increments differ from changes in the cumulative total.

**ru_reports** · One row per date, Moscow calendar. **ru_periods** · One row per published regular multi-day period. `reported_numbers_sum` adds numeric parts as printed. `stated_min` and `stated_max` apply the wording as integer inequalities, with open bounds left empty. Approximate wording can leave both blank. These bounds concern the wording only. `group_count` counts reporting groups. URL lists are space separated. `covering_official_period_urls` identifies multi-day coverage.

| coverage | Meaning |
|---|---|
| group_complete / group_partial | Six reporting groups represented / only some represented |
| early_report_scope_unverified | Earlier reports with uncertain scope |
| official_period_only | Covered by a multi-day report only |
| no_number_found | Report obtained, no number adopted |
| not_observed | No regular report located |

**ru_claims** · One number mentioned in a report. Report dates describe its heading. Claim dates describe the individual statement where known. `series` separates regular and Kursk reports, which may overlap. `reported_group_ru` is the reporting group label. `category` describes the type of reported loss. `qualifier` modifies `value_personnel` (at most, greater than, stated number or approximate). `included_in_report` is a 0/1 within-report decision. Multiple reports and mirrors may describe the same period. Summing this table would double count.

## Strength and authorized posts

**manpower** · One published or derived observation. Join `source_id` to **sources** for the title, author or organization, publication date at available precision and link. Observation IDs identify rows, not independent witnesses. Two observations can cite the same statement.

- `country` is the force described. `series` groups selected observations into Ukrainian national strength, Russian theater strength, front-line strength on either side, Ukrainian mobilization and Russian contracting. It is empty for supplementary indicators. `role` marks core observations, proxies and context.
- Read `metric`, `scope`, `aggregation`, `unit` and `note_ja` together. The observation months are `period_start` and `period_end`. A point within a quarter is not a quarterly average. Contracts and bonus payments may count the same intake. Proceedings are cases.
- `value_type` distinguishes estimates, official reports, targets, bounds and ranges. `value` can be blank where only bounds are available. `monthly_equivalent`, `monthly_low`, `monthly_high` are supplied conversions where available. No intervening months are imputed.

**authorized** · Selected national staffing laws and decrees. `act` is the instrument identifier. `adopted` and `effective` distinguish the act date from entry into force. `military_posts` is a subset of `total_posts`. RU rows cover the baseline at the start of 2022 and subsequent staffing decrees located through September 2026. Ukraine's amended Law 235-VIII, articles 1–2, provides for additional mobilized personnel during a special period. Its baseline alone cannot measure wartime force size. Sources are linked by row.

## Front-line indicators

**contacts** · One day, Kyiv time. `metric_type` separates combat engagements, attacks repelled, text without a stated total and unobserved reports. `basis` distinguishes the next morning's 24-hour report from earlier intraday figures (suffix indicates hour). `qualifier` records exact, approximate or greater-than wording. **sectors** · One day and Ukrainian sector label `sector_uk`. Sector reporting changes over time. The reported subset may not add up to the national total.

**area** · One selected map snapshot per observed date from 2022-04-03 through 2026-10-22. `file_id` is an archive reference. The occupied class was dissolved, clipped to a fixed Ukrainian land mask and measured on the WGS84 ellipsoid. Gray zones are excluded. Coverage and map corrections can change the result. The figures are derived measurements, not a measure of gross advances or a complete legal classification of territory.

**video_entries** · One collected LostArmour episode. `entry_id` is local to the release. `tag` preserves the publisher's category. `collection` identifies the listing or map feed. The date is assigned by the publisher, not the upload date. Multiple episodes can appear on a page, and pages can occur under more than one tag.

**video_daily** · One observed date and tag. `published` is the publisher's daily statistic. `collected` counts the local entries with usable dates. Missing combinations remain unknown. For the FPV tag only 1,457 detail records were collected versus 100,047 in the site series. A malformed date in each input is retained as null. The published null-date row contributes one to 112,792 across all rows. The 14,203 collected entries include 14,202 with a valid date. Counts measure coverage of published material, not validated events.

## Source records and experimental linkage

**records** · One listing in the August 2026 UALosses (UA) or LostArmour (LA) snapshots. `record_id` is unique within this release. `status` is the source listing at `snapshot_date`. KIA means listed dead and MIA means listed missing. No independent determination of combat death is implied.

- `death_date` is retained for an interpretable reported death date. `death_date_semantics` distinguishes it from publication and ambiguous parenthesized dates. `published_on` stores publication dates where identified. `missing_or_publication` is the LA missing field and can refer to publication.
- To reconstruct `daily`, select UA rows with nonempty `ual_series_date` and group by that date and source status. For deaths, `ual_basis` is reported, ambiguous, undated or before_window. For missing entries the order is to exclude a linked death or later death listing, prefer a direct disappearance date from the October detail check, then use an L1a match with one LA missing entry. The remaining records are undated. Direct and linked dates have different meanings.
- The UA death snapshot was taken on 1 August, UA and LA missing snapshots on 3 August and LA death snapshot on 24 August. The snapshots can disagree.

**groups** · One candidate group (`group_id`) from a 20 October 2026 linkage. Cross-list scores of at least 0.99 and exact within-list name-key and birth-date matches formed connected components. Group status is KIA if any source row is listed dead, otherwise MIA. Counts `ua_kia`, `ua_mia`, `la_kia`, `la_mia` add up to `n_records`. Name, birth-date and death-date conflict indicators are binary. A zero does not establish identity.

| link_class | Meaning |
|---|---|
| L1a | Two records, exact name and birth date, compatible reported death dates and no outside candidate scoring at least 0.5 |
| L1b | Other linked group without such an outside candidate |
| L1c | Linked group with an outside candidate scoring at least 0.5 |
| L2 / L3 / L4 | Singleton with best candidate score of 0.5–<0.99, 0.05–<0.5, or below 0.05 including no candidate |

**wartears** · Separate WarTears (WT) extract dated 12 August 2026. Includes all 56,991 rows tagged dead or missing. Death tag takes precedence when both occur, with `also_missing` indicating both. No cross-source group assigned. Never add this count to the other roster totals.

**names** · One row per `record_id`, joined to either records or wartears. `listed_name` is the main name in the processed source, including transliteration or encoding repair where applicable. 5,176 WT rows lack a name. A leading apostrophe protects spreadsheet readers where a source value starts with a formula character. Names can be incomplete, shared or mistaken. Never join on names alone.
