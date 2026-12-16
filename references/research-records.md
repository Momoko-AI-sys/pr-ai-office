# リサーチ記録・データ辞書
空テンプレートはtemplates/research/。列名は英語の固定キーで、本文は日本語可。未知はNA＋reason。架空の固定試験では外部アクセスをしたと記載しない。

| 記録 | 必須フィールド/意味 |
|---|---|
| plan.json | case_id, plan_version, source_version, period, entity_scope, cells（cell_id, entity, channel, required, mode, target, completion_rule）, approval条件 |
| search-log.csv | search_id, cell_id, searched_at, query_or_index, page_range, hit_count, excluded_count, reason, access_status |
| evidence.csv | evidence_id, event_id, publisher, entity_scope, channel, source_type, title, url, publication_date, event_date, accessed_at, access_status, locator, paraphrase, status_reason |
| events.csv | event_id, entity_scope, event_date, release_date, ai_relevance, stage, message, audience, audience_basis, visual, evidence_ids, inclusion_status, reason |
| coverage.csv | cell_id, state, method, unique_count, population_size, evidence_ids, search_ids, reason, forbidden_inference |
| metrics.csv | metric_id, event_id, evidence_id, metric_name, value, unit, numerator, denominator, population, measurement_period, observed_at, method, exclusions, validation_type, reason |
| media.csv | item_id, event_id, channel, owner, article_type, publication_date, url, observed_at, views, likes, comments, followers, evidence_id, duplication_group, reason |
| claims.csv | claim_id, claim_text, core, evidence_ids, scope, status, verification_note, auditor_review_id |
| proposals.csv | proposal_id, evidence_ids, self_evidence_ids, interpretation, hypothesis_or_fact, action, audience, channel, priority_reason, owner_candidate, timing, dependencies, kpi, measurement, baseline, target, risk |

複数IDはセミコロンで区切る。source_typeとaccess_statusはsource-verification.mdの分類に従う。媒体種別は企業公式、協業先、PR配信・転載、広告、独立編集記事、独立効果検証を区別。エンティティ名だけで親会社/地域/子会社を統合しない。

## 版・制御の記録
- plan/source/reportのID・版・ハッシュ・承認者ID・時刻・失効理由・検索時点を管理。版ごとにファイルを上書きせず保存。
- source承認依頼：監査記録、必須セル完了数/総数、欠損一覧、根拠台帳、原文確認状況、利用制約、対象版を提示。
- 監査記録：担当実行ID、対象版、検証した主張IDと原文箇所、判定、指摘、解消条件、日時。自己点検と独立監査を区別。
- 工数：実行時間、人間の実作業時間、承認待ち時間、差し戻し回数。各実行の製品、モデル、実行ID、プラン、クレジット前後差、入力/出力トークン（取得可能時）、計測範囲と他利用の有無。取得不能は未計測と記録し推計と分離。
- 新版の根拠承認で旧版を失効。報告書版を更新した場合は同一sourceでも全レビューを再実行。
