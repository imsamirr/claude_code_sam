# NaturalAway store rebrand: what you still need to do in Shopify admin

The connector can't edit these three things (no API access), so they need a few clicks in admin.

## 1. Policies (5 minutes)
Settings > Policies. For each policy below: open it, click the **Show HTML** button (`<>`) in the editor toolbar,
select all, paste the matching file's contents, then Save.

| Policy in admin | File | What changed |
|---|---|---|
| Refund policy | `refund-policy.html` | Matches the page: 90-day full refund by email, no need to send cards back |
| Privacy policy | `privacy-policy.html` | PRIMAL RANGE → NaturalAway, primalrange.com → reclaimnutra.com, date 2026-12-10 |
| Terms of service | `terms-of-service.html` | PRIMAL RANGE → NaturalAway, primalrange.com → reclaimnutra.com |
| Contact information | `contact-information.html` | Trade name: NaturalAway |
| Shipping policy | `shipping-policy.html` | No brand name in it; unchanged (US only, 4-5 days, 48 h processing) |

Email everywhere stays primalrangewellness@gmail.com (your choice).
The old /pages/privacy-policy, /pages/terms-conditions, /pages/refund-policy, /pages/shipping (and /pages/returns)
now redirect to these policies, so customers only ever see one version.

## 2. Store name
Settings > General > Store details > Store name: change "RECLAIM NUTRA" to **NaturalAway**.
This is what checkout, order emails, the browser tab and Shop Pay show. (The theme already prints NaturalAway itself.)
Also consider the sender name/email under Settings > Notifications.

## 3. Checkout logo
Settings > Checkout > Customize (opens the checkout editor) > Settings (brush icon) > Logo > upload
`brand-kit/logo/naturalaway-logo.png` (already in Files as naturalaway-logo.png). Set the size to Medium, then Save.
Same editor: Colors, e.g. buttons #08673B, accents #3BA9E0, to match the site.
Customer account pages use the same branding settings.
