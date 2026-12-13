#!/usr/bin/env python3
"""
webfetch - Fetch a URL using the best available method.

Tries in order:
1. Official API (if known for this domain)
2. Direct HTTP with appropriate headers
3. Headless browser (Playwright/Puppeteer) if available
4. Reports captcha or failure if blocked

Usage:
    webfetch <url>
    webfetch --method http <url>
    webfetch --method browser <url>
    webfetch --json <url>  # Output JSON metadata
"""
import sys
import argparse
import json
import time
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime
import pytz

# Known API endpoints for common sites
KNOWN_APIS = {
    'huggingface.co': 'https://huggingface.co/api',
    'github.com': 'https://api.github.com',
}

# Known captcha/challenge patterns
CAPTCHA_PATTERNS = {
    'cloudflare': ['cf-chl', 'challenge-platform', 'turnstile'],
    'recaptcha': ['g-recaptcha', 'google.com/recaptcha'],
    'hcaptcha': ['h-captcha', 'hcaptcha.com'],
}

def get_ct_timestamp():
    """Get current timestamp in Central Time."""
    ct = pytz.timezone('America/Chicago')
    return datetime.now(ct).strftime('%Y-%m-%d %H:%M:%S CT')

def detect_captcha(html_content, url):
    """Detect if page contains captcha/challenge."""
    html_lower = html_content.lower()
    
    for provider, patterns in CAPTCHA_PATTERNS.items():
        for pattern in patterns:
            if pattern in html_lower:
                return provider
    
    # Check for common challenge indicators
    if 'access denied' in html_lower or '429' in html_content:
        return 'rate-limit'
    
    return None

def fetch_http(url, timeout=10):
    """Fetch URL via HTTP with browser-like headers."""
    import requests
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    }
    
    start = time.time()
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        elapsed = time.time() - start
        
        return {
            'success': resp.status_code == 200,
            'status_code': resp.status_code,
            'content': resp.text,
            'elapsed': elapsed,
            'method': 'http',
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'elapsed': time.time() - start,
            'method': 'http',
        }

def fetch_browser(url, timeout=30):
    """Fetch URL via headless browser (placeholder — requires Playwright/Puppeteer)."""
    # This is a placeholder. Real implementation would use:
    # - Playwright: playwright.sync_api
    # - Puppeteer: pyppeteer or node subprocess
    return {
        'success': False,
        'error': 'Browser automation not available in this environment',
        'elapsed': 0,
        'method': 'browser',
    }

def try_api(url):
    """Try official API if domain is known."""
    parsed = urlparse(url)
    domain = parsed.netloc.replace('www.', '')
    
    if domain not in KNOWN_APIS:
        return None
    
    # Construct API URL (simplified — real implementation would map paths)
    api_base = KNOWN_APIS[domain]
    # For now, just return None to fall through to HTTP
    return None

def fetch(url, method='auto'):
    """Main fetch logic with fallback."""
    result = {
        'url': url,
        'fetched_at': get_ct_timestamp(),
        'attempts': [],
    }
    
    # Try API first if auto
    if method == 'auto':
        api_result = try_api(url)
        if api_result and api_result.get('success'):
            result['attempts'].append(api_result)
            result.update(api_result)
            return result
    
    # Try HTTP
    if method in ['auto', 'http']:
        http_result = fetch_http(url)
        result['attempts'].append(http_result)
        
        if http_result.get('success'):
            # Check for captcha in response
            captcha = detect_captcha(http_result.get('content', ''), url)
            if captcha:
                http_result['captcha'] = captcha
                http_result['success'] = False
                http_result['error'] = f'Captcha detected: {captcha}'
            else:
                result.update(http_result)
                return result
    
    # Try browser if auto or explicitly requested
    if method in ['auto', 'browser']:
        browser_result = fetch_browser(url)
        result['attempts'].append(browser_result)
        
        if browser_result.get('success'):
            result.update(browser_result)
            return result
    
    # All methods failed
    result['success'] = False
    result['error'] = 'All fetch methods failed'
    return result

def main():
    parser = argparse.ArgumentParser(
        description='Fetch a URL using the best available method',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  webfetch https://huggingface.co/api/models/Qwen/Qwen3-Coder-30B-A3B-Instruct
  webfetch --method http https://example.com
  webfetch --json https://github.com/QwenLM/Qwen3
        """
    )
    parser.add_argument('url', help='URL to fetch')
    parser.add_argument('--method', choices=['auto', 'http', 'browser'], default='auto',
                        help='Fetch method (default: auto)')
    parser.add_argument('--json', action='store_true', help='Output JSON metadata')
    parser.add_argument('--timeout', type=int, default=10, help='Timeout in seconds')
    
    args = parser.parse_args()
    
    result = fetch(args.url, args.method)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result.get('success'):
            # Print content (truncate if too long)
            content = result.get('content', '')
            if len(content) > 5000:
                print(content[:5000])
                print(f"\n... [truncated, {len(content)} total chars]")
            else:
                print(content)
        else:
            print(f"Error: {result.get('error', 'Unknown error')}", file=sys.stderr)
            if result.get('captcha'):
                print(f"Captcha provider: {result['captcha']}", file=sys.stderr)
            sys.exit(1)
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
