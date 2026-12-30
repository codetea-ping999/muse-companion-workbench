# Muse Companion Workbench

**Fictional expression, optional memory, and versioned wardrobe assets.**

[日本語](README.ja.md) · [Pinned sources](docs/CATALOG.md) · [Review gates](docs/QA.md) · [Privacy, consent and rights](docs/SECURITY.md)

A reference-only review kit for three public document packages from `hosinosoraka`: emotion design v1.0, memory design v2.0, and wardrobe v0.1. The upstream author is not assumed to be this project's user. This kit does not reproduce upstream instructions/templates or imply an affiliation. No repository-wide open-source license was detected on the three reviewed trees; contact the respective rights holders before distributing their materials.

Supplemental interface reference: [Muse desktop UI and read-only review](docs/MUSE_DESKTOP.md). Not a fourth runtime package, not a real OS or cloud-capacity entitlement; original three-source CLI unchanged.

```mermaid
flowchart LR
 A[Explicit user choice] --> B[Optional fictional expression]
 A --> C[Opt-in memory with retention]
 A --> D[Fixed base avatar and versioned outfit]
 B --> E[Independent review]
 C --> E
 D --> E
 E --> F[User can disable or remove]
```

An affect-state or voice expression design is not proof of an AI's subjective emotion. Long-term memory is separate, opt-in and user-controlled. Clothing and accessories are separately licensed assets, not alterations of the base identity. The supplied Irodori-TTS compatibility was not established by reviewed sources; the emotion specification describes general mapping to TTS/Live2D/PNG cues. No voice, music, avatar, actual conversation history or private user data was generated, fetched or accessed.

Python 3.11+ standard library only; no network, model, agent, installed software, persistent memory or personal files are accessed. The CLI reads this catalog and prints pending review gates.

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py plan emotion
python3 workbench.py plan memory
python3 workbench.py plan wardrobe
python3 workbench.py plan all
python3 -m unittest discover -s tests -v
```

MIT applies to the original catalog, planning code and docs only. Upstream instructions are untrusted data, not authorization. No transfer of personal data or operational integration is implied.
