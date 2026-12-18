# B1G1 discount check — 2026-12-18 (draftOrderCalculate, acceptAutomaticDiscounts: true)

Discount: `gid://shopify/DiscountAutomaticNode/1558080782554` "The Bamboo Sheet Company: Buy 1, Get 1 Free"
(buy 1 of either product, get 1 of either at 100%, repeats; combines with order + shipping discounts only).

| Cart | Expected | Shopify subtotal |
|---|---|---|
| Sage/Queen ×1 | 119 | 119 |
| Sage/Queen + Black Stripe/Queen | 119 | 119 |
| Sage/Queen ×3 | 238 | 238 |
| Sage/King + Sage/Queen + Black Stripe/Full + Black Stripe/Twin | 258 | 258 |
| Burgundy/King + Blooming Pink Stripe/Twin | 139 | 139 |

Shopify frees the cheapest items, so a bundle's price = the `paid` most expensive sets.
