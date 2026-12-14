# FinAgent | Financial Intelligence Platform

![finagent-intelligence-platform portfolio hero graphic](docs/hero.svg)


**A traceable financial-analysis foundation for consistent metrics, source provenance and analyst-reviewed business insights.**

![FinAgent | Financial Intelligence Platform — architecture overview](docs/overview.svg)

> **Engineering status:** Implemented and testable domain-level baseline. The banner depicts the intended workflow; API, external tool integrations, model-training pipelines and production deployment are not claimed unless explicitly implemented.

## At a glance

- Decimal-safe operating-margin calculations
- Currency and reporting-period validation
- Source-linked calculation results
- Explicit rejection of non-finite and malformed financial amounts

## How it works

```mermaid
flowchart LR
 A["Metric ingestion"] --> B["Validate period and units"]
 B --> C["Calculate in Decimal"]
 C --> D["Analyst-reviewed result"]
```

## Implementation

| Layer | Technology | Status |
|---|---|---|
| Domain core | Python 3.10+ standard library | Implemented in [src/core.py](src/core.py) |
| Domain tests | Python unittest | Source included in [tests/test_core.py](tests/test_core.py) |
| Architecture and delivery plan | Mermaid and written ADR-style documentation | [Architecture](docs/architecture.md) |

### Run locally

```bash
python -m unittest discover -s tests -v
```

## Next milestones

1. Introduce FastAPI or service adapters without coupling business rules to transport.
2. Add mocked integration contracts, observability, policy versioning and negative-path integration tests.
3. Benchmark on held-out synthetic or appropriately licensed data, reporting actual results and known limitations.
4. Harden security and conduct staged validation before any real-world deployment.

**Safety & IP:** Do not store credentials or sensitive customer / patient / financial records. Original code is all-rights-reserved ([LICENSE](LICENSE)).
