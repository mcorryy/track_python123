# EP/BVA Matrix: Transit Ticket Pricing

Specification source: `tasks.md`, Task 03, "Pricing Rules (normative specification)".
Currency: PLN. `BASE_FARE` = 100.00. Invalid input is rejected with `ValueError`.

## 1. Equivalence classes of the input `age`

| ID  | Class                 | Age range | Validity | Student status | Discount (%) | Representative | Expected result |
| --- | --------------------- | --------- | -------- | -------------- | ------------ | -------------- | --------------- |
| EP1 | Negative age          | < 0       | invalid  | any            | —            | -30            | ValueError      |
| EP2 | Free of charge        | 0 - 6     | valid    | any            | 100%         | 3              | 0.00            |
| EP3 | Half fare             | 7 - 18    | valid    | any            | 50%          | 12             | 50.00           |
| EP4 | Student     | 19 - 26   | valid    | True           | 51%          | 22             | 49.00           |
| EP5 | Young adult, regular  | 19 - 26   | valid    | False          | 0%           | 22             | 100.00          |
| EP6 | Regular fare          | 27 - 64   | valid    | any            | 0%           | 45             | 100.00          |
| EP7 | Senior fare           | 65 - 120  | valid    | any            | 60%          | 90             | 40.00           |
| EP8 | Age above the maximum | > 120     | invalid  | any            | —            | 150            | ValueError      |

## 2. Equivalence classes of the Large Family Card

The card acts on the price determined in section 1.

| ID  | Class                         | Condition                     | Representative       | Expected result              |
| --- | ----------------------------- | ----------------------------- | -------------------- | ---------------------------- |
| LF1 | Card holder, price above zero | card = True, base price > 0   | age 45, card         | 90.00 (10% off 100.00)       |
| LF2 | Card holder, free ticket      | card = True, base price = 0   | age 6, card          | 0.00 (no discount applied)   |
| LF3 | No card                       | card = False                  | age 45, no card      | 100.00 (unchanged)           |

## 3. Boundary values (two-value BVA)

| ID  | Boundary between | Age | Student | Card  | Expected   | Test id (pytest parameter id)                      |
| --- | ---------------- | --- | ------- | ----- | ---------- | -------------------------------------------------- |
| B01 | EP1 / EP2        | -1  | False   | False | ValueError | `test_should_reject_age_outside_valid_range[-1]`   |
| B02 | EP1 / EP2        | 0   | False   | False | 0.00       | `...boundaries[age-0-lower-bound-free]`            |
| B03 | EP2 / EP3        | 6   | False   | False | 0.00       | `...boundaries[age-6-upper-bound-free]`            |
| B04 | EP2 / EP3        | 7   | False   | False | 50.00      | `...boundaries[age-7-first-half-fare]`             |
| B05 | EP3 / EP4, EP5   | 18  | False   | False | 50.00      | `...boundaries[age-18-last-half-fare]`             |
| B06 | EP3 / EP4        | 19  | True    | False | 49.00      | `...boundaries[age-19-student]`                    |
| B07 | EP3 / EP5        | 19  | False   | False | 100.00     | `...boundaries[age-19-not-student]`                |
| B08 | EP4 / EP6        | 26  | True    | False | 49.00      | `...boundaries[age-26-student]`                    |
| B09 | EP5 / EP6        | 26  | False   | False | 100.00     | `...boundaries[age-26-not-student]`                |
| B10 | EP4, EP5 / EP6   | 27  | False   | False | 100.00     | `...boundaries[age-27-first-regular]`              |
| B11 | EP6 / EP7        | 64  | False   | False | 100.00     | `...boundaries[age-64-last-regular]`               |
| B12 | EP6 / EP7        | 65  | False   | False | 40.00      | `...boundaries[age-65-first-senior]`               |
| B13 | EP7 / EP8        | 120 | False   | False | 40.00      | `...boundaries[age-120-upper-bound-senior]`        |
| B14 | EP7 / EP8        | 121 | False   | False | ValueError | `test_should_reject_age_outside_valid_range[121]`  |

## 4. Boundary of the discount condition ("price greater than 0")

| ID  | Base price | Card | Expected | Test                                                         |
| --- | ---------- | ---- | -------- | ------------------------------------------------------------ |
| D01 | 0.00       | True | 0.00     | `test_should_keep_free_ticket_free_for_card_holder`          |
| D02 | 40.00      | True | 36.00    | `...discount_to_non_zero_fares[senior-40-to-36]`             |
| D03 | 49.00      | True | 44.10    | `test_should_round_discounted_price_to_two_decimal_places`   |

## 5. Traceability

Every row of sections 1-4 is implemented as one parametrized test case in
`tests/unit/test_ticket_pricing.py`.