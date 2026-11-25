# Monthly seat-price estimator

## Problem, users and outcomes

Sales staff need quick, consistent estimates during customer calls. Enter a seat count and see a monthly price in one screen. A staff member should get a valid estimate in under 30 seconds without a calculator.

## MVP requirements

- MVP-01 Accept a seat count and calculate monthly price using the approved flat rate.
- MVP-02 Show the seat count, per-seat price and monthly total, and clear stale totals on invalid input.

## Exclusions and future enhancements

Exclude discounts, taxes, invoicing, payment and customer records. Optional enhancements include annual quotes and pricing tiers.

## Input contract

Accept a required base-10 integer from 1 through 1,000. Reject blank entries, decimals and out-of-range values. Set the rate in version-controlled configuration as 1200 US cents per seat per month.

## Output contract

Show seat count, USD 12.00 per seat per month and total in USD with two decimal places. Display a field-level error and suppress the total for invalid input. A quote is informational and has no side effects.

## Feasibility and technology

Recommend a static React page if reusing the Node/React reference UI, or plain browser JavaScript for a standalone page. Integer-cent arithmetic keeps results exact in either approach. Use the MVP profile. The calculation needs no external research.

## Complexity, cost and risks

Low complexity given the single rate and input. USD 0 external setup and recurring costs for local use by up to five colleagues on existing devices, excluding staff time. Collect no customer identifiers. Test configured rates to mitigate inaccurate estimates. Review dependency licenses before redistribution and avoid third-party scripts.

## Acceptance and evaluation

- AC-01 (MVP-01) Test 1, 10 and 1,000 seats. Totals equal USD 12.00, USD 120.00 and USD 12,000.00.
- AC-02 (MVP-02) Enter 10 seats with a keyboard and verify the count, rate and total appear within one second on the test device. In a timed walkthrough a staff member can obtain the result within 30 seconds.
- AC-03 (MVP-02) Edit a valid count to blank, 0, 1.5 or 1001. Each shows an error and clears the previous quote.

## Assumptions and open decisions

The intake establishes monthly pricing by seat. In the synthetic clarification, the user answered “Use a flat $12 per seat in USD.” The 1,000-seat limit and local use are proposed defaults. No open blockers for review.

**Tóm tắt duyệt:** Nhân viên nhập số ghế để xem giá theo tháng, với mức 12 USD mỗi ghế. Bản đầu không có thuế, chiết khấu hay thanh toán. Dùng nội bộ trên thiết bị sẵn có thì không phát sinh chi phí ngoài.
