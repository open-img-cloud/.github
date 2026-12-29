![Open Images](https://raw.githubusercontent.com/open-img-cloud/.github/refs/heads/main/profile/img/open-images-logo.png)

**Open Images** publishes ready-to-use, **signed**, **reproducible** cloud images for **OpenStack** and **Proxmox**, built in the open from official upstream releases.

- 🌐 **Website and catalog**: <https://openimages.cloud>
- 📦 **Image registry**: <https://images.openimages.cloud> (Swiss-hosted Infomaniak Object Storage behind the Cloudflare CDN)
- 🔐 **Verification guide**: <https://openimages.cloud/verify/>
- 📖 **Documentation**: <https://openimages.cloud/docs/> (getting started, image contract, catalog index, oic-sync, architecture)
- 🔄 **oic-sync**: keeps the images up to date in OpenStack Glance or as Proxmox VE templates (`pipx install oic-sync`, `.deb`, `.rpm`, container): <https://openimages.cloud/oic-sync/>
- 🧩 **Integrations**: [Terraform/OpenTofu provider](https://github.com/open-img-cloud/terraform-provider-openimages) (data sources: URL, checksums, Glance properties), [Ansible collection](https://github.com/open-img-cloud/ansible-collection-openimages), and a [command generator](https://openimages.cloud/get/) for OpenStack, Proxmox and Terraform
- 📜 **Conventions and image standards**: [`CONVENTIONS.md`](https://github.com/open-img-cloud/.github/blob/main/CONVENTIONS.md), [`IMAGE_STANDARDS.md`](https://github.com/open-img-cloud/.github/blob/main/docs/IMAGE_STANDARDS.md)

---

## What you get

- 🔁 **Reproducible builds** in public GitHub Actions workflows, from pinned upstream artefacts and a signed builder container. Commit, CI run and builder digest are recorded in every image's `MANIFEST.json`.
- 🧪 **Boot-tested twice** before and after publishing: in QEMU with a ConfigDrive, then on a live OpenStack (cloud-init, SSH and DNS must pass).
- 🔒 **Keyless cosign signatures** bound to the identity of our build workflows and logged in Sigstore's Rekor: nothing to manage on your side.
- ☁️ **One cloud-init policy** for every distribution: OpenStack (ConfigDrive), Proxmox (NoCloud) and any provider that speaks either.
- 📌 **Versioned, immutable paths**: `images.openimages.cloud/<os>/<version>/<file>`, plus a `latest/` alias that follows each release.

---

## Available images

Versions below are read live from each image's published manifest.

### Linux

| Image | Latest | Variants | Login user | Status | Repository |
|---|---|---|---|---|---|
| [Alpaquita Linux](https://openimages.cloud/images/alpaquita-linux/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Falpaquita-linux%2Flatest%2FMANIFEST-glibc.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | glibc, musl | `alpaquita` | ✅ Stable | [`alpaquita-linux`](https://github.com/open-img-cloud/alpaquita-linux) |
| [Alpine Linux](https://openimages.cloud/images/alpine-linux/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Falpine-linux%2Flatest%2FMANIFEST-uefi.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | BIOS, UEFI | `alpine` | ✅ Stable | [`alpine-linux`](https://github.com/open-img-cloud/alpine-linux) |
| [Amazon Linux 2023](https://openimages.cloud/images/amazon-linux-2023/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Famazon-linux-2023%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `ec2-user` | ✅ Stable | [`amazon-linux-2023`](https://github.com/open-img-cloud/amazon-linux-2023) |
| [Azure Linux 4](https://openimages.cloud/images/azure-linux-4/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fazure-linux-4%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | UEFI | `azurelinux` | ✅ Stable | [`azure-linux-4`](https://github.com/open-img-cloud/azure-linux-4) |
| [Azure Linux 3](https://openimages.cloud/images/azure-linux-3/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fazure-linux-3%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | UEFI | `azurelinux` | ✅ Stable | [`azure-linux-3`](https://github.com/open-img-cloud/azure-linux-3) |
| [NixOS](https://openimages.cloud/images/nixos/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fnixos%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `nixos` | ✅ Stable | [`nixos`](https://github.com/open-img-cloud/nixos) |
| [Oracle Linux 8](https://openimages.cloud/images/oracle-linux-8/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Foracle-linux-8%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `cloud-user` | ✅ Stable | [`oracle-linux-8`](https://github.com/open-img-cloud/oracle-linux-8) |
| [Oracle Linux 9](https://openimages.cloud/images/oracle-linux-9/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Foracle-linux-9%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `cloud-user` | ✅ Stable | [`oracle-linux-9`](https://github.com/open-img-cloud/oracle-linux-9) |
| [Oracle Linux 10](https://openimages.cloud/images/oracle-linux-10/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Foracle-linux-10%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `cloud-user` | ✅ Stable | [`oracle-linux-10`](https://github.com/open-img-cloud/oracle-linux-10) |
| [Debian 13](https://openimages.cloud/images/debian-13/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fdebian-13%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `debian` | ✅ Stable | [`debian-13`](https://github.com/open-img-cloud/debian-13) |
| [Debian 12](https://openimages.cloud/images/debian-12/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fdebian-12%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `debian` | ✅ Stable | [`debian-12`](https://github.com/open-img-cloud/debian-12) |
| [Ubuntu 26.04 LTS](https://openimages.cloud/images/ubuntu-26.04/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fubuntu-26.04%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `ubuntu` | ✅ Stable | [`ubuntu-26.04`](https://github.com/open-img-cloud/ubuntu-26.04) |
| [Ubuntu 24.04 LTS](https://openimages.cloud/images/ubuntu-24.04/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fubuntu-24.04%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `ubuntu` | ✅ Stable | [`ubuntu-24.04`](https://github.com/open-img-cloud/ubuntu-24.04) |
| [Ubuntu 22.04 LTS](https://openimages.cloud/images/ubuntu-22.04/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fubuntu-22.04%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `ubuntu` | ✅ Stable | [`ubuntu-22.04`](https://github.com/open-img-cloud/ubuntu-22.04) |
| [CentOS Stream 10](https://openimages.cloud/images/centos-stream-10/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fcentos-stream-10%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `cloud-user` | ✅ Stable | [`centos-stream-10`](https://github.com/open-img-cloud/centos-stream-10) |
| [CentOS Stream 9](https://openimages.cloud/images/centos-stream-9/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fcentos-stream-9%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `cloud-user` | ✅ Stable | [`centos-stream-9`](https://github.com/open-img-cloud/centos-stream-9) |
| [Fedora 45](https://openimages.cloud/images/fedora-45/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Ffedora-45%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `fedora` | ✅ Stable | [`fedora-45`](https://github.com/open-img-cloud/fedora-45) |
| [Fedora 44](https://openimages.cloud/images/fedora-44/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Ffedora-44%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `fedora` | ✅ Stable | [`fedora-44`](https://github.com/open-img-cloud/fedora-44) |
| [Rocky Linux 10](https://openimages.cloud/images/rocky-linux-10/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Frocky-linux-10%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `rocky` | ✅ Stable | [`rocky-linux-10`](https://github.com/open-img-cloud/rocky-linux-10) |
| [AlmaLinux 10](https://openimages.cloud/images/almalinux-10/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Falmalinux-10%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `almalinux` | ✅ Stable | [`almalinux-10`](https://github.com/open-img-cloud/almalinux-10) |
| [Rocky Linux 9](https://openimages.cloud/images/rocky-linux-9/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Frocky-linux-9%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `rocky` | ✅ Stable | [`rocky-linux-9`](https://github.com/open-img-cloud/rocky-linux-9) |
| [AlmaLinux 9](https://openimages.cloud/images/almalinux-9/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Falmalinux-9%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `almalinux` | ✅ Stable | [`almalinux-9`](https://github.com/open-img-cloud/almalinux-9) |
| [Rocky Linux 8](https://openimages.cloud/images/rocky-linux-8/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Frocky-linux-8%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `rocky` | ✅ Stable | [`rocky-linux-8`](https://github.com/open-img-cloud/rocky-linux-8) |
| [AlmaLinux 8](https://openimages.cloud/images/almalinux-8/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Falmalinux-8%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `almalinux` | ✅ Stable | [`almalinux-8`](https://github.com/open-img-cloud/almalinux-8) |
| [openSUSE Leap 16](https://openimages.cloud/images/opensuse-leap-16/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fopensuse-leap-16%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `sles` | ✅ Stable | [`opensuse-leap-16`](https://github.com/open-img-cloud/opensuse-leap-16) |
| [Gentoo Linux](https://openimages.cloud/images/gentoo-linux/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fgentoo-linux%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `gentoo` | ✅ Stable | [`gentoo-linux`](https://github.com/open-img-cloud/gentoo-linux) |
| [Arch Linux](https://openimages.cloud/images/arch-linux/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Farch-linux%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `arch` | ✅ Stable | [`arch-linux`](https://github.com/open-img-cloud/arch-linux) |
| [Amazon Linux 2](https://openimages.cloud/images/amazon-linux-2/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Famazon-linux-2%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `ec2-user` | 📦 Archive<sup>1</sup> | [`amazon-linux-2`](https://github.com/open-img-cloud/amazon-linux-2) |

<sup>1</sup> Amazon Linux 2 reached end of life upstream on 2026-06-30. Builds continue for existing workloads; new deployments should target Amazon Linux 2023.

### BSD

| Image | Latest | Variants | Login user | Status | Repository |
|---|---|---|---|---|---|
| [FreeBSD 15](https://openimages.cloud/images/freebsd-15/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Ffreebsd-15%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `freebsd` | ✅ Stable | [`freebsd-15`](https://github.com/open-img-cloud/freebsd-15) |
| [FreeBSD 14](https://openimages.cloud/images/freebsd-14/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Ffreebsd-14%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) |  | `freebsd` | ✅ Stable<sup>2</sup> | [`freebsd-14`](https://github.com/open-img-cloud/freebsd-14) |

<sup>2</sup> 14.5 is the last FreeBSD 14 release; the 14 branch is supported until 2028-11-30. Prefer FreeBSD 15 for new deployments.

### Container and Kubernetes OS

| Image | Latest | Login | Status | Repository |
|---|---|---|---|---|
| [Flatcar Container Linux](https://openimages.cloud/images/flatcar/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fflatcar%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | `core` | ✅ Stable | [`flatcar`](https://github.com/open-img-cloud/flatcar) |
| [Talos Linux](https://openimages.cloud/images/talos-linux/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Ftalos-linux%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | `talosctl` (no SSH) | ✅ Stable | [`talos-linux`](https://github.com/open-img-cloud/talos-linux) |

> Immutable systems without cloud-init. Flatcar is the official Stable OpenStack image republished unchanged (OpenPGP-verified), configured with Ignition, and updates itself. Talos is built with Sidero Labs' signed imager and the qemu-guest-agent extension, managed through its API; community image, not an official Sidero Labs product.

### Network appliance

| Image | Latest | Login user | Status | Repository |
|---|---|---|---|---|
| [OPNsense](https://openimages.cloud/images/opnsense/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fopnsense%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | `root` | ✅ Stable | [`opnsense`](https://github.com/open-img-cloud/opnsense) |

> Community image built from the official signed OPNsense nano image, not an official OPNsense or Deciso product. No cloud-init: a small first-boot layer applies the SSH keys, hostname and web interface password from the instance metadata; the web interface is open on the WAN after boot.

### OpenStack components

| Component | Releases | Status | Repository |
|---|---|---|---|
| [Octavia Amphora](https://openimages.cloud/images/octavia-amphora/) | `2026.2`, `2026.1`, `2025.2`, `2025.1` | ✅ Stable | [`octavia-amphora`](https://github.com/open-img-cloud/octavia-amphora) |
| [Manila Service Image](https://openimages.cloud/images/manila-service-image/) | `2026.2`, `2026.1` | ✅ Stable | [`manila-service-image`](https://github.com/open-img-cloud/manila-service-image) |
| [Trove Guest Image](https://openimages.cloud/images/trove-guest-image/) | `2026.2`, `2026.1` | ✅ Stable | [`trove-guest-image`](https://github.com/open-img-cloud/trove-guest-image) |

> Amphora, Manila and Trove images follow the OpenStack release series. Older series stay at their immutable paths, so you can keep matching the release of your deployment.

### Test image

| Image | Latest | Login user | Status | Repository |
|---|---|---|---|---|
| [CirrOS](https://openimages.cloud/images/cirros/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fcirros%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | `cirros` | 🧪 Test only | [`cirros`](https://github.com/open-img-cloud/cirros) |

> CirrOS is republished byte for byte from upstream (checksum-verified, signed, boot-tested) for testing a cloud with Tempest or smoke checks. It has a well-known password: never use it for workloads.

### Rescue image

| Image | Latest | Login user | Status | Repository |
|---|---|---|---|---|
| [Cloud Rescue](https://openimages.cloud/images/cloud-rescue/) | ![latest](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fimages.openimages.cloud%2Fcloud-rescue%2Flatest%2FMANIFEST.json&query=%24.version&label=latest&color=2459c4&cacheSeconds=3600) | `rescue` | ✅ Stable | [`cloud-rescue`](https://github.com/open-img-cloud/cloud-rescue) |

> Boot it with `openstack server rescue` (or lend it a Proxmox disk) to repair a VM that no longer starts: a menu mounts the broken system, checks filesystems, resets passwords, adds SSH keys and rebuilds the boot loader. Rocky Linux 9 based.

### Build your own

| Kit | Purpose | Repository |
|---|---|---|
| Windows Server 2022 | Build a Windows image with Cloudbase-Init from your own ISO. No image is published: Microsoft's license does not allow redistribution | [`windows-server-2022`](https://github.com/open-img-cloud/windows-server-2022) |

> Need another distribution? [Open an issue](https://github.com/open-img-cloud/.github/issues): new images are added on demand.

---

## Verify a downloaded image

```bash
curl -fLO https://images.openimages.cloud/alpine-linux/3.25.0/alpine-3.25.0-uefi-x86_64.qcow2
curl -fLO https://images.openimages.cloud/alpine-linux/3.25.0/alpine-3.25.0-uefi-x86_64.qcow2.bundle

cosign verify-blob alpine-3.25.0-uefi-x86_64.qcow2 \
  --bundle alpine-3.25.0-uefi-x86_64.qcow2.bundle --new-bundle-format \
  --certificate-identity-regexp '^https://github.com/open-img-cloud/\.github/\.github/workflows/build-(libguestfs|dib|nix-flake|freebsd)-image\.yml@' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

`Verified OK` means the file was produced, unmodified, by one of our reusable build workflows. The [verification guide](https://openimages.cloud/verify/) also covers checksums and reading the provenance manifest.

---

## How it works

Everything runs from this repository: **reusable workflows** and **composite actions** shared by every image repo. An image repo stays thin: a pinned `VERSION`, one build hook and an upstream watcher. Four build engines cover the catalog:

| Engine | Used for | Hook |
|---|---|---|
| libguestfs | Customising official upstream cloud images | `build/customize.sh` |
| diskimage-builder | Images assembled from scratch (Octavia, Manila, Trove, Gentoo) | `build/dib-build.sh` |
| Nix flake | NixOS, through the native NixOS image framework | `build/nix-build.sh` |
| Build script | Images produced by their own script: FreeBSD, OPNsense, Talos Linux (official imager) | `build/build.sh` |

A daily watcher opens a pull request when upstream ships a new version. A tag on the merged version builds, boot-tests, signs and publishes the image. Builds run on GitHub-hosted runners with KVM.

Storage: [Infomaniak Object Storage](https://www.infomaniak.com/en/hosting/public-cloud/object-storage) in Switzerland is the single source of truth, served through the Cloudflare CDN by [`images-router`](https://github.com/open-img-cloud/images-router). The website lives in [`oic-website`](https://github.com/open-img-cloud/oic-website).

---

## Licensing

Image repositories are released under **GPL-2.0** (GPL-3.0 for `freebsd-15` and `freebsd-14`, BSD-2-Clause for `opnsense`), the website under **Apache-2.0**. See each repository's `LICENSE`.

⚠️ **The OS images themselves keep the licensing terms of their upstream distributions** (Alpine, Amazon Linux, NixOS, Oracle Linux…). Review them before production use.

---

## Contribute

Issues and pull requests are welcome: a new distribution, another architecture (arm64, riscv64), a security report or a pipeline improvement. To add an image repo, start with [`CONVENTIONS.md`](https://github.com/open-img-cloud/.github/blob/main/CONVENTIONS.md).

---

⭐ **Find these images useful? [Star the project](https://github.com/open-img-cloud/.github)**: it is the easiest way to help other operators find it.

**Build once. Verify everywhere. Deploy anywhere.**
