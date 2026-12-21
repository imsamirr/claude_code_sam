# Weekly study, week ending 2026-12-20 (run 2026-12-21)

Deep dive: Slack DM D04Q2766RPW, ts 1797858823.171629 (no thread replies), full report https://claude.ai/artifact/8U7caycvMbBwnUhJeEkD2d; plus the two 2026-12-21 competitor launch scans in the same DM (07:20 and 10:54 EST).

Sheets (2 fps for the first 6 s, one frame per 3 s for the whole ad), `ads/video/scripts/pacing.py` output and local faster-whisper (base) transcripts were made in the run's scratchpad and are not committed (media rule). Re-make them from the links below with ffmpeg if needed. Findings: `.claude/skills/dr-video-editing/references/editing_library.md` → "2026-12-21 weekly study".

| Ad | Link | Length | pacing median | VO wpm | Why watched |
|---|---|---|---|---|---|
| LF35VC Shark Tank reader story | https://app.tryatria.com/ad/120251184672270335 | 332 s | one shot (static image + scrolling text) | no VO (music only) | best new launch, 2.26 / $50 on $496 |
| DECWK2_VID1 heavier long day | https://app.tryatria.com/ad/120251278603890335 (video from Drive "DECWK2 Spanish (in review)", ORIGINAL_ file; Atria has no URL) | 170 s | 1.30 s | 204 | new launch 1.66 on $324 |
| DECWK2_VID2 (sister cut, same ad name "Hook2") | https://app.tryatria.com/ad/120251278665590335 (Drive ORIGINAL_ file) | 107 s | 1.67 s | 222 | 1.06 on $334: the A/B partner of VID1 |
| COM225_Kyro390 Spanish H2 | https://app.tryatria.com/ad/120249959532680335 | 92 s | 2.23 s | 185 | worst fader by spend (1.41 → 1.06 on $4,245), not yet in the library |
| 807_Aubrey HOOK 03 | https://app.tryatria.com/ad/120248663004170335 | 144 s | 2.90 s | 192 | best efficient prospecting video; in the library since 2026-12-01, re-read only for the recut's timecodes |
| HIKE neurologist "3 lies" | https://app.tryatria.com/ad/m1093433823714884 | 216 s | 2.10 s | 215 | rising (rank 48 of 1,671), expert format |
| HIKE knee, daughter-PT testimonial | https://app.tryatria.com/ad/m1774289890786276 | 261 s | 1.97 s | 171 | ↑125 places in a day, first-person real-actor story |
| Oobend neighbor "it's not your age" | https://app.tryatria.com/ad/m30029523980067906 | 172 s | 0.57 s* | 185 | rising, rank 25; their first men's ad |
| OrthoFit boots-on-ice ranking | https://app.tryatria.com/ad/m2641700949632008 | 148 s | 1.72 s | 192 | rank 16 of 10,305; our ranking format made seasonal |
| Cuurt Denmark "Henrik" | https://app.tryatria.com/ad/m1844555160028567 | 274 s | 0.68 s* | 170 | foreign-elder story now on two brands; our men-60+ territory |

\* pacing.py counts the animated camera moves of these two AI films as cuts; their real shot length on the sheets is about 1.5-2.5 s.

Skipped: COM483 (watched 2026-12-14, same ad id; our own build, `ads/video/projects/com483`), COM284_HO1, COM320_HO1, COM336, COM423_HO1, COM376_HO1, COM454_HO3 (winners study 2026-12-21), COM55 (library 2026-12-07).

Atria: 14 MCP calls, each billed 1 workspace credit because the plan's 600 included MCP calls are used up (balance 15,993 after the first check, 15,982 after 11 calls, 15,974 at the end check: 19 credits since the first check, more than this session's 13 calls, because a parallel winners-study session spends from the same workspace; this session's share is about 14): 1 balance check at start and 1 at the end, 5 `analytics_ad_get`, 5 `inspo_ad_get`, 2 advertiser-scope `inspo_ad_search` (Orthora, Skincare Tested/Quia, for drama-ads). Plus 6 REST calls from the plan's API allowance (no credits) that tried other date windows for the missing DECWK2 video URLs. No paid transcripts: all transcripts were made locally.
