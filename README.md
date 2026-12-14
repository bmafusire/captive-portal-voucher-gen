# Captive Portal Wi-Fi Voucher Generator

A zero-dependency Python CLI utility built for **wireless network engineers**, **Starlink community hotspot operators**, and **Ruijie Reyee / MikroTik / Omada administrators** to generate collision-free captive portal access codes, CSV bulk-import sheets, and ready-to-print HTML voucher cards.

## Key Features
- **Zero External Dependencies:** Runs out of the box on Python 3.8+ using `secrets` for cryptographically strong, non-predictable voucher codes.
- **Ambiguity-Free Character Set:** Excludes look-alike characters (`0`, `O`, `1`, `I`, `L`) so end users never mistype printed vouchers.
- **Bulk CSV Import Output:** Exports `vouchers_import.csv` formatted with voucher code, plan name, validity duration, data cap, bandwidth profile, and batch metadata.
- **Printable Retail Voucher Sheet:** Automatically renders `vouchers_printable.html` in a clean grid ready for A4 printing and cutting.

## Quick Start
```bash
python voucher_gen.py --count 50 --plan "24H-UNLIMITED" --hours 24 --speed "10Mbps" --price "$1.00"
