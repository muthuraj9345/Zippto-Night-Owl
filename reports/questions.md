# Zippto Night Owl: 12 Business Questions

Definitions:
- Night = orders placed between 00:00 and 04:00 IST.
- Since launch = orders placed on or after 28 September 2026, 00:00 IST.
- Use cleaned data: delivered orders, deduplicated rows, excluded test orders, standardized cities, timestamps in IST. Refunds are separate negative rows linked by order_id.
- Costs come from cost_sheet.json and cost_rider_by_hour.csv.

1. Delivered orders after cleaning (all 16 weeks)?
2. Net GMV (GMV minus refunds) by city since launch? Rank cities.
3. Share of orders since launch that are night orders?
4. Average GMV order value for night and day orders since launch?
5. On-time percentage for night and day orders since launch?
6. Contribution margin per order for night and day, including store-nights with no orders?
7. City with most negative contribution margin per night order?
8. Night repeat rate among customers with at least one night order?
9. Refund rate for night and day orders?
10. Duplicate order rows removed?
11. Raw rows with UTC timestamps?
12. Night orders per assigned user for free-delivery and control groups, and percentage lift?