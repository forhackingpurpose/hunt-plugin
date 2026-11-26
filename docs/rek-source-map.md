# REK source reference

Static inventory of the supplied archive; no upstream scanner code is executed or bundled.

## rek-beta.py


Top-level symbols: SubdomainScanner, HTTPStatusChecker, DirectoryScanner, ReconTool, main

## rek.py


Top-level symbols: SubdomainScanner, WordlistGeneratorWrapper, LLMAssistant, HTTPStatusChecker, DirectoryScanner, ReconTool, print_help

## rek_ai_scanner.py
REK AI-Assisted Vulnerability Scanner — nuclei + gf pattern scanning with smart
deduplication and CVSS-like scoring.

Approach:
  1. nuclei with CRITICAL/HIGH severity templates
  2. gf pattern matching (xss, sqli, ssrf, redirect, lfi, rce, ssti, idor, cors, debug)
  3. Python-based deduplication and CVSS-like scoring layer
  4. CSV output with confidence scoring

Output columns: target, url, type, severity, confidence, evidence, tool

Top-level symbols: _run_cmd, _apply_path_multipliers, _score_finding, is_native_scanner_available, _parse_native_output, _extract_severity_from_text, run_native_scan, _run_nuclei, _run_gf_patterns, _deduplicate_findings, run_ai_assisted_scan, AIVulnScanner

## rek_ai_triage.py
REK AI-Powered Finding Triage Engine

Reads all result files from a REK scan directory, normalizes findings across
tools, applies a priority scoring model with multipliers, detects multi-step
attack chains, and produces a structured JSON report.

Scoring model:
  base_score   = severity_score (Critical=10, High=8, Medium=5, Low=2, Info=0.5)
  * path_mult  = admin(2x), API(1.3x), auth endpoint(1.5x), file handling(1.4x),
                 parameter with reflection(1.4x), CNAME dangling(3x)
  * cor

Top-level symbols: _normalize_severity, _ingest_csv, _ingest_txt, _ingest_json, _detect_handler, _apply_path_multipliers, score_finding, _deduplicate, detect_attack_chains, _generate_chain_steps, _identify_quick_wins, AITriage

## rek_api.py
REK REST API
Provides a FastAPI-based REST API for programmatic access to all REK capabilities.
Endpoints for subdomain enumeration, cloud recon, takeover detection, headers audit, etc.

Top-level symbols: save_jobs, load_jobs, start_api_server

## rek_asn.py
REK ASN Recon - Autonomous System Number and IP range discovery
Discovers ASNs for a domain/org and enumerates all associated IP ranges.
Uses BGP/ARIN/RIPEstat APIs (no API key needed for most).

Top-level symbols: ASNRecon

## rek_cloud_recon.py
REK Cloud Asset Recon - S3/Azure/GCP bucket & blob enumeration
Generates bucket name permutations from domain/org name and probes them concurrently.

Top-level symbols: CloudRecon

## rek_email_search.py


Top-level symbols: EmailSearcher, main

## rek_favicon.py
REK Favicon Fingerprinting - MurmurHash3 favicon hash detection
Computes favicon hashes and checks them against known vulnerable/interesting services.
Can be used with Shodan (if API key provided) to find related infrastructure.

Top-level symbols: mmh3_hash, compute_favicon_hash, FaviconScanner

## rek_github_dorking.py
REK GitHub Dorking & Secret Scanner
Searches GitHub for exposed secrets, credentials, and sensitive data related to a target.
Supports: code search dorking, repo scanning for secrets, commit history analysis.

Top-level symbols: scan_for_secrets, GitHubDorker

## rek_headers_audit.py
REK Headers Audit - CORS misconfiguration and security headers analysis
Checks for: CORS wildcards, missing security headers, exposed server info, etc.

Top-level symbols: HeadersAuditor

## rek_monitor.py
REK Continuous Monitoring
Runs subdomain enumeration on a schedule, diffs results against previous runs,
and alerts on new assets via configured notification channels.

Top-level symbols: MonitorState, enumerate_subdomains_quick, ContinuousMonitor

## rek_notify.py
REK Notification System
Sends scan alerts and finding notifications to Slack or Discord webhooks.
Supports: Slack Incoming Webhooks, Discord Webhooks, file-based config.

Top-level symbols: NotificationManager

## rek_osint.py
REK Enhanced OSINT Engine

Comprehensive OSINT module covering:
  1. Email harvesting — Hunter.io API + search-engine scraping (Google/Bing/Yahoo)
  2. Employee enumeration via public search scraping
  3. Technology stack detection without Wappalyzer dependency
     (HTTP headers, HTML meta tags, JS framework detection, CMS fingerprinting)
  4. Breach data lookup via HaveIBeenPwned API
  5. Certificate transparency search via crt.sh (enhanced)
  6. Google dorking for the target domain with struc

Top-level symbols: _extract_emails, _normalize_email, _is_generic_email, _extract_domain_base, _hunter_search, _scrape_search_emails, harvest_emails_async, detect_technologies_async, check_breach_async, crt_sh_search_async, google_dork_async, OSINTEngine

## rek_param_discovery.py
REK Parameter Discovery
Discovers hidden parameters on web endpoints via:
1. Wordlist-based GET/POST probing (Arjun-style reflection detection)
2. Passive extraction from page source, JS files, and existing URLs

Top-level symbols: random_string, extract_params_from_url, extract_params_from_source, ParamDiscovery

## rek_scope.py
REK Scope Manager
Handles in-scope and out-of-scope targets for bug bounty programs.
Supports: CIDR ranges, wildcard domains, exact domains, regex patterns.
Integrates with all REK modules to filter targets.

Top-level symbols: ScopeManager

## rek_takeover.py
REK Subdomain Takeover Detector
Checks subdomains for dangling CNAME records pointing to unclaimed cloud services.
Covers: GitHub Pages, Heroku, S3, Azure, Shopify, Fastly, Tumblr, WordPress, Pantheon, etc.

Top-level symbols: TakeoverDetector

## rek_wordlist_generator.py
REK Wordlist Generator
Intelligent wordlist generation for domain-specific reconnaissance

Top-level symbols: REKWordlistGenerator, main
