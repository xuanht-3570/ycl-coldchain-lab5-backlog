# 進捗報告書 — YCL ColdChain

**対象イテレーション:** `Sprint 1` · **期間（模擬）:** 2026/12/07 – 2026/12/18（稼働 10 日） · 報告日: 2026/12/18
数値は [GitHub Project](https://github.com/users/xuanht-3570/projects/1) の `Status`・`Sprint`・`Story Point`・`Estimate (h)`・`Spent time (h)` フィールドより、ストーリー単位で集計しています（タスクにも個別の Story Point・Estimate がありますが、二重計上を避けるため合計には含めません）。本スプリントは演習用の模擬データです。

## 概要

- 計画 42 SWP に対し期中 1 SWP を追加、**完了 30 SWP（70%）**。残 13 SWP は Sprint 2 へ持ち越し、うち 2 SWP はお客様のご回答待ちです。
- 直近マイルストーン（MF-01 入荷・検品・ロット作成の完了：2027/01/15）は維持できる見込みです。
- 配車計画・トラック運転時間規制（2024 年改正）対応のマイルストーン（2027/04/23）にリスクがあります。運転時間の計算方法に関するご質問 Q-L4-01 へのご回答を **2027/01/08 まで**にいただけますようお願いいたします。

## 1. ステータス

<!-- AUTO:sprint1-status-ja -->
| ステータス | 件数 | SWP合計 | 備考 | 見積（h） | 実績（h） | Issue |
|---|---|---|---|---|---|---|
| 完了 | 12 | 30 | 期中追加の E6-05 を含む。実績は見積比 8% 超過 | 210 | 227 | [#9](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/9) E0-01, [#10](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/10) E0-02, [#11](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/11) E0-03, [#12](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/12) E0-04, [#13](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/13) E0-05, [#15](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/15) E0-07, [#16](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/16) E0-08, [#18](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/18) E1-01, [#20](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/20) E1-03, [#22](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/22) E2-01, [#23](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/23) E2-02, [#62](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/62) E6-05 |
| レビュー中 | 1 | 5 | 権限マトリクスに沿った追加テストを対応中 | 35 | 36 | [#14](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/14) E0-06 |
| 対応中 | 3 | 6 | Sprint 2 へ持ち越し。E6-04 は地図サービス比較中 | 42 | 25 | [#21](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/21) E1-04, [#24](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/24) E2-03, [#61](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/61) E6-04 |
| ブロック（お客様回答待ち） | 2 | 2 | お客様ご回答待ち（R1、R3） | 14 | 5 | [#19](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/19) E1-02, [#60](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/60) E6-03 |
| **合計** | 18 | 43 | 13 SWP を Sprint 2 へ持ち越し | 301 | 293 | — |
<!-- /AUTO:sprint1-status-ja -->

### 見積と実績

<!-- AUTO:sprint1-effort-ja -->
| 対象 | 見積（h） | 実績（h） | 実績／見積 |
|---|---|---|---|
| 完了 12 件 | 210 | 227 | 108% |
<!-- /AUTO:sprint1-effort-ja -->

完了分は見積に対し 8% 超過しました。主因はイベント不変化の仕組み（レビュー指摘によるトリガー修正）とマスター版管理です。Sprint 2 でも同程度の超過が続く場合、以降の計画にバッファを追加します。

## 2. バーンダウン

![Burndown Sprint 1](progress/burndown-sprint-1.png)

<!-- AUTO:burndown-ja -->
| 日付 | スコープ（SWP） | 完了 | 残 | 理想線 |
|---|---|---|---|---|
| 07/12 | 42 | 0 | 42 | 42.0 |
| 08/12 | 42 | 3 | 39 | 37.3 |
| 09/12 | 43 | 5 | 38 | 32.7 |
| 10/12 | 43 | 8 | 35 | 28.0 |
| 11/12 | 43 | 12 | 31 | 23.3 |
| 14/12 | 43 | 15 | 28 | 18.7 |
| 15/12 | 43 | 22 | 21 | 14.0 |
| 16/12 | 43 | 25 | 18 | 9.3 |
| 17/12 | 43 | 29 | 14 | 4.7 |
| 18/12 | 43 | 30 | 13 | 0.0 |
<!-- /AUTO:burndown-ja -->

**計画との差異**
- **序盤（12/07–12/11）の立ち上がり遅れ:** 最初の 3 日間はリポジトリ・CI 構築とテストデータ作成のみ完了し、理想線を 5–8 SWP 上回りました。基盤（マイグレーション、イベント不変化）完了後は回復し、12/15 は 1 日で 7 SWP 完了しました。
- **スコープ追加 1 SWP（12/09）:** 運転時間規制の公式ソース再確認（E6-05）を追加しました。お客様へのご質問内容を正しくするための作業です。
- **未完了 13 SWP:** 権限制御（RLS）がレビュー中（追加テスト対応）、入荷予約・ホーム画面が対応中、地図サービス比較が対応中、2 件がお客様ご回答待ちです。
- **根本原因:** 初回スプリントで基盤作業をバックエンド担当 1 名に集中させ、能力（1 人 9 SWP/スプリント）を超えて計画したためです。Sprint 2 は実績ベロシティ 30 SWP を上限とし、持ち越し分を優先します。

## 3. 遅延リスク

| # | リスク | 対象 Issue | 影響するマイルストーン | 対応 | 担当・期限 |
|---|---|---|---|---|---|
| R1 | 連続運転後の休憩・2 日平均運転時間の計算方法が未確定。前提（P-A2/P-A3）と異なる場合、計算エンジンの手戻りが発生 | E6-03 → E6-07d, E6-07e, E6-08 | 配車・運転時間規制対応 2027/04/23 | 選択肢 2 案を添えて再度ご質問、2027/01/08 までのご回答を依頼 | BrSE・2026/12/22 |
| R2 | バックエンド 2 名体制のため、配車計画（89 SWP）が Sprint 6–10 に集中。1 スプリント遅延で UAT（2027/05）前の余裕がなくなる | E6-06a〜E6-09a | 配車・運転時間規制対応 2027/04/23、UAT 2027/05 | 案 A: Sprint 4 からバックエンド 1 名増員／案 B: フロントエンドが一部担当。定例会でご相談 | PL・2027/01/04 までに決定 |
| R3 | お客様 IdP 情報未受領のため、OIDC + MFA が未見積 | E1-02 | UAT 前のセキュリティ受入 | 暫定認証で開発継続、定例会で IdP 情報を依頼 | PL・2026/12/25 |
| R4 | 地図サービス事業者が未確定。クォータ・タイムアウト仕様がアダプタ（8 SWP）に影響 | E6-04 → E6-06b | 配車計画 Sprint 7（2027/03/01） | 2 社比較のうえ 2027/02/12 までにご選定いただけるよう提案 | BrSE・2027/01/15 |
| R5 | Sprint 2 が年末年始休暇と重なる（能力 6 SWP/人）一方、持ち越し 13 SWP + 新規 13 SWP | E0-06, E2-03, E1-04, E0-09 | MF-01 2027/01/15 | 計画外の作業を受けず、持ち越し分を優先 | PL・2026/12/21 計画会議 |
| R6 | 実績ベロシティ 30 SWP が Sprint 5 計画（34 SWP）を下回る。完了分の工数も見積比 8% 超過 | Sprint 5 の Issue | MF-02〜MF-04 2027/02/26 | Sprint 2 後にベロシティを再計測し、30 SWP 以下なら Sprint 5 を再計画 | PL・2027/01/01 |

## 4. お客様にご判断いただきたい事項

1. Q-L4-01 へのご回答（R1）— 2027/01/08 まで
2. OIDC + MFA 用 IdP 情報のご提供（R3）
3. 配車計画の体制強化案のご選択（R2）— UAT 前に 1 週間の余裕を確保する場合
