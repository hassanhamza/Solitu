# Build and release process

Solitu uses GitHub Actions workflows to validate, build, release, and deliver official artifacts.

## Workflows

The following workflows are maintained as part of the Solitu development process:

- [CI](https://github.com/hassanhamza/Solitu/blob/main/.github/workflows/ci.yml) - triggered for pull requests and merges to the main branch.
    - Linting
    - Dependency review
    - Unit tests
    - Package builds
    - Container builds and E2E tests
- [Release](https://github.com/hassanhamza/Solitu/blob/main/.github/workflows/release.yml) - manually triggered for official releases.
    - Publishes Python packages to [PyPI](https://pypi.org/search/?q=solitu)
    - Publishes container images to [GitHub Container Registry](https://github.com/hassanhamza?tab=packages)
    - Creates a draft GitHub release

## Container image publishing

Official Solitu container images are published to GitHub Container Registry (GHCR) under the `hassanhamza` account:

- [`ghcr.io/hassanhamza/solitu-analyzer`](https://github.com/users/hassanhamza/packages/container/package/solitu-analyzer)
- [`ghcr.io/hassanhamza/solitu-anonymizer`](https://github.com/users/hassanhamza/packages/container/package/solitu-anonymizer)
- [`ghcr.io/hassanhamza/solitu-image-redactor`](https://github.com/users/hassanhamza/packages/container/package/solitu-image-redactor)

The analyzer and anonymizer are also published as distroless images in the same repositories, built from `Dockerfile.distroless` and tagged with a `-distroless` suffix (for example `solitu-analyzer:latest-distroless` and `solitu-analyzer:<release-version>-distroless`, plus per-platform `-linux-amd64` and `-linux-arm64` tags). The unsuffixed tags, including `latest`, remain the default images. There is no distroless image-redactor. CI runs the e2e tests against both the default and the distroless images.
To pull the latest image:

```sh
docker pull ghcr.io/hassanhamza/solitu-analyzer:latest
```

For production deployments, avoid relying on the moving `latest` tag. Pin the release tag shown on the relevant [GitHub Packages page](https://github.com/hassanhamza?tab=packages), for example:

```sh
docker pull ghcr.io/hassanhamza/solitu-analyzer:<release-version>
```



## PyPI publishing with OIDC

The release workflow uses OIDC (OpenID Connect) trusted publishing to PyPI, which eliminates the need to manage PyPI API tokens. This requires:

1. **PyPI configuration**: Each package (`solitu-analyzer`, `solitu-anonymizer`, and the other Solitu packages) must be configured on PyPI to trust the GitHub repository and workflow.
2. **GitHub workflow permissions**: The workflow uses `pypa/gh-action-pypi-publish@release/v1` with `id-token: write`.
3. **No PyPI secrets**: No PyPI API tokens need to be stored as GitHub secrets.

Benefits of OIDC:

- Enhanced security through short-lived tokens
- No manual token management
- Automatic token rotation
- Audit trail of publishing activities

## GHCR publishing permissions

The container publishing jobs authenticate to GHCR with the workflow `GITHUB_TOKEN` by default and require `packages: write` permissions. If the workflow is run from a fork, set the `GHCR_TOKEN` secret and optional `GHCR_USERNAME` variable to credentials that can publish packages to the `hassanhamza` account, or run the release from the migrated repository.
