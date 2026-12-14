```python
import argparse
import csv
import html
import secrets
from datetime import datetime, timezone

# Exclude visually ambiguous characters (0, O, 1, I, L)
SAFE_ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"


def generate_code(length: int = 8, prefix: str = "") -> str:
    body = "".join(secrets.choice(SAFE_ALPHABET) for _ in range(length))
    if len(body) >= 6:
        mid = len(body) // 2
        body = f"{body[:mid]}-{body[mid:]}"
    return f"{prefix}-{body}" if prefix else body


def generate_batch(
    count: int,
    length: int,
    prefix: str,
    plan: str,
    hours: int,
    data_gb: float,
    speed: str,
    price: str,
    csv_path: str,
    html_path: str,
) -> None:
    created_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    batch_id = datetime.now(timezone.utc).strftime("BATCH-%Y%m%d-%H%M%S")

    codes: set[str] = set()
    while len(codes) < count:
        codes.add(generate_code(length=length, prefix=prefix.upper().strip()))

    voucher_list = sorted(codes)
    quota_label = "Unlimited" if data_gb <= 0 else f"{data_gb:g} GB"

    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "voucher_code",
            "plan_name",
            "duration_hours",
            "data_quota",
            "bandwidth_profile",
            "retail_price",
            "batch_id",
            "created_utc",
        ])
        for code in voucher_list:
            writer.writerow([code, plan, hours, quota_label, speed, price, batch_id, created_utc])

    cards_html = []
    for code in voucher_list:
        cards_html.append(
            f"""
            <div class="card">
                <div class="header">{html.escape(plan)}</div>
                <div class="code">{html.escape(code)}</div>
                <div class="meta">Valid: {hours}h | Quota: {html.escape(quota_label)} | Speed: {html.escape(speed)}</div>
                <div class="footer">Price: {html.escape(price)} &bull; {html.escape(batch_id)}</div>
            </div>
            """
        )

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Wi-Fi Vouchers - {html.escape(batch_id)}</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 20px; background: #fff; color: #111; }}
  h2 {{ margin-bottom: 4px; }}
  .sub {{ color: #555; font-size: 13px; margin-bottom: 18px; }}
  .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }}
  .card {{ border: 1.5px dashed #333; border-radius: 6px; padding: 12px; text-align: center; page-break-inside: avoid; }}
  .header {{ font-size: 12px; font-weight: bold; text-transform: uppercase; color: #0b5ed7; letter-spacing: 0.5px; }}
  .code {{ font-family: 'Courier New', monospace; font-size: 20px; font-weight: bold; margin: 8px 0; letter-spacing: 1px; }}
  .meta {{ font-size: 11px; color: #333; }}
  .footer {{ font-size: 10px; color: #666; margin-top: 6px; }}
  @media print {{ body {{ margin: 8mm; }} }}
</style>
</head>
<body>
  <h2>Wi-Fi Hotspot Access Vouchers ({count} Codes)</h2>
  <div class="sub">Batch: {html.escape(batch_id)} | Generated: {html.escape(created_utc)}</div>
  <div class="grid">
    {''.join(cards_html)}
  </div>
</body>
</html>
"""

    with open(html_path, mode="w", encoding="utf-8") as hf:
        hf.write(page_html)

    print("=" * 64)
    print(f" GENERATED {count} VOUCHERS | Batch: {batch_id}")
    print(f" Plan: {plan} ({hours}h, {quota_label}, {speed}) @ {price}")
    print(f" CSV Export : {csv_path}")
    print(f" Print Sheet: {html_path}")
    print("=" * 64)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Captive Portal Wi-Fi Voucher Batch Generator")
    parser.add_argument("--count", type=int, default=30, help="Number of unique vouchers to generate")
    parser.add_argument("--length", type=int, default=8, help="Random character length per code")
    parser.add_argument("--prefix", default="WIFI", help="Optional batch prefix (e.g., WIFI, VIP)")
    parser.add_argument("--plan", default="24H-STANDARD", help="Plan display name")
    parser.add_argument("--hours", type=int, default=24, help="Validity duration in hours")
    parser.add_argument("--data-gb", type=float, default=0.0, help="Data cap in GB (0 = Unlimited)")
    parser.add_argument("--speed", default="10Mbps", help="Bandwidth profile label")
    parser.add_argument("--price", default="$1.00", help="Retail price label")
    parser.add_argument("--csv", default="vouchers_import.csv", help="Output CSV filename")
    parser.add_argument("--html", default="vouchers_printable.html", help="Output printable HTML filename")
    args = parser.parse_args()

    generate_batch(
        count=args.count,
        length=args.length,
        prefix=args.prefix,
        plan=args.plan,
        hours=args.hours,
        data_gb=args.data_gb,
        speed=args.speed,
        price=args.price,
        csv_path=args.csv,
        html_path=args.html,
    )
