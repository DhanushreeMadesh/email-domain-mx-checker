# Email Domain MX Checker

A Python command-line tool that filters a domain list to those whose MX records point at Outlook mail hosts.

## Problem statement
Checking MX records one domain at a time is slow.

## Objectives
Filter domain lists reliably and separate "no match" from "lookup failed".

## Features
- Validates, normalises and de-duplicates domains
- Exact `outlook.com` suffix matching
- 10 parallel lookups with timeouts
- CSV output; `--all` reports every domain

## Technology
Python 3.10+, dnspython, pytest.

## Architecture
```mermaid
flowchart LR
 A[domains.txt] --> B[input_validator] --> C[mx_checker] --> D[report_generator] --> E[CSV]
```

## Folder structure
`main.py`, `src/` (validator, checker, report), `tests/`, `examples/`, `docs/`

## Installation
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Requirements
Python 3.10+, `requirements.txt`, and working DNS.

## How to run
```bash
python main.py domains.txt
python main.py domains.txt --all -o reports/all.csv
```
In Google Colab, upload the project and run `!python main.py domains.txt`.

## Example input
```
example.com
example.org
```

## Example output
Illustrative, not a real lookup:
```
domain,status,mx_records
example.com,outlook,example-com.mail.protection.outlook.com
```

## Screenshots
_Placeholder: add a screenshot after you run the project._

## Testing
```bash
python -m pytest
```
DNS is mocked.

## Error handling
Statuses: `outlook`, `other`, `no_mx`, `not_found`, `timeout`, `error`, `invalid`. Unreadable or empty input exits with code 1.

## Limitations
- An Outlook MX record shows where mail is routed, not who owns the domain or whether an address exists.
- Domains behind a third-party mail filter may show as `other`.
- Only `outlook.com` hosts are matched.
- The whole list is held in memory.

## Security and responsible use
Reads public DNS only. Do not use the results for unsolicited mail. Do not commit private domain lists.

## Future improvements
Configurable mail providers and retries.

## License
MIT, chosen because it is short and permissive. See [LICENSE](LICENSE).

## Author
[Your Name] · GitHub: [link] · LinkedIn: [link]
