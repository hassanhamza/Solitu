# Installing Solitu

## Description

This document describes the installation of the entire
Solitu suite using `pip` (as Python packages) or using `Docker` (As containerized services).

## Using pip

!!! note "Note"

    Consider installing the Solitu python packages
    in a virtual environment like [venv](https://docs.python.org/3/tutorial/venv.html)
    or [conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html).

### Supported Python Versions

Solitu is supported for the following python versions:

* 3.11
* 3.12
* 3.13
* 3.14

### PII anonymization on text

For PII anonymization on text, install the `solitu-analyzer` and `solitu-anonymizer` packages
with at least one NLP engine (`spaCy`, `transformers` or `stanza`):

===+ "spaCy (default)"

    ```
    pip install solitu_analyzer
    pip install solitu_anonymizer
    python -m spacy download en_core_web_lg
    ```

=== "Transformers"

    ```
    pip install "solitu_analyzer[transformers]"
    pip install solitu_anonymizer
    python -m spacy download en_core_web_sm
    ```

    !!! note "Note"
        
        When using a transformers NLP engine, Solitu would still use spaCy for other capabilities,
        therefore a small spaCy model (such as en_core_web_sm) is required. 
        Transformers models would be loaded lazily. To pre-load them, see: [Downloading a pre-trained model](./analyzer/nlp_engines/transformers.md#downloading-a-pre-trained-model)

=== "Stanza"

    ```
    pip install "solitu_analyzer[stanza]"
    pip install solitu_anonymizer
    ```


    !!! note "Note"
        
        Stanza models would be loaded lazily. To pre-load them, see: [Downloading a pre-trained model](./analyzer/nlp_engines/spacy_stanza.md#download-the-pre-trained-model).

### GPU acceleration (optional)

For GPU acceleration, install the appropriate dependencies for your hardware:

- **Linux with NVIDIA GPU**: `pip install "spacy[cuda12x]"` (or the version matching your CUDA installation)
- **macOS with Apple Silicon**: MPS is detected automatically, no additional dependencies required.

For detailed GPU setup, verification, and troubleshooting, see [GPU Acceleration](./analyzer/nlp_engines/gpu_usage.md).

### PII redaction in images

For PII redaction in images

1. Install the `solitu-image-redactor` package:

    ```sh
    pip install solitu_image_redactor
    
    # Solitu image redactor uses the solitu-analyzer
    # which requires a spaCy language model:
    python -m spacy download en_core_web_lg
    ```

2. Install an OCR engine. The default version uses the [Tesseract OCR Engine](https://github.com/tesseract-ocr/tesseract).
More information on installation can be found [here](image-redactor/index.md#installation).

## Using Docker

Solitu can expose REST endpoints for each service using Flask and Docker.
To download the Solitu Docker containers, run the following command:

!!! note "Note"

    This requires Docker to be installed. [Download Docker](https://docs.docker.com/get-docker/).

!!! note "Container images"

    Solitu container images are published to [GitHub Container Registry](https://github.com/hassanhamza?tab=packages) under `ghcr.io/hassanhamza`. For production, pin an explicit release tag rather than `latest`.

### For PII anonymization in text

For PII detection and anonymization in text, the `solitu-analyzer`
and `solitu-anonymizer` modules are required.

```sh
# Download Docker images
docker pull ghcr.io/hassanhamza/solitu-analyzer
docker pull ghcr.io/hassanhamza/solitu-anonymizer

# Run containers with default ports
docker run -d -p 5002:3000 ghcr.io/hassanhamza/solitu-analyzer:latest

docker run -d -p 5001:3000 ghcr.io/hassanhamza/solitu-anonymizer:latest
```

### For PII redaction in images

For PII detection in images, the `solitu-image-redactor` is required.

```sh
# Download Docker image
docker pull ghcr.io/hassanhamza/solitu-image-redactor

# Run container with the default port
docker run -d -p 5003:3000 ghcr.io/hassanhamza/solitu-image-redactor:latest
```

Once the services are running, their APIs are available.
API reference and example calls can be found [here](api.md).

## Install from source

To install Solitu from source, first clone the repo:

* using HTTPS

```sh
git clone https://github.com/hassanhamza/Solitu.git
```

* Using SSH

```sh
git clone git@github.com:hassanhamza/Solitu.git
```

Then, build the containers locally.

!!! note "Note"
    Solitu uses [docker-compose](https://docs.docker.com/compose/) to manage the different Solitu containers.

From the root folder of the repo:

```sh
docker-compose up --build
```

Alternatively, you can build and run individual services.
For example, for the `solitu-anonymizer` service:

```sh
docker build ./solitu-anonymizer -t solitu/solitu-anonymizer
```

And run:

```sh
docker run -d -p 5001:3000 solitu/solitu-anonymizer
```

---

For more information on developing locally,
refer to the [setting up a development environment](development.md) section.
