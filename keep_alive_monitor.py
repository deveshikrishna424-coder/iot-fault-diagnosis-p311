"""
24/7 Uptime Monitor & Keep-Alive Utility for Project P_311.
Pings the Streamlit Cloud deployment, verifies HTTP 200 health status,
and can optionally run a headless Playwright browser check to wake sleeping apps.

Usage:
    python keep_alive_monitor.py --once
    python keep_alive_monitor.py --playwright
    python keep_alive_monitor.py --loop --interval 600
"""
import argparse
import sys
import time
from datetime import datetime, timezone
import httpx

DEFAULT_APP_URL = "https://deveshikrishna424-coder-iot-fault-diagnosi-streamlit-app-hssttm.streamlit.app/"


def check_uptime(url: str = DEFAULT_APP_URL, timeout: float = 20.0) -> bool:
    """Verify both the main Streamlit page and /_stcore/health return HTTP 200."""
    base_url = url.rstrip("/")
    targets = [f"{base_url}/_stcore/health", f"{base_url}/"]
    all_ok = True

    for target in targets:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        start = time.perf_counter()
        try:
            resp = httpx.get(target, follow_redirects=True, timeout=timeout)
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
            ok = resp.status_code == 200
            status_tag = "OK" if ok else "FAIL"
            print(f"[{ts}] [{status_tag}] {target} -> HTTP {resp.status_code} ({elapsed_ms} ms)")
            if not ok:
                all_ok = False
        except Exception as exc:
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
            print(f"[{ts}] [ERROR] {target} -> {exc} ({elapsed_ms} ms)")
            all_ok = False

    return all_ok


def wake_with_playwright(url: str = DEFAULT_APP_URL) -> bool:
    """Open the app in headless Chromium and click wake-up if sleeping."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is not installed. Run: pip install playwright && playwright install chromium")
        return False

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)

        wake_btn = page.get_by_role("button", name="Yes, get this app back up!")
        if wake_btn.count() > 0:
            print(f"[{ts}] App was sleeping (Zzzz). Clicking wake-up button...")
            wake_btn.click()
            page.wait_for_timeout(35000)
        else:
            print(f"[{ts}] App is already awake.")

        title = page.title()
        print(f"[{ts}] Loaded page title: {title}")
        browser.close()
        return "IoT Fault Diagnosis" in title or "Streamlit" in title


def main():
    parser = argparse.ArgumentParser(description="P_311 24/7 Uptime Monitor & Keep-Alive")
    parser.add_argument("--url", default=DEFAULT_APP_URL, help="Live Streamlit Cloud URL")
    parser.add_argument("--loop", action="store_true", help="Run continuously 24/7")
    parser.add_argument("--interval", type=int, default=600, help="Ping interval in seconds (default: 600s / 10m)")
    parser.add_argument("--once", action="store_true", help="Run a single HTTP health check and exit")
    parser.add_argument("--playwright", action="store_true", help="Use headless Chromium to wake & keep WebSocket alive")
    args = parser.parse_args()

    if args.playwright and not args.loop:
        ok = wake_with_playwright(args.url)
        sys.exit(0 if ok else 1)

    if not args.loop:
        ok = check_uptime(args.url)
        sys.exit(0 if ok else 1)

    print(f"Starting 24/7 uptime monitor for {args.url} every {args.interval}s ...")
    while True:
        if args.playwright:
            wake_with_playwright(args.url)
        else:
            check_uptime(args.url)
        time.sleep(max(30, args.interval))


if __name__ == "__main__":
    main()
