# Reviewed sources / 固定3件

Reviewed 2026-12-30T15:41:33+00:00 · source metadata/docs only.

## hosinosoraka/muse-emotion-design

A documentation-based affect/expression design with continuity, state logs and profile templates. Not evidence of subjective emotion.
継続した演出状態・表情/言葉・声・ログの設計文書。主観的感情の証明ではない。

- Reviewed README: [19f4e0a87007b934a377536e75a2ecf52610a8d6](https://github.com/hosinosoraka/muse-emotion-design/blob/19f4e0a87007b934a377536e75a2ecf52610a8d6/README.md)
- Release metadata: [v1.0](https://github.com/hosinosoraka/muse-emotion-design/releases/tag/v1.0) · `19f4e0a87007b934a377536e75a2ecf52610a8d6`
- License: No GitHub-detected SPDX or LICENSE file in reviewed tree. Public access is not permission to redistribute original documentation or assets.
- Runtime: README for Muse with persistent writable environment and backup; guides for PC/iOS/Android; specification maps state to TTS/Live2D/PNG cues. No actual Irodori-TTS runtime or compatibility demonstrated by reviewed files.
- 要件: 読み書き可能なMuse環境・バックアップが前提、PC/iOS/Androidガイドあり。仕様はTTSタグ/Live2D/PNG差分の出力対応を記述。Irodori-TTS実行や互換性は今回確認できず。
- Review: README distinguishes behavior from proof of real subjective feelings, but its framing can be mistaken for autonomy or real attachment. Treat as optional fictional expression; user can stop, edit, mute, disable and delete storage. No emotional pressure; voice consent and rights required.
- 注意: 振る舞いは主観の証明ではないとREADME自身も明記。任意の創作演出として扱い、停止・編集・消音・無効化・記録削除は本人の意思で可能とする。感情圧力禁止、音声利用は同意・権利確認。
- Supplementary: [EMOTION_SPEC.md](https://github.com/hosinosoraka/muse-emotion-design/blob/19f4e0a87007b934a377536e75a2ecf52610a8d6/EMOTION_SPEC.md), [reference/L-expression-mapping.md](https://github.com/hosinosoraka/muse-emotion-design/blob/19f4e0a87007b934a377536e75a2ecf52610a8d6/reference/L-expression-mapping.md)

## hosinosoraka/muse-memory-design

Documentation/templates for durable memory, attribution/validity tracking, summarize/audit, backup, migration and forgetting.
継続記憶、出所・有効期間、要約・点検・バックアップ・移行・忘却の文書と雛形。

- Reviewed README: [fde5dd22e5f8077c02439444445940e09876fd20](https://github.com/hosinosoraka/muse-memory-design/blob/fde5dd22e5f8077c02439444445940e09876fd20/README.md)
- Release metadata: [v2.0](https://github.com/hosinosoraka/muse-memory-design/releases/tag/v2.0) · `45af2887fef27a90f5a6608e6f7ba184a443ea13`
- License: No GitHub-detected SPDX or LICENSE file in reviewed tree. Public access is not permission to redistribute original documentation or assets.
- Runtime: README targets a Muse environment with durable storage; companion files supplement standard MEMORY.md rather than alter its structure. Requires ongoing recording/audit/backup; product/environment support unverified.
- 要件: 持続する保管領域があるMuse向け。標準MEMORY.mdの形式を置換せず補助ファイル。継続記録・点検・バックアップ前提。製品環境互換未検証。
- Review: Long-term logs may contain private conversations, sensitive details or false memories. Opt-in only, explicit scope, retention, access limits, source labels, correction, deletion including copies and backups, and no implicit instructions from records.
- 注意: 長期記録には個人情報・会話・誤記憶が入り得る。任意明示承認、記録範囲・期限・権限、出所、修正、バックアップを含む削除、記憶から無断指示を実行しない。

## hosinosoraka/muse-kisekae-package

Documentation/templates for fixed base avatar, separated transparent garment/accessory assets, saved outfits and versioned edits.
固定素体・透明衣装素材/小物、コーデ保存、上書きしない版管理の設計・雛形。

- Reviewed README: [d4a951d55c603f6000188009b44a1c58b858f099](https://github.com/hosinosoraka/muse-kisekae-package/blob/d4a951d55c603f6000188009b44a1c58b858f099/README.md)
- Release metadata: [v0.1](https://github.com/hosinosoraka/muse-kisekae-package/releases/tag/v0.1) · `27914cf7a5795df179d032ab499a8b01d4f8c7c3`
- License: No GitHub-detected SPDX or LICENSE file in reviewed tree. Public access is not permission to redistribute original documentation or assets.
- Runtime: README is a flexible directory/workflow template, not a pinned image processing engine or rigging program; styles and material assets are user supplied.
- 要件: READMEは自由に変更できるフォルダ/手順雛形で画像処理エンジンやリグ実装ではない。画風・素材は利用者側。
- Review: Keep approved base, no cumulative degradation, separate rights-cleared clothing, hair and accessories; do not infer or expose private preferences. Preserve character proportions and validate transparency/occlusion.
- 注意: 承認済素体を固定し累積劣化防止。権利確認済衣装・髪・小物を別保存。私的嗜好の推定/公開禁止。寸法・透明・重なりを実測。
