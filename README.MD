# Solitu - Data Protection and De-identification SDK

**New machine?** See [SETUP.md](SETUP.md) for installing, running and testing Solitu.
**Context aware, pluggable and customizable PII de-identification service for text and images.**

---

[![Build Status](https://github.com/hassanhamza/Solitu/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/hassanhamza/Solitu/actions/workflows/ci.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-brightgreen.svg)](http://opensource.org/licenses/MIT)

## What is Solitu

Solitu helps to ensure sensitive data is properly managed and governed. It provides fast **_identification_** and **_anonymization_** modules for private entities in text such as credit card numbers, names, locations, social security numbers, bitcoin wallets, US phone numbers, financial data and more.

![Solitu demo gif](docs/assets/changing_text.gif)

---

### :blue_book: [Full documentation](https://hassanhamza.github.io/Solitu)


### :question: [Frequently Asked Questions](docs/faq.md)


### :flight_departure: [Examples](https://hassanhamza.github.io/Solitu/samples/)

---


### Goals

- Allow organizations to preserve privacy in a simpler way by democratizing de-identification technologies and introducing transparency in decisions.
- Embrace extensibility and customizability to a specific business need.
- Facilitate both fully automated and semi-automated PII de-identification flows on multiple platforms.

### Main features

1. **Predefined** or **custom PII recognizers** leveraging _Named Entity Recognition_, _regular expressions_, _rule based logic_ and _checksum_ with relevant context in multiple languages.
2. Options for connecting to external PII detection models.
3. Multiple usage options, **from Python or PySpark workloads through Docker to Kubernetes**.
4. **Customizability** in PII identification and de-identification.
5. Module for **redacting PII text in images** (standard image types and DICOM medical images).

:warning: Solitu can help identify sensitive/PII data in un/structured text. However, because it is using automated detection mechanisms, there is no guarantee that Solitu will find all sensitive information. Consequently, additional systems and protections should be employed.

## Installing Solitu

1. [Using pip](https://hassanhamza.github.io/Solitu/installation/#using-pip)
2. [Using Docker](https://hassanhamza.github.io/Solitu/installation/#using-docker)
3. [From source](https://hassanhamza.github.io/Solitu/installation/#install-from-source)
4. [Migrating from V1 to V2](./docs/solitu_V2.md)

## Running Solitu

1. [Getting started](https://hassanhamza.github.io/Solitu/getting_started)
2. [Setting up a development environment](https://hassanhamza.github.io/Solitu/development)
3. [PII de-identification in text](https://hassanhamza.github.io/Solitu/text_anonymization)
4. [PII de-identification in images](https://hassanhamza.github.io/Solitu/image-redactor)
5. [Usage samples and example deployments](https://hassanhamza.github.io/Solitu/samples)

---

## Support

- Before you submit an issue, please go over the [documentation](https://hassanhamza.github.io/Solitu/).
- For general discussions, please use the [GitHub repo's discussion board](https://github.com/hassanhamza/Solitu/discussions).
- If you have a usage question, found a bug or have a suggestion for improvement, please file a [GitHub issue](https://github.com/hassanhamza/Solitu/issues).

## Contributing

For details on contributing to this repository, see the [contributing guide](CONTRIBUTING.md).

This project has adopted the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).

