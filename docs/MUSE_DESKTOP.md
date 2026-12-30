# Muse desktop interface reference / Muse専用デスクトップUIの補足

**Supplemental reference only.** Emotion, memory and wardrobe remain the original three independent packages. This fourth reference is for a possible desktop-style *interface*, not a new companion engine or a real OS. Nothing has been installed or launched, and this supplemental addition has not changed the existing three-source CLI or workflow.

## Source and scope / 出典

- Upstream [fuzionix/muse-os](https://github.com/fuzionix/muse-os) · [pinned README 75a2db232f9c111eaa60b4991f9b620d56e622d2](https://github.com/fuzionix/muse-os/blob/75a2db232f9c111eaa60b4991f9b620d56e622d2/README.md) · [BUILD.md](https://github.com/fuzionix/muse-os/blob/75a2db232f9c111eaa60b4991f9b620d56e622d2/BUILD.md) · [SPEC.md](https://github.com/fuzionix/muse-os/blob/75a2db232f9c111eaa60b4991f9b620d56e622d2/SPEC.md).
- Latest stable GitHub release metadata: [1.0.0](https://github.com/fuzionix/muse-os/releases/tag/1.0.0), `4e5027d8f0c186f173008d733d1f6b3e32abba4e`, no release assets listed. The reviewed default branch has only BUILD.md, SPEC.md, README.md and LICENSE, no actual application implementation files. MIT [license](https://github.com/fuzionix/muse-os/blob/75a2db232f9c111eaa60b4991f9b620d56e622d2/LICENSE), artwork may have separate rights. Upstream says it is unofficial and not affiliated with Meta. No screenshots/artwork, source templates or upstream instruction bodies are copied here.
- The upstream documentation proposes an owner-specific browser-based Muse Space built by phases, with virtual files, windows, previews, text editing, local system status and a restricted command-shaped UI. It calls for owner authorization and server-side scope checks. Runtime capabilities and security controls are not verified on this user's environment. It is **not** a real OS, shell, SSH client, host filesystem manager, or provisioned cloud storage product.

## Claim separation / 上流に確認できた設計と投稿者独自の主張

| Area | Upstream design or reference measurement | What remains unverified |
|---|---|---|
| Workspace | Reference runtime total ~149.98 GiB; proposed quota half, ~74.99 GiB | Any specific account's 75 GB cloud space, allocation, retention, durability or availability. GiB ≠ decimal GB. |
| Upload | Reference policy 256 MiB single-file limit, chunked upload/cancel, content checks | Actual platform upload limit, acceptance, quotas, malware controls or file retention |
| Desktop UI | Browser window shell, files, previews, editor, layout and live system figures when exposed | Real app running here, genuine host access/metrics, account-specific feature support |
| Terminal | Allowlisted preimplemented virtual operations; no shell or program execution | Actual access check, safe parser and boundary enforcement of any implementation |
| Crypto display | No corresponding confirmed upstream capability in reviewed documentation | Poster-specific display, market data provenance and any connection; no trading actions |
| Usage-limit notifications | No corresponding confirmed upstream capability in reviewed documentation | Poster-specific notifications, account-limit API, accuracy or notification permissions |

The referenced storage is a quota computation over one reference environment, **not free cloud storage entitlement**. A UI mock can display a number without proving actual capacity. Even the upstream reference's reported test results do not establish this user's current account capabilities. A separate dashboard could use explicit read-only, authorized sources later after provenance and privacy review; this workbench adds no integrations, no live monitoring, no crypto data or execution, and no notification scheduling.

## Independent read-only review / 今後の安全なUI検証案

1. **Scope and identity:** only use synthetic files/avatars and a disposable local/mock UI with independently authorized scope. Preserve existing UI/companion files, design tokens and project settings. Do not modify real memory/profile state. No upload, external service, cross-account request, shell execution or credential store access.
2. **Status fidelity:** every metric needs a measured source, units, capture time and unavailable fallback. Test mocked quota or missing data visibly as synthetic; never describe mock figures as actual cloud capacity. Separate runtime filesystem from account entitlements and API-credit counters.
3. **Privacy/security:** owner authentication and server-side checks must be independently verified before any actual read/write workflow. Reject host path escape, secrets/key-file types, unauthorized reads, executable upload, unsafe preview scripts, uncontrolled network access, and stale session or cross-account data. Do not mount host storage; do not provide SSH/shell or API-key entry. Existing source merely specifies policy; it is not verified security. Any cloud storage/transport, upload, sharing or logging needs separate approval, retention/delete/rollback review and actual egress test. Future write/delete tests must use a separately authorized disposable sandbox only.
4. **UI usability:** review original layout and rights-cleared icon/avatar assets; do not trace a third-party interface, reproduce brand/mascot or redistribute misleading identity. Actual desktop/mobile viewport, focus/keyboard, contrast, reduced motion, error/empty/loading, cancellation and accessibility checks. System metrics and terminal output must not leak personal names, paths, account IDs or credentials.
5. **Read-only boundary:** crypto display (if ever requested later) is solely separately verified informational data. No brokerage, wallet, exchange, financial transaction, investment order or trade execution. Notification data similarly requires separate explicit source authorization; never infer or invent a quota.

## 日本語まとめ

Muse OSはWebページのデスクトップ風ワークスペースを設計するための文書集です。本物のOS・SSH・任意シェル・任意実行機能ではありません。README・BUILD・SPECの固定SHA、MIT表記、安定release情報は確認しましたが、実装コードや配布バイナリはなく、実機稼働確認はしていません。

約75 GiBはリファレンス環境で測った約150 GiBのランタイム容量の半分という設計値です。「75 GBのクラウド容量がこのアカウントに付与される」ことは確認できません。256 MiBも1ファイルの参考上限であり現行の実制限ではありません。暗号資産表示・残枠通知は上流文書で根拠を確認できず、投稿者の独自拡張の可能性があります。投稿者とこの利用者を同一人物とみなしません。

既存の感情演出・任意記憶・衣装版管理の3件を維持し、別のUI参照としてのみ追加。将来のUI検証は合成データと読み取り専用の範囲で行い、実クラウド、APIキー、アップロード、個人データ、暗号資産取引、口座操作や外部連携をこの設計の採用条件にしません。本キット作成では何も接続・実行していません。

Machine-readable supplemental provenance: [`desktop.source.json`](../desktop.source.json).
