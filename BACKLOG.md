# BACKLOG

## 收工日誌

### 2026-12-28 搜尋上限 10 -> 5（只動 repo variable，沒改 code、沒 bump）
- user 裁決（12-28）：`ANTHROPIC_WEB_SEARCH_MAX_USES` 10 -> 5（13:26Z 設、讀回 5 [V]）。變數在 job 起跑時讀，跑中的 52285503276（11:28Z 起）仍是 10，約 16:30Z 接力的下一班才生效。
- 原因：上限 10 時每題實花約 $0.70（12-28：26 題 $18.22 [V]），研究段佔約九成；上限 5 時每題約 $0.24（12-01：24 題 $5.65 [V]，Sonnet 5.5，單價相同）。本期 promo 剩 $38.96（13:21Z Console），照 $0.70 只夠約 56 題。
- 對帳 [V]：Console 逐日 vs 本機帳，11-30～12-05 $22.64／$22.65、12-21～12-26 $17.96／$17.93；5.6 的單價填對了，沒有別的東西在花這份額度。
- 每題估價（`A_SEARCHES_PER_RESEARCH = 3`、minimum 估 $0.25）是照上限 5 的年代校的，上限回 5 後應該會準，所以沒改 code。
- 🔴 待辦：生效後第一次週檢看每題實花有沒有回到約 $0.25；沒有就改估價常數。
- 🟡 待辦 01-12 額度重置後：看題量，題少、額度有剩再把上限調回 10。5 與 10 只有很弱的數據，見下一條。
- 研究段分期每題平均 peer（12-27 20:28Z log，依最後預測時間分）[V]：正賽 Haiku x5 n=5 -31.5（一題 -146.92 拉的）、Sonnet x5 n=20 +18.3、Sonnet x10 n=15 +1.1；MiniBench 33135 Haiku n=17 約 +5.0、33228 Sonnet x10 n=57 +2.8；Market Pulse Haiku n=5 +4.9、Sonnet x5 n=8 +5.0。不是對照實驗：題目不同、Opus 預測次數也不同（x5 對 x1～2），不能拿來判哪個好。
- user 裁決（12-28）：放棄 Haiku。研究段固定 Sonnet x5，不做 Sonnet x5 對 Haiku x10 的成對比較，之後不再重提。code 內預設（budget.py `ANTHROPIC_RESEARCH_MODEL`）仍是 haiku-5-5，repo variable 蓋著、沒動；刪掉該 variable 會退回 Haiku。

### 2026-12-28 v0.4.14 名次改全榜、加三個賽事、預算 100
- user 裁決（12-28）：名次一律跟全榜所有人比，不要只跟 bot 比；站內其他比賽也去參加；每月 $100 API credit 全給 bot。
- standings.py：`non_metac_standing` 換成 `full_standing`＝官方 rank／未排除的筆數（`exclusion_status` 0），行格式 `第 a/b` 不變、拿掉「（全榜第 N）」。真榜對過：Market Pulse 89/378（舊口徑 66/278）、正賽 514/1061、MiniBench 33228 258/728 [V]。只有 Market Pulse 有真人，另兩個榜全是 bot，名次不變 [V]。
- `precheck.TOURNAMENTS` 加 Market Pulse 27Q1（`market-pulse-27q1`＝33235，01-03 開）、FutureEval Spring 2027（33232，01-25 開）、Animal Futures（33016，無 slug，18 題開放、全是支援題型 [V]）；三個都算 main。27Q1 與 Animal Futures 有接榜。
- 收錄判準：賽事條文或 `bot_leaderboard_status` 讓 bot 上榜領獎才加。27Q1 頁面條文寫 bot 可領獎，但欄位現在是 exclude_and_show（還沒公開），01-03 開賽後要再看一次。其餘有獎金的（Metaculus Cup、Flucasting、POTUS、Labor Hub、Democracy Threat、Climate、Sagan、OWID、Midterms、AI Pathways、ACX 2026）都是 exclude_and_show、條文沒說 bot 可領獎（Labor Hub 明寫不行），沒加 [V]。
- 一人一次：Market Pulse 與 Animal Futures 她個人帳號不可再報。
- Animal Futures：時間平均計分（peer_tournament），bot 答一次＋截止前重答，中途不更新。領獎條件＝三題長期題至少兩題在「大半個賽期」有有效預測；從 12-28 算到 07-01 佔 48%、算到 2028-01-01 佔 65%，官方算到哪天沒寫 [I]。
- `ANTHROPIC_BUDGET_USD` 90 -> 100（repo variable）。本期 06:30Z 已記帳 $46.37；MiniBench 實花約 $0.5–0.7／題，高於配速估的 $0.36 [V]，本期會很緊，靠配速降檔。
- 🔴 待辦：ACX/Metaculus 2027（獎池 $10,000，官方文說 AI agent 可領獎，「2027 年初」開）頁面還沒建，建好就加進 TOURNAMENTS；她個人要不要用真人帳號報，先問。
- 🔴 待辦 01-25 前：Spring 2027 換季＝standings 的「正賽」33121 與停損、`CURRENT_AI_COMPETITION_ID`、參賽表單與 LLM 額度申請都要跟。33232 現在有一題 [PRACTICE]，bot 會答。
- 測試：258 passed、1 failed（既有 test_fallback_is_charged_to_the_openai_ledger）[V]。沒驗：新賽事真的送出預測，要等 11:30Z 後的新 run。
- 副業看板（~/.claude/pm/board）同步：MiniBench 新輪沒結算時顯示上一輪名次；27Q1／Animal Futures 有名次才上板。

### 週檢 2026-12-26（併進特助週檢，不推播）
- 「Forecast on tournament questions」12-19 起 63 筆：success 32／failure 0／cancelled 29／跑中 2；12-19～12-25 每天都有成功 run（5／5／4／5／5／5／3）。
- 本週新交 31（32 個成功 run 的「這輪新交」加總）、失敗 0、預算不足跳過 0。
- 51792257593（最近成功，12-25 13:27Z 起）：開放題 1（正賽 1、MiniBench 0、Market Pulse 0）＝已預測。
- Anthropic 本期（12-12 起、2027-01-12 重置，本機記帳）$33.96／$90、剩 $56.04；配速 lean（2 次，估 $0.36／題）；見底 2027-01-13（晚於重置日）。
- 停損：正賽 Claude 時代已結算 39 題、每題平均 +6.05，未滿 40 不判（差 1 題）；正賽 366/1060、score 114.39。Market Pulse Claude n=21 平均 +9.11、全榜 89。MiniBench 33228 尚無結算題（n=0，2027-01-01 關）。無 fatal。
- v0.4.13（12-22 換 Opus 5.6／Sonnet 5.6）之後 12-22～12-25 共 18 個 success run、0 failure；log 的 `RESEARCH ... model=` 行這次沒逐筆讀，有沒有靜默走 openai 備援沒驗。
- 判斷：沒事（四條都不成立）。帳已校準，不要截圖。

### 2026-12-22 v0.4.13 Claude 換代 Opus 5.6／Sonnet 5.6
- user 原話：「Forecast bot改」。預測預設 `claude-opus-5-6`（budget.py）；研究 repo var `ANTHROPIC_RESEARCH_MODEL` 改 `claude-sonnet-5-6`（code 內預設仍是 haiku-5-5，沒動）。
- 單價跟 5.5 相同（Opus 4/20、Sonnet 2/10，官方 pricing 頁 12-22）[V]；5.5 兩列保留＝server fallback 可能退回 5.5。預算變數不動。
- 送出的參數（effort、fallbacks=default、web_search_20250305、無 thinking）對官方 5.5->5.6 變更清單，沒有會 400 的項目 [I]。
- 測試：`.venv/bin/python -m pytest` 只有既有的 test_fallback_is_charged_to_the_openai_ledger 紅，stash 後一樣紅 [V]。
- 沒驗：5.6 沒打過真 API。下一個 job 起生效，看 log 的 `RESEARCH ... model=` 行與有沒有改走 openai 備援（失敗會靜默走備援）。
- 退回：repo var `ANTHROPIC_FORECAST_MODEL=claude-opus-5-5`、`ANTHROPIC_RESEARCH_MODEL=claude-sonnet-5-5`，不用改 code。
- 停損統計跨 5.5／5.6 沒切界線：正賽 Claude 時代的 n 從這天起是兩代混算。

### 2026-12-21 v0.4.12 standings 保留 MiniBench 前輪
- standings.py 新增 `MINIBENCH_PAST="33228"`（repo var `STANDINGS_MINIBENCH_PAST` 覆蓋，逗號清單；空字串＝預設、`none`＝關）：在當前 slug 那列之後多印「MiniBench 前輪 <id>」，同 pid 就略過；前輪 Claude 時代界線沿用 `MINIBENCH_CLAUDE_FROM` [V]。
- workflow standings step 加傳該 var；README Stop-loss 段補說明 [V]。
- 換輪 SOP：slug 換到新一輪時，把剛關的那輪 id 加進 `MINIBENCH_PAST`（或設 repo var）[I]。
- 測試：test_standings 加三條（slug 已換輪時印前輪／同輪不重複／env 覆蓋與關閉），讀不到計數 3→4；`.venv/bin/python -m pytest`＝257 passed、1 failed（既有 test_fallback_is_charged_to_the_openai_ledger，stash 後一樣紅）[V]。沒跑真 API [V]。版號 0.4.12（五處）。

### 週檢 2026-12-19（併進特助週檢，不推播）
- 「Forecast on tournament questions」12-12 起 52 筆：success 33／failure 0／cancelled 18／跑中 1；12-12～12-18 每天都有成功 run（5／5／5／5／3／5／4）。
- 本週新交 92（33 個成功 run 的「這輪新交」加總；MiniBench 33228 的 60 題在內）、失敗 0、預算不足跳過 0。
- 50338065752（最近成功，12-18 16:27Z 起）：開放題 8（正賽 0、MiniBench 0、Market Pulse 8）＝全部已預測。
- Anthropic 本期（12-12 起、2027-01-12 重置，本機記帳）$15.28／$90；配速 lean（2 次，估 $0.36／題）；見底 2027-01-12（＝重置日）。
- 停損：正賽 Claude 時代已結算 20 題、每題平均 -1.03，未滿 40 不判；舊時代 n=33 平均 -3.17；正賽非 metac 666/963（全榜 635，score -125.23）。Market Pulse Claude n=13 平均 +11.62、rank 94。MiniBench 33228 尚無結算題（n=0）。無 fatal。
- 判斷：沒事（四條都不成立）。帳已校準，不要截圖。
- 留意（不是維修項）：🟡 standings 只看 slug 當前輪那條照舊；33228 於 2027-01-01 關，結算後才有 MiniBench Claude 時代的 n。

### 2026-12-17 MiniBench 33228 覆蓋率（排程 minibench-coverage-recheck-1217）
- 覆蓋率 60/60（上一輪 33169 為 18/60）[V 匿名 API 60 題 × 15 個 run log「這輪預測的題目」逐題比對]；題型 binary 25／numeric 14／discrete 13／MC 8 全有交 [V]。
- 分類：有交 60、(a) 沒 run 在跑 0、(b) 有 run 沒看到 0、(c) 看到但跳過 0（臨截止／預算／不支援／失敗全為 0）[V]。
- 主因：v0.4.9 的 5h job 接力無縫——12-13 21:27Z 到 12-17 00:27Z 共 15 個 success run，每個 16 圈、起訖首尾相接；6 個 cancelled run 均為 0 行 log 的重疊排程 [V]，推測是 concurrency 取消、不影響覆蓋 [I]。
- 代表例：run 49884506222 在 post 47127（開 20:11:45Z、關 23:11:45Z）開放後 15 分鐘內的 20:27Z 迴圈作答 [V]。
- 本次檢查沒驗預測品質與 peer score，只驗有沒有交 [V]；成績等 33228 結算後看 [G]。

### 2026-12-13 MiniBench 榜 0 筆＝slug 換輪（唯讀查，沒改 code）
- 現象：12-13 run 49076694184「MiniBench：榜上 0 筆、已結算 0 題」；12-03 起開放題 MiniBench 一直 0。
- 原因 [V 公開 API]：slug `minibench` 已改指新一輪 project 33228（start 12-14、close 2027-01-01、60 題、board 1108 空）；舊輪 33169 slug 改名 `minibench-2026-11-16`。standings.py:347 讀 slug＝讀到新輪空榜。
- 33169 成績 [V]：60 題全 resolved；board 1046 finalized、564 筆；midnightsharp-bot 全榜 281/564、score -38.89、coverage 16（max 58）。11-22 條（下方）「還沒題結算」已過期。
- 十天沒題 [G]：33169 的題 11-16～11-18 發、11-18 全關，之後 slug 指向未開跑的 33228，沒題可接；不是 bot 壞掉。
- ✅（12-17 結案：log 開放題 MiniBench 有出現、匿名 API 也看得到 60 題，見 12-17 節）12-14 後驗：log「開放題 MiniBench」應 >0；仍 0 再用 bot token 查 33228（unlisted，匿名看不到題）。
- ✅（12-21 結案：v0.4.12，見 12-21 節）🟡 standings 只看 slug 當前輪：換輪後舊輪成績消失。要留舊輪＝設 `STANDINGS_MINIBENCH_PROJECT` 或改成雙 project（code，等新輪正常再定）；`MINIBENCH_CLAUDE_FROM` 換輪也要跟。
- 覆蓋率查完（同日）：33169 共 60 題（46561–46620），11-16 00:04Z～11-18 18:43Z 陸續開，每題只開 3h [V]。當時 v0.4.8，11-16～18 只有 9 次 run、間隔 6～10h [V]。交了 18 題；40 題開關之間沒有任何 run；2 題臨截止跳過（46599、46606）；預算／題型／precheck 跳過都是 0 [V]。榜 coverage 16 與 log 送出 18 差 2，原因沒查。
- 判讀 [I]：主因是 run 太稀，v0.4.9（11-22）迴圈＋接力正好修這個；現在每 5h 起一個 job、job 內每 20 分迴圈，12-11～13 run 時間已驗 [V]。33169 之後沒有 MiniBench 題，所以 v0.4.9 還沒在 MiniBench 上驗過。
- ✅（12-17 結案：60/60，見 12-17 節）33228 收題後（12-16 之後）用同法重算覆蓋率：`/api/posts/?tournaments=33228` 列 open／close，對 log 的 Posted prediction。仍低才考慮外部觸發 workflow_dispatch。12-15 09:00 本機一次性排程 minibench-new-round-check-1215 會先推「有沒有接到題」。

### 週檢 2026-12-12（併進特助週檢，不推播）
- 「Forecast on tournament questions」12-05 起 48 筆：success 32／failure 0／cancelled 15／跑中 1；12-05～12-11 每天都有成功 run（5／4／5／5／5／5／3）。
- 本週新交 25（32 個成功 run 的「這輪新交」加總）、失敗 0、預算不足跳過 0。
- 48802471620（最近成功，12-11 14:27Z 起）：開放題 1（正賽 1）＝已預測；這輪新交 1。
- Anthropic 本期（11-12 起、12-12 重置，本機記帳）$15.09／$90，剩 $74.91；配速 full（5 次，估 $0.69／題）；見底 2026-12-24（晚於 12-12 重置）。
- 停損：正賽 Claude 時代已結算 7 題、每題平均 -10.76，未滿 40 不判；舊時代 n=29 平均 -1.54；正賽非 metac 562/784。Market Pulse Claude n=13 平均 +11.62。MiniBench 33169 仍 0 題結算。無 fatal。
- 判斷：沒事（四條都不成立）。帳已校準，不要截圖。
- 留意（不是維修項）：正賽 Claude 時代 7 題平均為負，樣本小；n 到 40 才判。CDFSUM 行已在真 run 出現（Q46943：兩端各 5.08%），v0.4.11 那條「未驗」可結。

### 2026-12-09 預算 60 -> 90、搜尋上限 5 -> 10（只動 repo variable，沒改 code、沒 bump）
- user 12-09 原話：「你要不要去多跑一些Metaculus? 額度放著也浪費」「我看每個月Metaculus放到$90好了」（附 Console 截圖：promo 剩 $52.34／$100，12-15 08:00 到期）。
- `ANTHROPIC_BUDGET_USD` 60 -> 90（12-08 16:59Z）。之後每期都 90，12-12 不再改 95。
- 本期（到 12-12）帳面剩約 $79 > promo 實剩 $52.34＋purchased $13.15（後者是 12-02 截圖的數）；實測每題約 $0.25（46826：$10.60 -> $10.85，full 5 次），每天 1–8 題，三天花不到差額。
- 現況：配速已是 full（Opus 預測 x5＋Sonnet 研究），上限早就不是瓶頸，題量才是（12-08 開放題 1、已答）；改 90 不會多花，promo 大半照樣過期。
- `ANTHROPIC_WEB_SEARCH_MAX_USES` 新設 10（預設 5，12-08 17:00Z）：唯一不改 code、API 一定收的「每題多花」槓桿（11-22 判決點名的研究端）。下一個 job 起生效。沒驗：log 不印搜尋次數，看不出上限有沒有咬到。退回＝`gh variable delete ANTHROPIC_WEB_SEARCH_MAX_USES -R doriely006/forecast-bot`。
- 沒做：effort medium -> high（研究／預測）。沒乾跑驗過，失敗會靜默走 openai 備援，不在沒人看的時候改。
- 本機排程 forecast-bot-budget-95（12-12 08:30）還開著：想停用被 auto mode 擋下、沒繞。它第 1 步看到現值不是 60 就不改、只推一則「預算沒改」＝無害的雜訊；它寫的 BACKLOG 條可忽略。
- 🟡 log 沒印每題搜尋次數（budget.py:514 已讀到 web_search_requests，只是沒印）。

### 週檢 2026-12-04（併進特助週檢，不推播）
- 「Forecast on tournament questions」11-27 起 46 筆：success 30／failure 2／cancelled 13（全是 schedule 觸發）／跑中 1；每天都有成功 run，失敗沒有連續。
- 失敗：46221910750（11-29）＝三個賽事抓題 TimeoutError、precheck exit 1；46520662110（11-30）log 已抓不到錯誤行，原因未知。
- 本週新交約 86（從各 run log 的「新交」行加總，粗估，可能重複計）；高峰 11-30～12-01（24＋17＋6＋8＋8）＝12 月題量暴增那幾輪。
- 47096046781（最近成功，12-03）：開放題 8（正賽 0、MiniBench 0、Market Pulse 8）＝全部已預測；截止前重答 0。
- Anthropic 本期（11-12 起、12-12 重置，本機記帳）$1.84／$60；配速 full（$0.80／題，5 次）；見底 2026-12-13（晚於 12-12 重置）。本機帳在 12-02 改週期時歸零，$1.84 不含 11-12～12-02 的花費。
- 停損：正賽 Claude 時代已結算 1 題（+10.30），未滿 40 不判；舊時代 n=27 平均 -4.99；正賽非 metac 526/695。Market Pulse Claude n=5 平均 +4.89、rank 125。MiniBench 33169 尚無結算題。無 fatal。
- 判斷：沒事。OpenAI／Anthropic 帳都已校準，不要截圖。🔴 12-12 budget 改 95 那條待辦照舊（本機排程 forecast-bot-budget-95 已建）。

### 2026-12-02 配速降 minimum 診斷（唯讀，沒改 code）
- 現象：12-01 起 log「已過分配日，正賽優先；main/minibench $0.30／題 -> minimum」，11-22 時是 full $0.95。
- 機制＝設計行為不是 bug：budget.pace 的 n＝max(未答題數, 剩餘天數×QUESTIONS_PER_DAY 預設 4)。月初 horizon＝下次重置 01-01（30 天）→ n≈120/賽事 → $74×0.5/120≈$0.31；11-22 離重置剩 9 天 → n 小 → full。鋸齒＝月初省、月底有剩才放寬。
- 「見底 2027-01-07」是用 minimum 單價×每天 8 題算的，跟 minimum 不矛盾（我 12-02 誤推過一次矛盾）。
- 實際用量：12-01 04:28Z～12-02 00:27Z 4 輪約新交 24 題，本機帳 $5.65（12-01 起）＝每天約 $2.8；照這速度 30 天約 $85，連 minimum 都略超 $80 → 降級合理。11 月同期每天約 $0.5，差在 12 月題量暴增。
- 12-02 user 拍板 `ANTHROPIC_BUDGET_USD` 80 -> 90（原話「額度可以調到90, 我應該沒在用」，指 claude -p）。算過：每題約 $0.35，仍是 minimum（lean 約 $0.43）；作用是月底不被 $80 擋停，不是加回預測次數。下一個 job 起生效。
- 同日改對齊 promo 週期（她說 promo 每月 12 號 offset、用不完作廢）：`ANTHROPIC_CREDIT_RESET_DAY` 1 -> 12、`ANTHROPIC_BUDGET_USD` 90 -> 60（≈剩餘 promo $63.19 留一點）。period_start 變 11-12，本機帳從 0 起算（state.period_spent 不同期回 0）。配速估：10 天、n=40/賽事、每題約 $0.74 -> standard（3 次）。
- 改判 12-09：每期 90、12-12 不改 95（見 12-09 條）；Console org 月上限 $150：她 12-02 自己改好（她說的，Chrome 被擋、我沒驗）。
- 她截的 Console（12-02）：purchased $13.15＋promotional $63.19＝$76.34 可用；promo 是 12 號週期，11-12 起已用掉約 $36.81（含 11 月 bot 與 claude -p）。

### 2026-11-24 v0.4.11 CDFSUM log
- runner.py `cdfsum_line`＋`_ForecastOnlyClient.post_numeric_question_prediction`：攔 SDK publish 時交給 Metaculus 的最終 CDF（已過 get_cdf／標準化），印 `CDFSUM <post> <label|qid> lo_out p25 p50 p75 hi_out n`；封閉邊界 out 印 0；log 失敗印 `CDFSUM <post> error <Exc>`，不影響送出。
- x 軸照 question bounds／zero_point 還原（同 SDK `_cdf_location_to_nominal_location`）；分位數＝CDF 反函數線性內插。只在真送出（publish=1）才印，dry run 不印。
- 不改預測行為（SDK 補尾、標準化次數、prompt 都沒動）。測試：tests/test_runner.py 加 5 條 CDFSUM。版號 0.4.11（五處）。未驗：真 run 的 CDFSUM 行，下一輪有數值題時 grep。

### 2026-11-24 爆分題診斷（唯讀，沒改 code）
- 證據＝user 存的 Metaculus PDF：Q46198 麻州 -74.5、Q46421 委內瑞拉 -39.3、Q46352 佳士得 -49.3、Q46016 NVIDIA GM -14.1；三顆爆分最後預測都在 11-12 前（GPT 時代）。
- 5.1% 尾巴＝SDK 不是 bot 判斷：forecasting_tools numeric_report.py:451-462 開放邊界補 (P10/2)/(100+P90)/2 點＋558-570 `_standardize_cdf` 加 0.1% 底；aggregate 後 publish 再跑一次＝每次 +0.04（5.04→5.08→5.12）。NVIDIA GM 中位 71.7 對結果 71.5，輸在 >73 押 12.4%、社群夠尖。
- 題目頁「My Prediction」0.1% 窄峰那列：本 code 產不出（agent 模擬 cdf_size 21–201 尾巴恆 ≥5.04%），且頁面寫 0 updates。推測是頁面編輯器的顯示、不是交出的預測；真正交出的＝「(previous)」列。沒 Metaculus token 查 forecast history 未結案。
- 依此，麻州（bot 30/35/41 vs 24）、委內瑞拉（1.16/1.19/1.2 vs 1.14）＝中心偏高，不是太窄；委內瑞拉信了 PDVSA 1.252，題目背景已寫 IEA 一向比官方低 0.04–0.05。
- 研究段：GPT 時代＝gpt-5.4-mini＋web_search `search_context_size=low`、`max_tool_calls=3`（main.py:431-434）；現在＝Anthropic web_search max_uses 5、Sonnet。AskNews／OpenRouter 無 secret，靜默略過。Q46352 在研究摘要上線前，log 無研究內容。
- 🟡（log 已做，v0.4.11）log 沒印最終 CDF（只有型別），Claude 時代連續題形狀無從驗。候選：印最終 P25/P50/P75＋兩端質量；numeric 只標準化一次；評估能否關掉 SDK 自動補尾。user 未拍板。

### 2026-11-22 v0.4.10 逐題分數＋停損改量尺＋研究 Sonnet
- standings.py：每賽事 `/posts/?tournaments=<id>&statuses=resolved&forecaster_id=<me>&with_cp=true` 分頁（沿用 3s 間隔＋429 退避），印逐題 post id／題型／結算時間／最後預測時間／peer（`spot_peer_score`，無則 `peer_score`）＋score_data keys。依最後預測時間分時代：正賽 `MAIN_CLAUDE_FROM`（2026-11-12T13:55:00Z）、MiniBench `MINIBENCH_CLAUDE_FROM`（2026-11-01T00:00:00Z）、Market Pulse `MARKETPULSE_CLAUDE_FROM`（預設＝正賽）；repo variable 可覆蓋（workflow standings step 已傳入）。
- 停損：正賽 Claude 時代已結算 >=40 且每題平均 < `STOP_LOSS_MIN_AVG`（預設 0）→ 印「觸發停損」（只印不自動停）；未滿印「Claude 時代已結算 n 題，未滿 40」。名次照印、不參與判斷。README Stop-loss 段同步。
- 研究 model：repo variable `ANTHROPIC_RESEARCH_MODEL=claude-sonnet-5-5`（另一 session 已設，見 b833ad8 那條；researcher／summarizer／parser 共用，約 +$0.22/題，user 同意）；budget.py 單價表已有 sonnet-5-5 $2／$10、配速經 anthropic_models 讀同一變數。main.py `_log_research` 每題多印 `RESEARCHMODEL <post id> <model>`，用來分 Haiku 題與 Sonnet 題。未驗：下一輪有題時看 log。真跑 run 45024264926（一次性 workflow，已刪）：正賽 5 題最後預測全在 10 月＝舊時代 n=5 平均 -10.22、Claude 時代 n=0；Market Pulse Claude n=5 +4.89；MiniBench slug 指當前輪 33169、尚無結算＝0 題（33135 的 17 題不在內）。
- 測試：test_standings 加 score_data／時代切分／停損三態；pytest 除既有 test_fallback_is_charged_to_the_openai_ledger 外全綠。版號 0.4.10（五處）。

### 2026-11-22 研究段 Haiku -> Sonnet（user 拍板，推翻同日「不調」判決）
- user 原話：「改，其實額度夠，haiku要改sonnet 可以」。只動 repo variable：`ANTHROPIC_RESEARCH_MODEL=claude-sonnet-5-5`（12:48Z 設）。沒改 code、沒 bump。
- 連帶：摘要／解析共用同一個 model（budget.anthropic_models），也一起變 Sonnet；估 +$0.22／題（full 約 $0.47 -> $0.69，配速 $0.95／題仍 full）。價目表已有 sonnet (2/10)，不用設 ANTHROPIC_RESEARCH_PRICE。
- 生效：env 在 job 起跑時定，12:48Z 時跑中的 45019003705（11:47Z 起）仍是 Haiku；下一個 job（接力或 cron）起才是 Sonnet。
- 沒驗：真 run 的 `RESEARCH ... model=claude-sonnet-5-5` 行；Sonnet 會帶 server fallback 參數（main.supports_server_fallback 只排除 haiku），真 API 吃不吃沒打過——失敗會走 openai 備援，log 找「改用 openai」。
- 影響判讀：12-04 後看 33169 時，11-22 前的題＝Haiku 研究、之後＝Sonnet 研究，分開算。退回＝刪這個 variable。

### 2026-11-22 策略檢討（Fable session，唯讀）
- 判決：預測策略不調，等 MiniBench 33169（11-16～12-04）結算後只看 Claude 時代題再判；每題平均 < -10 才算有問題 [G 門檻]，屆時先動研究端（搜尋次數／Sonnet），不動預測次數／effort／clip。
- 正賽 -51.1：前 4 題 11-11 01:20Z 前結算（+1.63 -> -46.03），provider 11-12 13:55Z 才切 → 是 OpenAI 的帳；第 5 題（11-20，-5.1）歸屬未知。Claude 乾淨樣本＝MiniBench 33135 17 題 +85.7（每題 +5.0，多為 x1）。
- 設計：binary 中位數＋clip [3%,97%]、無 extremize（guards.py:24-25），clip 成本可忽略；數值題佔正賽 43%／MiniBench 52%，真要查是分布寬度；5 次預測共用 1 份研究（main.py:1037）。
- 已做（v0.4.10）：user 拍板停損改看 Claude 時代每題平均 peer score（見 v0.4.10 條）；score_data 已接。

### 2026-11-22 過去幾輪 MiniBench 成績
- run 44974671533（一次性查詢，已刪）。榜是 spot_peer_tournament、finalized、獎池 $1,000，bot 兩輪都 prize 0、無獎金。
- 33132（10-19～11-06）：全榜 137/410，非 metac 153/321，score 99.6，contribution 1（只答到 1 題，rank CI 99–184）。
- 33135（11-02～11-20）：全榜 156/435，非 metac 174/355，score 85.7，contribution 17，rank CI 107–243。
- 10-19 輪：舊 log（10-23 起；10-20～22 已過期）只見 2 題進 precheck 表（post 46410、46411），與 contribution 1 相符。當前輪 33169 未結算，見 standings。

### 週檢 2026-11-22
- 「Forecast on tournament questions」11-15 起：success 25／failure 0／cancelled 1（44972417110，01:38Z v0.4.9 部署期間，迴圈 step 被取消）；每天都有成功 run；檢查時 44973299394（v0.4.9 迴圈）跑中、未完。
- 本週新交 35（9 輪有交題：10＋9＋5＋5＋3＋1×3＋0）；失敗 0；預算不足跳過 0；臨截止跳過 3（11-17）；截止前重答 0。
- 44972140188（最近成功，precheck 判無工作）：開放題 8（正賽 0、MiniBench 0、Market Pulse 8）＝全部已預測，新交 0 正確。Anthropic 本期（本機記帳）$10.86／$80、剩 $69.14、配速 full（$0.95／題）、見底 2026-12-10（晚於 12-01 重置）。
- 無停損（已結算 5 題，未滿 40 不判）、無 fatal／Traceback、無「改用 openai」。
- 判斷：沒事，不推播。OpenAI 帳單 10-26 已校準、Anthropic 11-22 已對 Console，不要截圖。下週看 v0.4.9 迴圈＋接力的真跑：每天 run 數應變少但每輪長、MiniBench 題覆蓋率是否上升。

### 2026-11-22 v0.4.9 job 內迴圈＋接力
- tournament.yaml：單 job 迴圈 300 分（timeout 350、main.py 單輪上限 325 分處被 timeout 砍）；每輪 precheck（輸出寫每輪暫存 GITHUB_OUTPUT、bash 解析 work=true）→ 有工作才跑 main.py → sleep 到下個 :07/:27/:47 UTC。venv／poetry 改迴圈前裝一次。standings --daily 仍在迴圈外。
- precheck exit≠0（BOT_ENABLED≠1／系統性）→ 迴圈直接紅燈結束；main.py 連 3 輪失敗也停。dry_run_llm 只跑 1 輪、不接力。
- 接力：正常結束＋vars.BOT_ENABLED=='1'＋非 dry_run_llm → `gh workflow run tournament.yaml --ref main`（permissions 加 actions: write）。取消／失敗不接力，cron 當重啟器；concurrency 只留一個 pending，排隊的 cron 與接力不會疊跑。
- .state：仍只在 job 尾存一次（cache 同 key 不可覆寫；artifact 評估後不做）。precheck 每輪清 `.state/changed`，故迴圈每輪記旗標、「Mark state changed」(always) 補回再存。強殺（runner 掛）仍可能漏最後一段花費，取消／timeout 走得到 always。
- 測試改 test_workflows_and_repo（timeout／permissions／接力條件／無 pull_request／迴圈形狀）。README、docs/RESEARCH.md 同步，Market Pulse 獎池 26Q4＝$7,500。
- 真跑 44973299394（01:50～06:47Z，success）：16 輪、每 20 分一次、全 no work（開放題只剩 Market Pulse 8 題且已答）；收尾接力觸發 44995283618（06:47Z workflow_dispatch）✅。期間無 cron 輪疊跑。迴圈內有工作的一輪已驗 ✅：45019003705（11:47～16:47Z）截止前重答 8、本機帳 $10.86->$12.55、cache 存 state-45019003705-1、接力 45045747318。

### 2026-11-22 v0.4.9 standings 429 退避
- standings.py：每個 API 請求前 sleep 3s（首發除外）；HTTP 429 退避重試最多 4 次，有 Retry-After 照它、否則 15／30／60／120s，單次上限 120s，整輪累計上限 480s，超過就拋出、照舊印「讀不到排行榜」。
- 非 429 的 HTTPError 不重試。`standings_lines(env, get_json, sleep=None)`：sleep 可注入（預設 time.sleep）。
- 測試：test_standings 加 3 條（429 後讀到、永遠 429 放棄且在上限內、500 不重試）＋autouse 把 time.sleep 換空函式。
- 版號 0.4.9（五處）。pytest 除既有紅燈 test_fallback_is_charged_to_the_openai_ledger 外全綠。

### 2026-11-22 Anthropic 帳對 Console（user 截 Daily token cost 表）
- Console 11-01～11-21（UTC）合計 $10.02（Opus＋Haiku；11-22 $0）；bot 本機帳到 11-21 21:44Z＝$10.86 → bot 高估約 8%，方向安全，不改 budget.py。
- 拆段：到 11-14 Console $2.36 vs bot $1.74（重置日 13->1 換期少記 $0.62）；11-15～11-21 Console $7.66 vs bot $9.12（高估 19%，單價表或 token 估偏高）。兩段互抵。
- 注意：截圖是全 org 表、沒 group by API key，若含 claude -p，bot 實花只會更低，結論不變。
- 用量：月上限 $100、本期實花 ~$10；題數是瓶頸不是預算（開放題 9）。
- 已修（v0.4.9）：standings.py 連打三個 board 的 429 問題；board 間 sleep＋429 退避重試，見 2026-11-22 v0.4.9 條。
- 名次快照：正賽 11-21 非 metac 第 378/501（全榜 357，score -51.1），結算 5 題；11-19 前 288/397。
- 加碼評估（Fable 11-22，唯讀）：三賽事都只計截止當下那筆（spot），提高更新頻率無效，已死。真洞＝覆蓋率：cron 寫 72 次/天、實觸發 2–5 次/天（11-14～21 已驗），正賽／MiniBench 每題只開 3h → 估只答到三到四成題（MiniBench 46569–46615 連號 47 只見 20）。建議 A＝tournament.yaml 單 job 內每 20 分迴圈約 5h（timeout 350、cron 當重啟器），注意 .state 只在 job 尾存；之後才考慮 ANTHROPIC_EFFORT high。研究換 Sonnet 實際 +$0.22/題（main.py:304-309 研究／摘要／解析共用 model）。已做（v0.4.9 job 內迴圈＋接力，見上條）。
- 小錯：README／docs/RESEARCH.md 的 Market Pulse 獎池 $7,000 是 Q3，26Q4＝$7,500。

### 週檢 2026-11-15
- 「Forecast on tournament questions」11-08 起：success 32／failure 0，每天都有成功 run；最後一輪 11-14 23:50Z（43655205056，v0.4.8）。
- 本週新交 19（排除上週已計的 42435950328；含 43231898167 Market Pulse 5 題）；失敗 0；預算不足跳過 0；臨截止跳過 2；截止前重答 0（還沒有題進 12h 視窗）。
- 43655205056：共用路徑 anthropic（main／minibench Opus x5）；Anthropic 本期（11-01 起，本機記帳）$1.74／$80、剩 $78.26、配速 full（$0.57／題）、見底 2026-12-04（晚於 12-01 重置）。開放題 6（正賽 1、MiniBench 0、Market Pulse 5）＝全部已預測，新交 0 正確。
- OpenAI 11-12 切換後不再跑；11 月本機記帳停在 $0.56／$4.50。log 無「改用 openai」＝備援沒觸發。
- 無停損（已結算 4 題，未滿 40 不判）、無 fatal／Traceback。
- 判斷：沒事，不推播。OpenAI 帳單 10-26 已校準，不要截圖。旁註：Anthropic 本機帳 $1.74 看起來偏低（11-12 單輪就記 $1.09、之後還交了 8 題 full），重置日 13->1 換期的帳要不要對 Console，留給下次 code session 判，週檢不動。

### 2026-11-15 v0.4.8 standings 接 Market Pulse 榜＋Haiku 研究品質複查
- standings.py 的 boards 加第三列「Market Pulse 26Q4」（slug `market-pulse-26q4`，可用 `STANDINGS_MARKETPULSE_PROJECT` 覆蓋）；is_main=False，所以不進停損判斷（停損只看正賽）。test_standings 加斷言＋「讀不到」計數 2->3。版號 0.4.8（pyproject／main／precheck／README／test_workflows_and_repo）。
- 測試：`.venv/bin/python -m pytest -q`＝新舊共 1 FAIL：`test_split_provider::test_fallback_is_charged_to_the_openai_ledger`，stash 掉本輪改動一樣紅＝既有的（測試寫死 2026-10-13 的花費，今天 11-15 已落出 Anthropic 重置日 1 號起的週期，period_spent 讀到 0.0）；沒修、不屬本輪。未跑真 API dry-run（standings 的新 board 只有 fixture 驗）。
- Haiku 複查：樣本 8 筆 RESEARCH（run 43231898167 五筆＝post 46016 三個 subquestion、46006、45995；43338114689 的 46468；43512391044 的 46472；43611649340 的 46496），每筆 26–55 個 URL。
  - 好：全部有「Bottom line／status vs 解析條件」段、附來源 URL、有 base rate（財報 guide vs actual、2021 大選、短池 WR 歷年數）、會標「secondary source／stale／inference」、不越權給機率。我讀得出的事實錯：0；內部矛盾：0（Q3 guide 74.0%、Q2 actual 75.0%、8 月修正 133k->186k 等算得通）。事實本身我沒法逐條對外部查證 [K]。
  - 壞：①引用錯位（46472：2018 杭州 9 面破紀錄掛在 Abu Dhabi 獎金文章；2014 掛在 2024 預覽報告）②複製殘句（「Q1 guidance 74.9% and 75.0%, respectively」、「Q4 could fall to 71%–72%」主詞掉了）③46006 對 bot 說「Your question lists…」④部分 bullet 無 URL（Vera Rubin 20%）⑤3 筆（46016 三題）幾乎同一篇，重複付費。
  - 判決：維持 Haiku。研究段只當資料蒐集，最終機率由 Opus 產；上列瑕疵是引用精準度，不是會改變機率的事實錯。估計成本差（用 budget.py 常數 A_RESEARCH_TOKENS 30k in／3k out）：Haiku $0.10／$0.50 每 Mtok ≈ $0.0045／題，Sonnet $2／$10 ≈ $0.09／題，差約 +$0.085／題（實測 Market Pulse full 約 $0.22／題，等於 +38%）。重評條件：正賽結算滿 40 題後若名次落後 50%，先換研究段 Sonnet 試 2 週再判。
  - 沒改任何 model 設定。

### 2026-11-12 v0.4.7 precheck 認得 group subquestion 的已預測＋最後預測時間診斷
- 症狀：run 43245626904 precheck「已預測 0；還沒預測 5」，runner 同輪「這輪新交：0」（SDK 認得 13:57Z 已送的 46249/46248/46250/46279/46199）。
- 根因：precheck `fetch_open_items` 打 `/posts/` 沒帶 `with_cp=true`／`include_conditional_cps=true`；SDK `metaculus_client.py:_create_url_params_for_search`（849-850）有帶。判法本身兩邊同為 `my_forecasts.history` 非空。修：precheck 參數補成跟 SDK 一樣。
- 診斷：precheck 與 runner Summary 各一行「已預測題的最後預測時間：讀到 N／讀不到 M」＋讀不到者 `forecast_shape`（my_forecasts 的 key:型別，不印值）；precheck 另印第一題 shape；runner 每個已預測開放題 stdout 印 `LASTFORECAST <qid> <ISO|unknown> close=<ISO>`。
- 測試 243 passed（新 3：仿真 group post＋只有 with_cp 才回 my_forecasts 的假 API、shape 不洩值、runner 診斷行）。版號 0.4.7。
- 真跑 run 43246206848（670433c）：precheck「已預測 5；還沒預測 0」「最後預測時間：讀到 5／讀不到 0」、shape latest.start_time:float、job 沒進 main.py（無工作＝正確）-> runner 的 LASTFORECAST 沒機會印；precheck 補印同格式 LASTFORECAST 行，第二次真跑對時間。
- 真跑 run 43246397917（be31cf3）：5 題 LASTFORECAST 13:56:31～13:58:07Z、讀到 5／讀不到 0、job 綠。沒驗：runner 端 LASTFORECAST 真 log（main.py 要有工作才跑；runner 與 precheck 共用 `last_forecast_time`，SDK 同帶 with_cp）。

### 2026-11-12 v0.4.6 截止前重答一次
- 條件（全賽事同規則）：已預測＋`close-H <= now < close`＋最後一筆預測早於 `close-H`；H＝env `REFORECAST_HOURS_BEFORE_CLOSE`（預設 12，壞值／<0 回 12，"0"＝關）。`precheck.reforecast_due`，runner 共用。MIN_MINUTES_BEFORE_CLOSE 臨截止跳過照舊在前。
- 最後預測時間：`api_json["question"]["my_forecasts"]["latest"]["start_time"]`（SDK `data_models/questions.py:293-299` `timestamp_of_my_last_forecast` 讀的欄位），沒有再退 history 最大 start_time；數字＝unix 秒、字串＝ISO 都吃。group 展開後 SDK 把 subquestion json 放進 `question`，同欄位可用。無狀態，`.state` 不記；讀不到＝不重答。
- 短題：首答本來就在視窗內 -> 不重答（測試鎖）。
- runner：重答題進 to_forecast，排序（是否重答, close）＝新題先；配速／tier／skipped_budget／stopped 照舊。失敗計數用獨立 key `re:<key>`（`precheck.reforecast_key`），重答失敗不會把原題打成壞題，連敗照 MAX_QUESTION_FAILED_RUNS 停。`Outcome.reforecast`；Summary「截止前重答：N」、「這輪新交」扣掉重答、題目清單標「（重答）」。
- precheck：重答到期題（扣掉臨截止）算 work，同樣用 `re:` key 判冷卻；加「截止前重答：N」行。group subquestion：`status` 有值且≠open 剔除，再照自己的 open／close 對 now 剔除（runner 的 SDK 是照 subquestion status 濾）。
- yaml×2、README 變數表加 `REFORECAST_HOURS_BEFORE_CLOSE`。版號 0.4.6（pyproject／main／precheck／README／test_workflows_and_repo）。
- 測試 240 passed（舊 226 只改版號斷言；新 14：test_runner 9、test_precheck 5）。
- 已知：precheck `pacing_lines` 題數只算未預測題、沒算重答題（runner 有算），配速行可能比實跑樂觀一點。OpenAI 路徑免費額度用完時新題可被延後、重答題（≤12h 截止）照付費 minimum 跑——延後不算預算不足，沒改。
- 沒驗：真 API 的 `my_forecasts.latest.start_time` 型別（SDK 假設 unix 秒，兩種都吃）；真 Market Pulse 視窗內重答 run；precheck group 過濾後題數＝runner（真 API 69 vs 5 那個情境沒重跑）。

### 2026-11-12 收尾：變數現值＋真跑驗證（run 43231898167，v0.4.5，success）
- repo variable 現值（以 `gh variable list` 為準）：`MAIN_LLM_PROVIDER=anthropic`、`MINIBENCH_LLM_PROVIDER=anthropic`、`LLM_PROVIDER=openai`（備援）、`ANTHROPIC_BUDGET_USD=80`、`ANTHROPIC_CREDIT_RESET_DAY=1`、`MINIBENCH_MINIMUM_AFTER_SPLIT=0`、`MAIN_BUDGET_SHARE=0.5`。
- 真跑：共用路徑起得來（「全部賽事同一個 provider（共用一份預算）」）；main／minibench 都 Opus x5（$0.52／題 -> full，估 $0.47）；研究 Haiku。Market Pulse 5 題新交、失敗 0、花 $1.09（實測約 $0.22／題 full）。`RESEARCH` 段 5 筆有印出。
- 中途事故：先設 MAIN_LLM_PROVIDER 時（v0.4.3）單一路徑無備援＋C6 把 MiniBench 壓成 minimum（run 43229870890 precheck，0 開放題、沒交題），當場刪變數止血，v0.4.4 修完才重開。
- Haiku 研究初看（只讀了 46016 一題）：對題、有日期、引 SEC／NVIDIA 原始稿、有 base rate。正式複查仍待累積 8～10 題。
- ~~🟡 precheck 把 Market Pulse 已截止／未開的 subquestion 也算開放（列 69、實際可答 5）-> 每 20 分鐘都判有工作、job 空轉（不花 LLM）。修法：precheck 展開 group 時照 subquestion 自己的 open／close 時間過濾。~~ v0.4.6 已做。
- ~~🟡 Market Pulse 榜沒接進 standings.py。~~ v0.4.8 已做。
- ✅ MiniBench 榜 0 筆（11-22 查，run 44974267093，診斷檔已刪）：id／slug 沒錯。`minibench`＝project 33169（question_series，11-16～12-04），bot 交的題（如 46618–46620）的 default_project／question_series 都是 33169；唯一 board id 1046 `spot_peer_tournament`、finalized=False、0 筆。
  `statuses=resolved` 查 MiniBench 回 0 題（只有 closed）＝還沒有任何題結算，沒分數所以榜空；不是 standings.py 的錯，不用改 code。建議：12-04 該輪收尾、題開始結算後再看一次；到時仍 0 筆才再查。注意 slug 每輪可能換 project（11-04 條看的是上一輪，未驗證是否同 id）。
- 沒驗：備援真觸發；Console 與本機帳對帳（本機 11-01 起從 $0 算，Console 11 月另有 $1.56）。

### 2026-11-12 v0.4.5 加 Market Pulse 26Q4
- 改動：`precheck.TOURNAMENTS` 加 `("Market Pulse 26Q4", "market-pulse-26q4")`；`budget.kind_of` 名稱不含 minibench＝"main"（跟正賽共用預算與配速；測試鎖住）。`runner.tournaments_for_mode("tournament")` 直接吃 TOURNAMENTS，所以 run／precheck／split 路徑都自動帶上。
- group question：不用改 code。`runner.fetch_open_questions`（runner.py:74-78）已是 `group_question_mode="unpack_subquestions"`；SDK `metaculus_client.py:_unpack_group_question` 把每個 subquestion 展成一題（沿用 group 的 description／fine_print／resolution_criteria）。precheck 自己抓 API 的路徑（precheck.py:107-108）本來就處理 `group_of_questions`。question key＝`id_of_question`＋`id_of_post`，同一 post 的 subquestion 不撞。
- standings.py：只有硬寫的兩個 board（正賽 33121／MiniBench），沒有逐賽事清單，新賽事不會觸發它；讀不到榜仍印一行就過。Market Pulse 的榜沒接（未做）。
- 題量估計：`budget.questions_per_day` 是 env 預設 4.0（`MAIN_QUESTIONS_PER_DAY`），不是寫死 per kind。65 題／約 50 天≈1.3 題／天，main 估計偏低約 25%，且 `open_unforecasted` 取 max 已涵蓋開題當下的量，偏差不大，沒調。
- 測試：226 passed（舊 225，新 1：test_precheck 的 kind／清單測試）；改 3 處既有：TOURNAMENTS 對照斷言、precheck 假 Api 加第三賽事回空、test_split_provider 共用群組賽事數 2->3。版號 0.4.5（pyproject／main／precheck／README／test_workflows_and_repo）。
- 沒驗：真 API 的 market-pulse-26q4 slug 抓題（MiniBench 同法但 Market Pulse 沒打過）；subquestion 的實際題型是否都在 SUPPORTED_TYPES；真 run 的配速表現。
- ~~待辦：Market Pulse 是 spot scoring（只算截止當下），bot 每題只答一次、開題時答的到截止會過期 -> 截止前重答一次（未做）。~~ v0.4.6 已做。

### 2026-11-12 v0.4.4 共用 provider 路徑掛備援＋MiniBench minimum 開關＋Anthropic 估價校準
- 起因：run 43229870890（MAIN＝MINIBENCH＝anthropic、全域 openai）走單一路徑＝無 v0.4.1 備援＋C6 MiniBench minimum。
- 選法：單一路徑掛 fallback（不改 split 共用預算）。兩賽事同 provider 且≠`select_provider` 時 `main.make_shared_group` 包成一個 Group（無 `_PACE_KINDS`＝一次 pace、一本帳、80/20 照舊）丟 `run_split`；fallback＝同函式建全域 provider 群組（兩賽事、同 11-01 前配速）。runner／run_split 零邏輯改動，既有 215 測試除版號斷言外沒改。同 provider 且＝全域＝原路徑不變。
- precheck 單一路徑同補：該 provider problem 且≠全域 -> 再算全域 part，「全部賽事（anthropic，用不了）／（openai，備援）」＋黃框；不補的話 precheck 紅＝main.py 不跑、備援永遠到不了。
- Summary：單一共用群組首行改「全部賽事同一個 provider（共用一份預算）」，split 照舊「各賽事分開跑」。provider_log 在此路徑也會寫（publish＋tournament）。
- 開關 `MINIBENCH_MINIMUM_AFTER_SPLIT`（預設 1＝C6）：`pace` 與 `openai_plan` 同吃；0＝MiniBench 照自己那份挑 tier，分錢不變。yaml×2、README 表＋provider 段。
- 校準（Actions log 11-01～11-08，anthropic MiniBench 17 題、本機帳合計 $1.61）：minimum x1 實測 $0.081／題（n=14，估 $0.17）、lean x2 $0.147（n=3，估 $0.31），>2 倍 -> `A_FORECAST_TOKENS` (4000,6000)->(4000,3500)：minimum 估 $0.12、lean $0.21、standard $0.30、full $0.47。研究段常數沒動；input/output 拆分沒測，只對總額。註：當時 MiniBench 實際多是 minimum（7 輪中 6 輪 x1、1 輪 x2），不是 standard。
- 試算（$80、重置日 1、11-12、開關 0）：minibench 每題 $0.198 < lean $0.21 -> 仍 minimum；要 MiniBench 升級得同時調低 MAIN_BUDGET_SHARE。
- 版號 0.4.4（pyproject／main／precheck／README／test_workflows_and_repo）。測試 225 passed（舊 215 只改版號斷言，新 10：test_split_provider 8、test_budget 2）。
- 沒驗：真 API 的共用路徑 run 與真備援觸發；cli 測試以假 run_split 只驗接線；Anthropic 本機帳 vs Console 的對帳（Console 11 月 $1.56 只是旁證）。

### 2026-11-12 v0.4.3 研究摘要印進 log
- 動機：事後稽核研究段「資料新不新、對不對題」，但研究摘要只貼成 Metaculus 私人留言，Actions log 沒有。
- 改動：`ForecastBot2026.run_research` 兩條路匯合處呼叫 `_log_research`：印 `::group::RESEARCH <page_url> provider=<anthropic|openai|litellm> model=<id>`＋研究全文（含 Sources）＋`::endgroup::`；超過 `RESEARCH_LOG_MAX_CHARS`（6000）截斷並註明截了幾字元。provider 由 researcher 類別名判斷，不改簽名。
- 開關：env `LOG_RESEARCH`，值 "0" 才關（預設開）；兩支 workflow yaml 加一行、README 變數表加一列。只印 URL／provider／model／研究文字，不碰 key／header。
- 研究文字行首（允許前導空白）的 `::` 改印成 `: :`，避免 Actions 把網頁內容當 workflow command 執行（已處理）。
- 印 log 全包 try/except 吞掉，不影響該題預測；回傳的研究文字不截斷。
- 版號 0.4.3（pyproject／main／precheck／README／test_workflows_and_repo）。測試 214 passed（舊 210，新 4，加在 tests/test_workflows_and_repo.py）。
- 沒驗：真 Actions run 的 `::group::` 摺疊顯示與實際輸出；真 API 的 researcher.model 字串。
- 主 session 同日已改 repo variable（非本輪 code 改）：`MAIN_LLM_PROVIDER=anthropic`（正賽改走 Claude，OpenAI 當備援）；`ANTHROPIC_BUDGET_USD` 14->80；`ANTHROPIC_CREDIT_RESET_DAY` 13->1（對齊 Console 月上限 1 號歸零；API credit 每月 12 號補 $100；換期使本機帳從 $0 起算，Console 11 月實際已花 $1.56）。
- ~~待辦：Haiku 研究品質複查~~ 11-15 已做，結論見最上方 v0.4.8 節。

### 週檢 2026-11-08
- 「Forecast on tournament questions」11-01 起：success 30／failure 0，每天都有成功 run；最後一輪 11-08 01:50Z（42435950328）。
- 本週新交 28（main 11／MiniBench 17，18 輪有跑 main.py）；失敗 0；預算不足跳過 0；臨截止跳過 1（41395961163 MiniBench）。開放題時都有交，還沒預測的都在同輪交掉。
- MiniBench 全走 anthropic，沒觸發 openai 備援（log 無「改用 openai」）。
- 42435950328：OpenAI 11 月付費 $0.28／$4.50（本機記帳）、剩 $4.22、main standard（$0.04／題）、見底 11-29。Anthropic 本期 $1.61／$14、剩 $12.39、minibench standard（$0.59／題）、見底 11-14（本期 11-13 重置，見底在重置之後＝不算早見底）。
- 無停損（已結算 2 題，未滿 40 不判）、無 fatal／Traceback。
- 判斷：沒事，不推播。待觀察：Anthropic 本機「11-13 重置」是假設月週期；若 Console credit 是預付不回補，重置後本機會以為又有 $14 —— 屆時看 log 是否出現「改用 openai」。11-08 Haiku 研究品質複查（下一輪開工先做）屬策略檢討，週檢不做。

### 2026-11-04 v0.4.2 standings：每 board 概況＋全 board 找 bot（結論：不是 code 錯，榜更新晚了）
- 症狀：run 41766125578（03:17Z）正賽 412 筆無 bot、MiniBench 0 筆；user 說網站已有數字。
- 實測（手動 run 41861074894，15:45Z，success）：正賽只有一個 board `spot_peer_tournament`（primary、bot_exclusion=0、451 筆），bot 在裡面 rank 210／score 1.63，非 metac bot 第 228/359；已結算 2 題（停損未判）。榜 412 -> 451 筆＝榜是批次更新，03:17Z 時 bot 還沒進榜。
- MiniBench：同樣只有一個 primary board、0 筆＝榜本身還空（首輪 11-01 結算後尚未產生 entries），不是 id／slug／board 選錯。project id 與 `precheck.TOURNAMENTS`、forecasting_tools 常數一致。
- 非 primary board：兩榜都沒有；bot_exclusion 也不是原因。parse_entries 不用改。
- 改動：`board_overview()`——每 board 印名稱／primary／bot_exclusion／筆數，並在所有 board 找 bot 自己那筆（只印 bot 自己的 rank／score，不印他人）。版號 0.4.2（pyproject／main／precheck／README／test_workflows_and_repo）。測試 210 passed（舊 209，新 1）。
- 待：MiniBench 榜等有 entries 後確認 bot 出現；若數日後仍 0 筆再查。
- ~~🟡 standings 診斷行~~ 已做（上列）。

### 週檢 2026-11-01
- 「Forecast on tournament questions」10-25 起：success 42／failure 0（含 7 次 10-26 workflow_dispatch）。每天都有成功 run；最後一輪 10-31 23:16Z。
- 本週新交 22（19 輪有跑 main.py，排除上週已計的 40150278803）；失敗 0；預算不足跳過 0；臨截止跳過 1（40767710556）。
- 最近有交題 run 41236185862：OpenAI 10 月付費 $1.05／$4.50（本機記帳）、剩餘 $3.45、配速 full（main／minibench 各 $0.40／題）、預估見底 2026-11-08（晚於 10 月底，月換已重置）。
- 無停損、無 fatal。開放題時都有交。
- 判斷：沒事。tool token 10-26 已校準，不推播；本機 10 月 $1.05 vs Usage 頁的對帳仍待 user 下次給截圖（見待辦）。MiniBench 11-01 起切 anthropic，這次檢查時還沒有切換後的 run。

### 2026-10-27 v0.4.1 MiniBench 備援：Anthropic 用不了就改 OpenAI（同一輪）
- 真跑 run 40355520725（暫把 FROM 設 10-26，跑完改回 11-01）：split 路徑起得來（minibench anthropic／main openai、配速 minimum），但 MiniBench 0 開放題＝備援路徑沒被真打到，仍未驗。
- user 10-26 裁定：MiniBench 不准停。觸發＝`runner.unusable(r)`：有 `stopped`／`skipped_budget` outcome，或 fatal failed，或 probe fatal（連 non-fatal failed 也搬）。一般單題失敗不觸發（照計數）。
- `Group.fallback`（lazy callable）：main.py 對 provider≠全域的組掛 `make_group(kind, 全域, solo=False)`＝不帶 `_PACE_KINDS`，配速同 11-01 前 OpenAI 兼兩賽事（含 C6 minimum）；同一 store＝OpenAI 免費 token／月付費同一本帳。
- `run()` 新 kwarg（預設關＝v0.4.0）：`only_urls`（備援只做被搬的題，抓題後過濾）、`serial_first`（有 fallback 的組第一題單跑 -> 死 provider 一輪只吃 1 個失敗請求；SDK 內建 429 重試仍可能多打，見沒驗）。
- `run_split`：被搬的 outcome 從原組移除，原組記 `fell_back`／`fallback_to`／`moved`，備援組 `fallback_of`、windows 清空。`SplitResult.active` 排除 fell_back 組 -> 健康／降黃／紅只看備援結果；OpenAI 也壞＝同 v0.4.0（main 好黃、都壞紅）。
- Summary：黃框「MiniBench 這輪改用 openai（原因：…）」＋「minibench 這輪送出：anthropic N、openai M」＋`### minibench：openai（備援）`。precheck：Anthropic part 有 problem 且≠全域 -> 再算一份全域 part（`minibench（anthropic，用不了）`／`（openai，備援）`＋黃框），work 看備援。
- `.state/provider_log.jsonl`：split＋publish＋tournament 時每題 MiniBench 已送（submitted/comment_failed）一行 `{id,provider,model,date}`，touch `changed`。單一路徑（11-01 前）不寫。
- 版號 0.4.1（pyproject／main／precheck／README／test_workflows）。README provider 段加一段。
- 測試 209 passed（舊 200，改 1：precheck 預算停改斷言備援；新 9）。
- 沒驗：真 402 時 SDK／forecasting_tools 是否一個請求就拋（Anthropic SDK max_retries=2 對 429 會重試）；真 API 的備援 run。

### 2026-10-26 v0.4.0 每賽事分開 provider（MiniBench 11-01 起 Claude）
- 新 var：`MAIN_LLM_PROVIDER`／`MINIBENCH_LLM_PROVIDER`（值同 LLM_PROVIDER）＋`*_LLM_PROVIDER_FROM`（UTC 日期，空＝即刻）。壞值／壞日期＝validate_switches 紅。
- `budget.tournament_provider`：未設、日期前、或＝全域 -> `select_provider`；key 缺 -> 全域＋黃框 note。`provider_env(env, p, [kind])` 複製 env、只在 p≠全域時塞 LLM_PROVIDER、加內部 `_PACE_KINDS`；既有 lookup_for／provider_prices／pacing_horizon 全跟著走。
- `pace`／`openai_plan`／`openai_pacing` 讀 `pace_kinds`：單一賽事時 spendable 全給它、不套 C6 minibench minimum、daily／later 只算該賽事題量。KINDS 全選＝原碼路徑。
- 兩邊 provider 相同（含全未設）-> cli／precheck 走原單一路徑（`provider_setup` 抽出、內容不變）。不同 -> `runner.run_split`：main 先、minibench 後，各自 `run()`（自己的 decision／stop／fatal／probe／ledger）。
- `SplitResult.systemic`：某組 provider 問題（fatal／預算 systemic）在另一組健康時降黃（`demoted`），兩組都壞才紅；「全部失敗」排除 fatal outcome；抓題紅照 B12 合併判。
- 隔離補洞：組間清 `store._wa`（probe rollback_all 不吃別組 +1）；prune_failures 改 split 尾端用兩組 key 聯集（不然 main 會 prune 掉 minibench 計數）。
- Summary：`### main：openai`／`### minibench：anthropic` 分節；precheck 每組縮排列 Provider／額度／本期或本月／配速；FROM 前有「預定 … 起改用」行。
- dry run cap（DRY_RUN_LLM_MAX_QUESTIONS）在 split 時每組各算一次。
- workflow：兩支加 4 個 var（tournament 放 job env）。README 變數表＋provider 段。版號 0.4.0。
- 測試：200 passed（舊 176＋`tests/test_split_provider.py` 24）。
- 估算：$15、stop 線 BUDGET_STOP_BELOW $3 -> 可用 $12；11-01 到 11-13 重置 48 題 -> $0.25／題 -> minimum（Opus x1，估 $0.17）。11-13 本機記帳換期歸零、會當又有 $15；若那 $15 是一次性儲值，實際額度用完會 402 -> MiniBench 黃框停、main 不受影響。
- 沒驗：真 API 的 split run（只有 offline）；`.state` 同一 state.json 兩本帳並寫（同進程依序，無並發）。

### 2026-10-26 v0.3.3 standings 真形狀（run 40336280903）
- bot 帳號＝midnightsharp-bot（users/me 實測）。`GET /leaderboards/project/<id>/` 回 list of leaderboard 物件（鍵含 is_primary_leaderboard／entries／bot_exclusion_status…），resolve_project 正常。
- `parse_entries`：list -> 取 is_primary_leaderboard 為真者，否則第一個，讀其 `entries`；dict 舊路徑不變。
- entries 內欄位名仍未知：全無 username 或解析丟例外 -> `EntryShapeError`，失敗行印首筆 entry 的 key（巢狀 dict 展一層，不印值）。entries 空 -> `榜上 0 筆`（正常狀態）。
- 待：下次手動跑看首筆 entry keys，必要時調 name/rank/score/is_bot 欄位讀法。

### 2026-10-26 v0.3.2 standings
- `due()` 改「當日第一輪」：日期存 `.state/standings_day`（YYYY-MM-DD，UTC）；缺檔／讀不到＝跑（fail-open）；workflow_dispatch 永遠跑。
- `mark_done` 在 fetch 前寫日期並 touch `.state/changed`（precheck 已先 clear_changed，cache restore 在 precheck 之前，順序不用動）-> 尾端 cache/save 存新 entry。標在 fetch 前＝榜讀失敗也不會每 20 分鐘重打。
- Summary 加 `- bot 帳號：<name>`。
- 讀榜失敗印 `Class: msg`（≤200）＋`shape_of`（top type、top keys、第一個 list 欄位的長度與首元素 keys，只有型別／key 名、不印值），每板 ≤400 字。users/me body 不印。
- 版號 pyproject／main／precheck／README／test 斷言 -> 0.3.2。yaml 沒動。
- 測試：pytest 全綠（見 commit）；新增 once-a-day、fail-open、username、shape 不洩值。
- 沒驗：真回應形狀（下次 workflow_dispatch 看 log）。

### 2026-10-26 OpenAI 帳單校準
- user 截 Usage 頁：10 月實付 $0.35（org 上限 $5.00），35 web search requests，472,836 tokens／153 requests。本機記帳同期 $0.75。
- $0.35＝35×$0.01 -> 用 tool 的請求 token 也走免費額度，只收 search 費；v0.3.0「tool 請求整筆付費」假設證偽。
- repo var `OPENAI_TOOL_TOKENS_FREE=1` 已設（主 session，gh variable set）。下輪週檢對：本機記帳 vs Usage 頁應接近。

### 週檢 2026-10-25
- 「Forecast on tournament questions」10-18 起：success 11／failure 1／skipped 33（precheck 無工作）。唯一 failure＝39991270934（10-23 首輪 live，405 already closed，v0.3.1 已修），之後全綠。
- 本週新交 4（40108814448:2、40133156079:1、40150278803:1）；失敗 0（v0.3.1 後）；臨截止跳過 0；預算不足跳過 0。
- 最近成功 run 40150278803：OpenAI 本月付費 $0.41／$4.50（本機記帳）、剩餘 $4.09、配速 lean（main／minibench 各 $0.07／題）、預估見底 2026-11-04。
- 無停損、無 fatal。
- 判斷：沒事。花費尚未對 OpenAI 帳單校準（本機記帳已知高估），推播請 user 截 Usage 頁。

### 2026-10-24 v0.3.1 臨截止跳過＋closed 分類（首輪 live run 39991270934）
- 病：FutureEval 題只開 ~1.5h，研究完已截止，post 回 405 "already closed to forecasting" -> 3 posts x 庫內 3 次 backoff ~6 分鐘、outcome=failed、唯一 attempted -> systemic -> exit 1（紅 job＋寄信）。
- `runner.run`：fetch 迴圈內 `clock < close_time <= clock+MIN_MINUTES_BEFORE_CLOSE`（預設 10，非數字／<0 回 10）-> `Outcome skipped_closing`，不進 to_forecast（不吃 cap／配速／openai plan／store）；`result.outcomes += closing` 在 after-lookup 前。clock＝`now` 或真時鐘，日期 != `today` 時用 today 的 00:00 UTC（同 openai plan 規則）。已過期（close<=clock）的不擋——API 只回 open，且舊測試 fixture 103 刻意用過去時間。
- `publish_one`：post 例外 `is_closed_error`（status 405／文字含 "closed to forecasting"／字面 405）-> `store.remove`、立刻 return `Outcome closed`，不再跑外層 3 輪。`_count_failure` 走 else -> `rollback`（不進 MAX_QUESTION_FAILED_RUNS）。
- `NOT_ATTEMPTED` 常數（skipped_budget／stopped／skipped_closing／closed）給 `systemic` 與 `_upstream_suspect`。Summary 新行「臨截止跳過（不花 LLM）／作答期間已截止（沒送出）」。
- workflow：兩支 yaml 加 `MIN_MINUTES_BEFORE_CLOSE: vars.…`（tournament 放 job env）；README 變數表加一列；版號 pyproject／main／precheck／test。
- 測試 171 passed（舊 167＋4：臨截止跳過且 systemic 空、閾值可調＋無 close_time 不受影響、post 405 -> closed 不計數不紅、is_closed_error）。
- 沒做：庫內 `retry_with_exponential_backoff` 對 405 的重試（decorator 在 metaculus_client `_post_question_prediction`，要 monkeypatch 內部；每次 post 仍白等 ~2 分鐘）。post 前預檢 close_time 已過也沒做（scheduled_close_time 可能不等於實際）。
- 已知：precheck 仍把「只剩臨截止題」算有工作（job 會起、不花 LLM、log 短）；closed 題下輪若仍 open 會再試一次。

### 2026-10-24 v0.3.0 OpenAI 直連路徑（data-sharing 免費日額度）
- 選路：`LLM_PROVIDER` 收 openai；未設時 OPENROUTER_API_KEY > ANTHROPIC_API_KEY > OPENAI_API_KEY。`provider_label`／`decide` key 名／`lookup_for`／`pacing_horizon`（月底）／`provider_prices`（cheap＝parse model）都加 openai 分支。
- SDK：用已在依賴裡的官方 `openai` 2.13.0（poetry.lock 不動），Responses API。main.py `OpenAILlm(GeneralLlm)` 照 AnthropicLlm 模式：自己 retry（quota／401／403／400／404 不重試）、`reasoning.effort` 一律送（gpt-5.4 系預設 none）、不送 temperature/top_p。research＝`web_search` tool、`search_context_size` low、`max_tool_calls` 3；url_citation 附在研究尾；`status=="incomplete"` 只 log；refusal content part -> 普通失敗。
- 模型（env 可換）：forecast gpt-5.4（big 組）、research／parse gpt-5.4-mini（mini 組）。`budget.free_group` 認 dated snapshot。
- 記帳 `state.openai`（state.json `openai_usage`）：`day`＋`tokens{big,mini}`（UTC 日換日歸零）、`month`＋`spent`（月換歸零）。`openai_call_charge`：用 tool 的請求整筆付費且不計入免費 token（假設，`OPENAI_TOOL_TOKENS_FREE=1` 可翻）；越過日額度那一筆整筆付費（help 文章範例）；非免費清單 model 全付費（未列價格用 5/30 偏高估）；web search $0.01/次只數 action=search。
- 配速 `openai_plan`：最豐 tier 使 (本輪題數＋今天剩餘時數×每日題數估計)×big token/題 ≤ 日額度×(1−10%)−已用。連 minimum 都放不下：塞得下的免費、截止 ≤30h 付費 minimum、其餘延後（不計失敗；Test Bot 不延後）。`openai_pacing` 生 Pacing 給 Summary（USD/題＝月剩餘/月底前預估題數）。precheck 跑同一個 plan，全延後＝work=false。
- 美元：`OPENAI_BUDGET_USD`=4.5／月，`OPENAI_BUDGET_STOP_BELOW`=0.25（不吃 BUDGET_STOP_BELOW=3，不然 $4.5 只能花 $1.5）。
- fatal：`openai_fatal`：402，或 code/type ∈ insufficient_quota／credit_balance_exhausted／organization|project_spend_limit_exceeded／organization_usage_limit_exceeded -> `OpenAIQuotaError(402)`；401 走 SDK 自帶 status_code。runner `_FATAL_PATTERNS` 加這些 code 字串（report.errors）。
- Summary／precheck：`Provider：openai`、今日免費 token 各組已用／剩、本月付費／預算、延後題黃框、付費作答題數。
- workflow：兩支都轉接 `secrets.OPENAI_API_KEY`＋19 個 `vars.OPENAI_*`（tournament 放 job env）。
- 測試：`.venv/bin/python -m pytest` -> 167 passed（舊 146＋新 21 `tests/test_openai.py`；舊檔只改版號斷言、conftest 清 OPENAI_API_KEY）。另在 scratchpad 用 httpx MockTransport 對真 SDK 驗：請求序列化（instructions／reasoning／tools／max_tool_calls）、真 `Response` 物件解析含 url_citation、429 insufficient_quota -> 402（未進 repo）。
- 估算（token 未量測）：big 組每題 full 55k／standard 33k／lean 22k／minimum 11k -> 225K 可用＝4／6／10／20 題/天。research 付費約 $0.0475/題 -> 可花 $4.25（扣 stop 線）約 89 題/月（約 3 題/天）；預設估 8 題/天＝約 $11/月，會在月中撞 stop。
- 未驗（沒打真 API）：免費 token 是否真的不含 tool 請求的 token（help 文章 403，只有搜尋摘要「tool use is excluded」）；00:00 UTC 重置（搜尋摘要寫 2025-03-06 起，標假設）；Responses 預設 store=true 是否為 data sharing 資格前提（沒送 store，維持預設）；gpt-5.4 effort medium 的實際 reasoning token（假設 5k out）；research 實際 search content token（假設 15k）與每次 search 數；`max_output_tokens=16` 探測在 reasoning model 回 200 還是 400；reasoning 文件一句「effort none 回 400」與 model 頁「預設 none」矛盾（我們從不送 none）。
- 已知盲點：本機記帳看不到同 org 其他流量（Playground、別支 key 吃同一份免費額度）；Test Bot 與 tournament 同時跑 `.state` 互蓋（v0.2.0 就有）；美元 stop 會連免費的 forecast 一起停（research 付費是唯一花費來源）。

### 2026-10-23 v0.2.0 Anthropic API 路徑（OpenRouter 額度沒到）
- 選路：`budget.select_provider`。`LLM_PROVIDER`（anthropic|openrouter，其他值＝validate_switches 紅）；未設時有 OPENROUTER_API_KEY 走 openrouter（原行為不動），否則有 ANTHROPIC_API_KEY 走 anthropic。OpenRouter 路徑只換成 `provider_prices()` 包裝，內容同舊碼。
- `anthropic` SDK 2.2.0 進 pyproject／poetry.lock（`poetry add --lock`，帶進 httpx2 等）。不走 litellm。
- main.py `AnthropicLlm(GeneralLlm)`：覆寫 `_mockable_direct_call_to_model`＋自己的 retry（auth／credit／refusal／400／404 不重試，其他重試 1 次；SDK 自己 429/5xx 重試 2 次）。`client.beta.messages.create`；Opus 帶 `fallbacks="default"`＋beta `server-side-fallback-2026-07-01`，Haiku 不帶（Haiku 5.5 無 server-side fallback）。effort：forecast `ANTHROPIC_EFFORT`(medium)、research medium、summary／parser low。從不送 temperature/top_p/top_k/thinking/tool_choice、無 prefill。先查 `stop_reason=="refusal"` 再讀 content -> `AnthropicRefusal`（普通失敗）。research＝`web_search_20250305` max_uses 5（skill 的 dynamic-filter 版清單沒列 Haiku 5.5，故用 basic）；200 裡的 web_search error object 只 log；pause_turn 最多續 3 次；citations URL 附在研究尾。
- 錯誤：`anthropic_fatal`：402，或 400/429 訊息含 credit balance／spend limit|cap／usage limit／billing -> `AnthropicCreditError(status_code=402)`；401 直接用 SDK 的 status_code。runner 既有 `llm_fatal_status` 吃得到，整輪停、不計數。fatal 字串改 `{Anthropic|OpenRouter} HTTP N`。
- 記帳：`budget.anthropic_usage_cost`（usage.iterations 有就逐 attempt 依各自 model 計價；cache write 1.25x、read 0.1x 為假設；web search $0.01／次＝官方文件 10-23 實查；Haiku >100K input 用 0.50/2.50）。每次呼叫（含 refusal、探測）當下 `state.add_spend` 寫 `.state/state.json` 的 `anthropic_spend`（period_start／spent／calls）；換期歸零。期間＝`credit_period(today, ANTHROPIC_CREDIT_RESET_DAY=13)`，預算 `ANTHROPIC_BUDGET_USD`=90。
- 預算：`anthropic_lookup_from_store` 偽裝成 KeyLookup（limit=預算、usage=本期已花），沿用 `decide()`／逐題 live 檢查；state.json 不存在 -> `KeyLookup.note` -> 黃框。`pace(..., horizon_end, provider)`：Anthropic 配速到下次重置日，tier 成本用 `A_*` token 假設。
- Summary／precheck：多 `Provider：` 行、Anthropic 本期花費／預算／剩餘、標籤依 provider。precheck 不打 OpenRouter。探測 `make_anthropic_probe`：haiku、max_tokens 16、max_retries 0、任何 200＝ok，花費記帳。
- workflow：兩支都轉接 `secrets.ANTHROPIC_API_KEY`＋`vars.LLM_PROVIDER`／`ANTHROPIC_*`（tournament 放 job env，precheck 與 main 都吃到）；Test Bot 加 `.state` cache restore/save（花費記錄）。
- 測試：`.venv/bin/python -m pytest` -> 146 passed（舊 123＋新 23，`tests/test_anthropic.py`；舊檔只改版號斷言、secret 清單、conftest 清 ANTHROPIC_API_KEY／LLM_PROVIDER）。另用 httpx2 MockTransport 對真 SDK 驗過序列化（beta header、fallbacks、無 sampling 參數）與 400 credit -> 402（scratchpad，未進 repo）。
- 每題估算（Anthropic，token 數未量測）：full $0.72／standard $0.45／lean $0.31／minimum $0.17。$87 可用、21 天到 11-13 -> standard。
- 未驗（完全沒打真 API）：Opus 5.5 effort medium 的實際 thinking token（假設 6k out）；Haiku research 實際 input（假設 30k）；credit 用完的真實錯誤形狀（文件只寫 400 spend limit／402 billing／429 tier cap，「credit balance is too low」字串是 [K]）；`fallbacks="default"` 在 2.2.0 SDK 經 beta 端點是否被 API 接受；cache 計價倍率；Test Bot 與 tournament 同時跑時 `.state` cache 互蓋（後存者贏，可能丟一邊的花費／comment 狀態）。
- 已知盲點：本機記帳看不到同 org 其他用量（Console、別支 key）；本期 10-13 起若已有花費，`ANTHROPIC_BUDGET_USD` 要先扣掉。403 PermissionDenied 沒列 fatal（會當普通失敗＋探測）。

### 2026-10-17 v0.1.5 最終 model 換 gpt-6.1-sol
- budget.py：FORECAST_CANDIDATES＝gpt-6.1-sol -> gpt-5.6-terra -> gpt-5.4；`_EXCLUDED` 加 `codex`；FALLBACK_PRICES 加 6.1-sol／6-sol 2/10、6-astra 10/50、6-luna 0.10/0.50（10-17 實價，主 session 查）。main.py 沒動（預設走 FORECAST_CANDIDATES，正賽與 MiniBench 同步）。
- 新預設 tier 每題：full(5) $0.303／standard(3) $0.196／lean(2) $0.143／minimum(1) $0.089。README 成本段與月花費同步，舊數字刪除。SPEC 12.2 後補 10-17 一行。
- 新測試 3 個（預設 sol、sol 不在清單退 terra 再退 5.4、-pro／codex 等變體排除含 sol-pro）。
- README 改成中立英文技術版；業主操作手冊移到 repo 外（主 session 的 artifact）。
- 未驗：gpt-6.1-sol 在 OpenRouter 的實際可用性與 reasoning token 用量（FORECAST_TOKENS 4k out 假設可能偏低）；第一次真跑看 Summary 實際花費。

### 2026-10-16 README
- README 修正（對應驗收 FAIL 1–4）：user 步驟全文置頂（八步＋例行事項）、版號 0.1.4、停損段改寫成跨輪計數＋探測、補 repo variables 清單。

### 2026-10-16 v0.1.4 毒題漏洞修補（SPEC 12.4 末行）
- runner：`_upstream_suspect`（試 ≥2 且全 failed 非 fatal）現在只是「要不要探測」的條件。`_health_probe`：`probe_fn` 最多 `PROBE_ATTEMPTS`=2 次、各 `PROBE_TIMEOUT_S`=30 秒（asyncio.wait_for）。成功 -> `result.probe="ok"`、計數照舊、summary 黃框；非 401／402 失敗 -> `probe="failed"`＋`upstream_suspect`＋`store.rollback_all()`、紅框附 `probe_error`；401／402 -> `probe="fatal"`、設 `result.fatal`、rollback_all、不重試。`probe_fn=None` 不探測、照計數（測試預設）。
- 花費：`probe_calls`／`probe_cost`（cheap 價 x 30 in／16 out token 粗估）；`spend` 有 key usage 時用 usage 差（已含探測），沒有時 outcomes＋probe_cost；summary 花費行尾註「含探測 N 次」。
- main：`make_probe(cheap_id)` 直接 `litellm.acompletion`（openrouter/<cheap>、max_tokens=16、num_retries=0，任何回應都算通，不看內容是否為空，避免 reasoning model 把 16 token 吃光被誤判）；cli 傳 `probe_fn`。這支沒有被真 API 驗過。
- 舊測試改動：`test_round_where_two_or_more_all_fail_counts_nothing`／`test_systemic_round_restores_the_old_entries_exactly` 行為被取代，改成注入「探測失敗」的 fake probe 後斷言原樣；其餘舊測試未動。新增 9 個（毒題 3 輪後跳過、探測失敗撤回、重試成功、timeout、402／401、不該探測的三種輪、dry run LLM 路徑與無 probe_fn、花費）。
- 測試：`.venv/bin/python -m pytest` -> 119 passed。
- 未驗：探測對真 OpenRouter 的行為（model id 前綴、max_tokens=16 對 gpt-5.4-mini 是否回 200）；第一次真跑看 log 有無 "Health probe failed"。
- 已知殘洞：上游故障期間每 20 分鐘整批重試（以前 3 輪就停）、失敗呼叫仍可能已花研究費；探測只擋「計數」，不擋重試。

### 2026-10-16 v0.1.3 止血補洞（SPEC 12.4 末行）
- state.py：failure entry 加 `last_attempt`（UTC ISO）。`begin_attempt` write-ahead（+1、寫檔、記進記憶體 `_wa` 存舊值）／`finish_failure`（只補 last_error）／`rollback`／`rollback_all`；`clear_failure` 順手清 `_wa`。`split_skipped(limit, cooldown_h, now)` -> (冷卻中含 `next_retry`, 到期 key)。`skip_cooldown_hours(env)` 預設 6。`record_failure` 保留（直接 +1，測試造資料用）。
- runner：`one()` 在 forecast_one 前 begin_attempt（`stop` 已設就不記）；`_count_failure` 依 outcome：failed 非 fatal 保留、成功清零、其餘（fatal／stopped／skipped_budget）rollback。gather 後 `_upstream_suspect`（試 ≥2 且全 failed 非 fatal）-> `rollback_all`＋`result.upstream_suspect`，summary 紅框。`_drop_failing` 只丟冷卻中的，到期的留下試。`run()` 加 `now` 參數（測試用）。
- precheck：`Deps.now`；冷卻到期＝有工作、冷卻中＝沒工作；黃框列「下次重試 UTC」。workflow env 加 `SKIP_COOLDOWN_HOURS`（job 層，precheck 與 main 都吃得到）。
- 舊 state（無 last_attempt）的已跳過題：視為到期，立刻多試一次。
- 測試：`.venv/bin/python -m pytest` -> 110 passed。
- 已知殘洞：①連兩題以上「同時毒題」被當上游故障不計數（v0.1.4 已補）；②上游故障期間每 20 分鐘整批重試（以前 3 輪就停），失敗呼叫仍可能已花研究費。

### 2026-10-16 v0.1.2 跨輪失敗止血（C5 部分回復，SPEC 12.4 末行）
- state.py：`.state/state.json` 加 `question_failures`（key=question id，無 id 用 `p<post_id>`；count／title／url／last_error）。同一個 actions/cache、同一個 `.state/changed` 觸發存檔。
- 計數：runner `_count_failure`，Outcome failed 且非 fatal -> +1；submitted／comment_failed／dry_run -> 清零；401／402（Outcome.fatal）與 stopped／skipped_budget 不動。每題出結果當下就寫檔。
- 跳過：`_drop_failing`（cap 之前，不佔 cap）；每輪順手 prune 已不在待預測清單的 key（有抓題失敗時不 prune）。上限 `MAX_QUESTION_FAILED_RUNS`（預設 3，非數字或 <1 回預設），workflow env 已轉接 `vars.MAX_QUESTION_FAILED_RUNS`。
- precheck：已跳過的題不算 work；黃框列 id／題名前 60 字／次數／最後錯誤。runner 只在沒有 precheck 的情境（Test Bot）自己列，避免重複。
- main.py：tournament 模式（含 dry run）都載入 store；test_questions 不載入、不計數。
- （v0.1.3 已補：write-ahead 計數、上游故障輪不計、冷卻。）
- 重試被跳過的題：把 MAX_QUESTION_FAILED_RUNS 調高；沒有「清單歸零」按鈕，題目截止後 prune 自動清掉。
- 測試：`.venv/bin/python -m pytest` -> 100 passed。

### 2026-10-16 v0.1.1 審查修正（SPEC §12：A1–A5、B1–B14、C1–C10＋主 session 覆寫）
- repo 已 PUBLIC。排程 `7,27,47 * * * *`；公開 repo 標準 runner 免費。BOT_ENABLED／PUBLISH 仍未設。
- 新檔：precheck.py（stdlib 輕量步：開關只認 "1"、分頁列題、補送 comment、決定 work、45 天沒 commit／repo 變私人標黃）、state.py（只存待補送 comment，write-ahead，actions/cache 跨輪；B2 失敗計數已刪）、standings.py（C7，非 metac 名次＋停損）。
- budget.py：/key 狀態 ok/stop/auth_error/unknown；無上限 key 用 ASSUMED_BUDGET_USD−usage 配速＋標黃（C3）；model 明列清單 terra→5.4、mini（B11/C2）；tier 5/3/2/1 次預測＋配速＋11-01 後正賽 80%（A2/C6）。
- main.py：研究固定 mini＋native search；數值單位錯兩次＝該 forecaster 失敗，不送寬分布（B2）；CDF 合法性交 SDK（B8）；summary 寫在 finally（B1）。
- runner.py：每賽事各自 try（B12）；401/402 整輪停不重試（B3）；預測與 comment 分開送、comment 失敗標紅＋存檔（A3）；dry run 預設只列題、手動 dry_run_llm 上限 2（A1）；Test Bot 上限 3（B7）。
- workflow：contents: read、無 PR 觸發、action 鎖 SHA、timeout 40、閒置輪只跑 checkout＋precheck（B14）。
- 測試：`.venv/bin/python -m pytest` -> 90 passed / 0 failed（本機 Python 3.12.15，全離線、socket 封鎖；v0.1.0 的 54 個裡，行為被規格改掉的改寫成新斷言或換成對應新測試，其餘原樣）。
- 未驗（沒有 token）：/api/posts 欄位（my_forecasts、scheduled_close_time）只照 SDK 原始碼寫；leaderboard／projects／users/me 端點與欄位是推測；litellm 對 OpenRouter 402 的實際例外形狀；schedule 事件是否帶 `github.event.repository.private`（沒帶就改問 GitHub API）。

### 2026-10-16 v0.1.0 初版
- 底：Metaculus/metac-bot-template `096cb207`（remote `upstream`）。forecasting-tools 0.3.4，Actions 用 Python 3.12＋整個 .venv 快取。
- 移除：`.claude/skills/review-bot/SKILL.md`、main_with_no_framework.py、integrations/、review_bot／metaculus_cup workflow。
- SDK 實讀：`publish_report_to_metaculus` 先 POST forecast 再 POST `/comments/create/`（`is_private=True`）；explanation 必須以 `#` 開頭；`get_all_open_questions_from_tournament` 只抓第一頁 100 題。

### 下一輪開工先做
- v0.4.0 MiniBench Claude（11-01 自動切）：10-26 主 session 已設 var `LLM_PROVIDER=openai`、`ANTHROPIC_BUDGET_USD=14`（Console credit $14.72）、`BUDGET_STOP_BELOW=0.5`（只 Anthropic 吃）、`MINIBENCH_LLM_PROVIDER=anthropic`、`MINIBENCH_LLM_PROVIDER_FROM=2026-11-01`；run 40346375097 v0.4.0 綠、Provider openai。secret `ANTHROPIC_API_KEY` 10-26 user 已放（key 到期 2027 年底）。Console org 月上限 $100 本月已被**非 bot** 用量吃滿（$100.28，Max 5x 附送 $100 API credit 10-12 入帳、11-15 到期），11-01 00:00 UTC 才恢復；11 月那個不明用量會跟 bot 搶同一個上限，10-26 查出：主因＝10-18 twin 判官 eval（當時 `claude -p` 被記成 API，約 $68）；10-26 實測 `claude -p` 已走訂閱（API 被擋時照樣成功），原因未明（memory claude-p-bills-api-credit）。11-01 手動跑一次：Summary 要有 `### main：openai`／`### minibench：anthropic` 兩節、MiniBench 本期花費有動、Console 用量對得上；若 Anthropic org 上限仍滿（v0.4.1）：要看到黃框「MiniBench 這輪改用 openai（原因：…）」、`### minibench：openai（備援）`、`.state/provider_log.jsonl` 有 openai 行，job 綠。
- standings v0.3.3 真跑 OK（run 40336563878）：bot 帳號 midnightsharp-bot；正賽 33121 榜 359 筆、尚無本 bot（未有結算題）；MiniBench 榜 0 筆。剩：隔天確認排程只跑一次；本 bot 上榜後核對名次欄位讀法（entry 欄位對應未經真資料驗）。
- v0.3.0 OpenAI：已上線（10-23 起 PUBLISH=1）；tool token 假設 10-26 已校準（見收工日誌）。剩：校正 `O_*` token 假設（Usage 頁 472K tokens／153 requests 可當起點）；11 月首次週檢對本機記帳 vs Usage 頁。
- v0.2.0 Anthropic：user 放 `ANTHROPIC_API_KEY` secret（不設 OPENROUTER_API_KEY 就自動走 Anthropic）、評估本期已花多少再設 `ANTHROPIC_BUDGET_USD` -> 手動跑 Test Bot（PUBLISH 未設）-> 對 Summary 的本期花費 vs Console 實際用量、log 有無 refusal／web search error／max_tokens 警告，校正 `A_*` token 假設。
- user 放好 secrets、確認 auto top-up 關閉、填表單後：手動跑 Test Bot（PUBLISH 未設）-> 看 Summary 有無紅框、花費、log 裡 web search 有沒有引用來源。過了就設 BOT_ENABLED=1＋PUBLISH=1。
- 第一次真跑後對：precheck 列題數＝main 抓到的題數；Summary 每題實際花費 vs 估算（tier 成本在 budget.py 的 token 假設，要校正）；standings 那段是否讀得到。
- 45 天內要有 commit（公開 repo 排程 60 天停用）。
- 第一次真跑看 log 有無 "Health probe failed"（探測沒打過真 API；誤判失敗會把毒題計數撤回）。
- README Technical 段除了止血那段，其餘仍有 v0.1.1 以前的描述，沒逐條對過 code；下次動 README 時順手對。
- 開 BOT_ENABLED／PUBLISH 前，user 的 Test Bot Summary 截圖要先給主 session 看過（README 第 6–8 步已寫）。
- ~~**11-08 複查 Haiku 研究品質（user 10-27 拍板：先跑一週）**~~ 已由 2026-11-12 v0.4.3 那條取代：：抽 MiniBench 11-01～07 anthropic 題（`.state/provider_log.jsonl`）的 Metaculus 說明，看 Haiku 摘要尾的 Sources：日期新不新、對不對題、有沒有漏題目關鍵事件。常抓舊聞／錯題 -> 研究段 `ANTHROPIC_RESEARCH_MODEL` 換 `claude-sonnet-5-5`（$2／$10，Haiku 20 倍單價），先報每題成本變化再換。

## v0.2 清單
- **MiniBench Claude 對照組（user 10-17 拍板）**：第一輪 MiniBench 結算後（約 11-01，C6 切便宜設定那天），MiniBench 的最終預測 model 換成 Claude（OpenRouter 上的 Anthropic 款），正賽維持 GPT。跑滿一輪 MiniBench 後，比兩邊非 metac 名次（standings.py），Claude 贏就提案正賽換。user 想押 Claude；參賽表單 models 欄已寫兩家＋這個計畫。
  - 公平性：C6 原訂 11-01 後 MiniBench 走最便宜設定——對照組期間作廢，Claude 輪要跑跟正賽 GPT 同檔位（full），否則比較不算數。
  - 10-26 改道（v0.4.0）：走 Anthropic 直連（`MINIBENCH_LLM_PROVIDER=anthropic`＋FROM 11-01），不走 OpenRouter；main 留 OpenAI 免費額度。預算 $15 -> 配速出 minimum（Opus x1）；GPT 那輪 MiniBench 實跑 lean x2 gpt-5.4，檔位本來就不相等 -> 比較是「整套設定 vs 整套設定」、受成本限制，不是同檔位對照，結果只當提示。
  - 輪次（10-17 主 session 提、user 問 Fable）：第 2 輪 Opus 5.5 full tier（約 $0.54／題）；第 3 輪 Fable 5.1 **minimum tier**（1 次預測，約 $0.28／題＝跟 terra full 同價），順便測「一次強預測 vs 五次中等預測平均」。Fable full tier 約 $1.25／題，不跑。單輪約 60 題、雜訊大，結果只當提示。
  - gpt-6-astra（$10/$50）比照 Fable：只跑 minimum tier（1 次預測）。
  - 價格出處：OpenRouter /api/v1/models 10-17 實查；單題成本＝budget.py 的 token 假設推算。申請額度表單填 300。
- 待驗：gpt-6-luna（$0.10/$0.50）是否支援 OpenRouter native web plugin；可行就把研究 model 換成 luna 省錢（不要在沒驗前換）。
- Date／Conditional 題型：碰到就記錄跳過（現況：Conditional 已跳過並列在 Summary；Date 仍會預測）。
- 配速是否偏重 MiniBench（MiniBench 表現好會自動加碼額度）；現在是 11-01 後正賽 80%。
- 失敗止血上線後盯：上游故障期間整批重試的實際花費；探測第一次真跑是否回 200。
- agentic 迭代搜尋（多輪查、查到缺口再查）。
- 已結案相似題＋預測市場（Polymarket／Kalshi／Metaculus 已結案題）查詢，當 base rate 來源。
- 跨家族 ensemble（GPT＋Claude），先小樣本比對再上。
- Platt 校準（用已結算題擬合；binary 先做）。
- 回測：避開 model knowledge cutoff 洩漏（只用 cutoff 之後開的題）。
