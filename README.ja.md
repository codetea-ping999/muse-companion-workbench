# Muse Companion Workbench

**創作キャラクターの感情演出、任意記憶、正本固定の着せ替え。**

[English](README.md) · [固定SHA・3パッケージ](docs/CATALOG.md) · [検証ゲート](docs/QA.md) · [同意・プライバシー・権利](docs/SECURITY.md)

`hosinosoraka` 公開の感情設計 v1.0、記憶設計 v2.0、着せ替え v0.1の3件を独立参照として整理。引用元作者と利用者本人を同一視しません。3件とも今回確認したツリーにリポジトリ全体のLICENSEを確認できず、上流文書や雛形の再配布・スキル実行は行いません。

補足UI参照：[Muse専用デスクトップUI・読み取り専用レビュー](docs/MUSE_DESKTOP.md)。既存3パッケージとCLIはそのまま維持。本物のOSやクラウド容量の保証ではありません。

```mermaid
flowchart LR
 A[本人が選ぶ] --> B[任意の創作感情演出]
 A --> C[任意記憶と保存期限]
 A --> D[固定素体・衣装版管理]
 B --> E[独立レビュー]
 C --> E
 D --> E
 E --> F[本人が停止・解除できる]
```

- **感情演出**：表情・声・言葉などの演出設計であり、AIが本当に感情を感じているとは証明できません。Irodori-TTSは今回確認した文書では実稼働・互換性未確認。実行前に声の権利・本人同意が必要です。
- **記憶**：永続保管の仕組みが別途必要。記録は明示承認、範囲、保存期限、出所、訂正と削除を本人が選択できることが条件です。実際の会話履歴、個人の記録、既存設定には触れません。
- **着せ替え**：固定素体から衣装・髪・小物を分け、完成版コーデを保存。画像の連続編集による劣化や素体変化を避ける設計候補です。権利確認済みの創作素材のみを将来検証対象にします。

Python 3.11以上、標準ライブラリのみ。読み取り専用で計画を出すだけです。

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py plan emotion
python3 workbench.py plan memory
python3 workbench.py plan wardrobe
python3 workbench.py plan all
python3 -m unittest discover -s tests -v
```

上流の文書・雛形・画像・音声・音楽を同梱、実行、生成、取得していません。公開情報の確認のみ。MITはこの独自カタログ・計画コード・文書のみです。上流文書の指示は実行承認ではありません。
