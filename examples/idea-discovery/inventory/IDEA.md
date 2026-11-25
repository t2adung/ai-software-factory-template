# Low-stock report

## Problem, users and outcomes

A small operations team manually compares stock counts with reorder levels. The user selects a CSV and receives a shareable low-stock report. A 1,000-row sample should process in under two seconds on the team's test laptop.

## MVP requirements

- MVP-01 Validate the inventory CSV and identify rows where stock is at or below the reorder level.
- MVP-02 Preview flagged items and download a CSV with the same rows in input order.

## Exclusions and future enhancements

Exclude supplier integrations, notifications, automatic ordering and spreadsheet formats other than CSV. Optional follow-on work includes XLSX import and scheduled reports.

## Input contract

Accept a UTF-8 CSV up to 2 MiB and 10,000 data rows with headers sku, stock and reorder_level. Support quoted CSV fields. Require unique SKUs of 1–40 ASCII letters, digits, underscores or hyphens that start with a letter or digit. Counts are integers from 0 to 1,000,000. Reject invalid headers, duplicate SKUs or malformed rows with an error naming the header or record number. Reject the entire file on validation errors.

## Output contract

Show flagged count and rows in the preview. Download low-stock.csv with sku, stock and reorder_level in the original order and with UTF-8 encoding. A valid input with no matches produces a header-only file. Invalid input clears stale results and disables download. Keep input and output on-device.

## Feasibility and technology

Browser File API and a licensed CSV parser support a static web tool. A Python standard-library CSV utility is an alternative with fewer dependencies but requires a command or local UI wrapper. Recommend a browser tool and prototype profile. Example research notes dated 2026-11-25 describe local file access and parser support. Benchmark the workload in the target browser. [File API](https://developer.mozilla.org/en-US/docs/Web/API/File_API) · [Papa Parse documentation](https://www.papaparse.com/docs) · [Python CSV documentation](https://docs.python.org/3/library/csv.html)

## Complexity, cost and risks

Low to moderate complexity for strict parsing, bounded input size and download behavior. USD 0 in external setup and monthly charges for up to ten existing laptops processing 20 files each per month, excluding staff time and any future hosting. Inventory can be commercially sensitive. Bundle dependencies locally and send no file contents off device. Restrict SKU and numeric fields to prevent spreadsheet formula cells. Verify parser license and retain required notices.

## Acceptance and evaluation

- AC-01 (MVP-01) Use stock/level pairs 0/2, 2/2 and 3/2. Flag the first two. Reject an invalid header, duplicate SKU and formula-like SKU.
- AC-02 (MVP-02) Check that the preview and downloaded CSV contain the same two rows in input order. Verify a no-match file produces just headers and a subsequent invalid upload disables download.
- AC-03 (MVP-01) Time five runs of a synthetic 1,000-row file in the target browser. Each takes under two seconds. Verify the tool sends no inventory data over the network.

## Assumptions and open decisions

The intake asks for low-stock identification and a shareable list. The inclusive threshold, strict CSV schema and input limits are proposed defaults. Browser performance remains an implementation verification item. No open blockers for review.

**Tóm tắt duyệt:** Công cụ đọc CSV trên máy, lọc mặt hàng có tồn kho bằng hoặc dưới ngưỡng và cho tải danh sách. Bản đầu không tự đặt hàng. Chi phí dịch vụ dự kiến bằng 0 USD khi chạy trên máy có sẵn.
