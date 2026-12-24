# COM588 rewrite: blocked on StefanBrain allowance (2026-12-24)

Samir's direction (verbatim): "we need the amish to be wearing the ortho stretch shoe and that it was created by an ex-amish person that only sells it online and at amish markets. But there's no stock at the markets so its only sold online."

The ask to StefanBrain (chat chat_a7fb8b98834744f3abe9be21622e777b) is in rest_req.json. Both lanes refused:
- MCP: run_bc6ae48c54384200941b85438fc1618e failed with inference_allowance_exceeded (plan usage 100%, resets 2027-01-18 16:07 UTC).
- REST: api_wallet_exhausted, $0.80 available, $4.38 hold needed (rest_resp.json). Top up at https://stefanbrain.com/settings/developers.

Uploads (expire 2026-12-25): rules upload_99458ef0c63449b4b2d757b6a0bf1a8a, Dec 21 brief upload_2a79c719d970413db906e3f1e1bbe925, reference transcript upload_25130ba837d945d58318434417d72f31.
Next: once the wallet is topped up or the plan resets, resend rest_req.json (or the same message over MCP), review against the story notes in the ask, rebuild the Notion page.
