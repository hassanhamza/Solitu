# Text anonymization

Solitu's features two main modules for anonymization PII in text:

- [Solitu analyzer](analyzer/index.md): Identification of PII in text
- [Solitu anonymizer](anonymizer/index.md): De-identify detected PII entities using different operators

In most cases, we would run the Solitu analyzer to detect where PII entities exist,
and then the Solitu anonymizer to remove those using specific operators (such as redact, replace, hash or encrypt)

This figure presents the overall flow in high level:

![Analyze and anonymize](assets/analyze-anonymize.png)

- The [Solitu Analyzer](analyzer/index.md) holds multiple recognizers, each one capable of detecting specific PII entities. These recognizers leverage regular expressions, deny lists, checksum, rule based logic, Named Entity Recognition ML models and context from surrounding words.
- The [Solitu Anonymizer](anonymizer/index.md) holds multiple operators, each one can be used to anonymize the PII entity in a different way. Additionally, it can be used to de-anonymize an already anonymized entity (For example, decrypt an encrypted entity)
