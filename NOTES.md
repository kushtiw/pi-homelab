\# Notes



\## Idle baseline (2026-12-23, microSD, Wi-Fi)

| Metric | Value |

|---|---|

| OS | Debian 13 (trixie), 64-bit |

| Memory used | 228 MiB of 7.9 GiB |

| Storage used | 2.1 GB of 117 GB |

| CPU temperature | 33.4°C |

| Throttling | None (0x0) |

| Ping from laptop | 34 ms average (9 to 101 ms) |



\## CPU load test (4 cores, 2 minutes)

| Metric | Idle | Load |

|---|---|---|

| CPU temperature | 33.4°C | 56°C |

| Fan | Off | 991 RPM |

## Problem: SSD failed before migration (2026-12-28 to 2026-12-30)
**Symptom:** SMART overall health FAILED on WD Blue SA510 1TB, firmware 52020100
**Evidence:**
- 0 reallocated sectors, 0 uncorrectable errors, 1,757 hours used
- Windows couldn't open the drive and froze while it was connected
- SANDISK Dashboard couldn't detect it
- Linux could read the files with a read-only mount
- Direct write test failed with an I/O error (0 bytes written)

**Suspected cause:** Firmware bug (vendor fix in 52046100), not confirmed
**Outcome:** Drive is effectively read-only. No project data was lost. Staying on microSD and making a warranty claim.
**Lesson:** Check SMART health and test writes before trusting a used drive.

## Testing lesson (2026-12-30)
Removed session.commit() from delete on purpose and the test still passed, because the missing file alone caused a 404. Added a check that the file is gone from the list, which catches it.