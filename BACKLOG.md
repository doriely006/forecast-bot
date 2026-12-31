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
- 覆蓋率查完（同日）：33169 共 60 題（46561–46620），11-16 00:04Z～11-18 18:43Z 陸續開，每題只開 3h [V]。當時 v0.4.8，11-16～18 只有 9 次 run、間隔 6～10h [V]。交了 18 題；40 題開關之間沒有任何 run；2 題臨截止跳過（46599、46606）；預算／題型／precheck 跳過都是 0 [V]。榜 coverage 16 與 log 送出 18 差 2，原因沒查。
- 判讀 [I]：主因是 run 太稀，v0.4.9（11-22）迴圈＋接力正好修這個；現在每 5h 起一個 job、job 內每 20 分迴圈，12-11～13 run 時間已驗 [V]。33169 之後沒有 MiniBench 題，所以 v0.4.9 還沒在 MiniBench 上驗過。

### 下一輪開工先做
- v0.3.0 OpenAI：剩：校正 `O_*` token 假設（Usage 頁 472K tokens／153 requests 可當起點）。
- 45 天內要有 commit（公開 repo 排程 60 天停用）。
- README Technical 段除了止血那段，其餘仍有 v0.1.1 以前的描述，沒逐條對過 code；下次動 README 時順手對。
- 🟡 log 沒印每題搜尋次數（budget.py:514 已讀到 web_search_requests，只是沒印）。
- 沒做：effort medium -> high（研究／預測）。沒乾跑驗過，失敗會靜默走 openai 備援，不在沒人看的時候改。
- 🟡 數值題尾巴候選：numeric 只標準化一次；評估能否關掉 SDK 自動補尾。user 未拍板。
- 5.1% 尾巴＝SDK 不是 bot 判斷：forecasting_tools numeric_report.py:451-462 開放邊界補 (P10/2)/(100+P90)/2 點＋558-570 `_standardize_cdf` 加 0.1% 底；aggregate 後 publish 再跑一次＝每次 +0.04（5.04→5.08→5.12）。NVIDIA GM 中位 71.7 對結果 71.5，輸在 >73 押 12.4%、社群夠尖。
- 題目頁「My Prediction」0.1% 窄峰那列：本 code 產不出（agent 模擬 cdf_size 21–201 尾巴恆 ≥5.04%），且頁面寫 0 updates。推測是頁面編輯器的顯示、不是交出的預測；真正交出的＝「(previous)」列。沒 Metaculus token 查 forecast history 未結案。
- 沒做：庫內 `retry_with_exponential_backoff` 對 405 的重試（decorator 在 metaculus_client `_post_question_prediction`，要 monkeypatch 內部；每次 post 仍白等 ~2 分鐘）。post 前預檢 close_time 已過也沒做（scheduled_close_time 可能不等於實際）。
- 測試：`.venv/bin/python -m pytest -q`＝新舊共 1 FAIL：`test_split_provider::test_fallback_is_charged_to_the_openai_ledger`，stash 掉本輪改動一樣紅＝既有的（測試寫死 2026-10-13 的花費，今天 11-15 已落出 Anthropic 重置日 1 號起的週期，period_spent 讀到 0.0）；沒修、不屬本輪。未跑真 API dry-run（standings 的新 board 只有 fixture 驗）。
- 沒驗：備援真觸發。

## v0.2 清單
- **MiniBench Claude 對照組（user 10-17 拍板）**：第一輪 MiniBench 結算後（約 11-01，C6 切便宜設定那天），MiniBench 的最終預測 model 換成 Claude（OpenRouter 上的 Anthropic 款），正賽維持 GPT。跑滿一輪 MiniBench 後，比兩邊非 metac 名次（standings.py），Claude 贏就提案正賽換。user 想押 Claude；參賽表單 models 欄已寫兩家＋這個計畫。
  - 公平性：C6 原訂 11-01 後 MiniBench 走最便宜設定——對照組期間作廢，Claude 輪要跑跟正賽 GPT 同檔位（full），否則比較不算數。
  - 10-26 改道（v0.4.0）：走 Anthropic 直連（`MINIBENCH_LLM_PROVIDER=anthropic`＋FROM 11-01），不走 OpenRouter；main 留 OpenAI 免費額度。預算 $15 -> 配速出 minimum（Opus x1）；GPT 那輪 MiniBench 實跑 lean x2 gpt-5.4，檔位本來就不相等 -> 比較是「整套設定 vs 整套設定」、受成本限制，不是同檔位對照，結果只當提示。
  - 輪次（10-17 主 session 提、user 問 Fable）：第 2 輪 Opus 5.5 full tier（約 $0.54／題）；第 3 輪 Fable 5.1 **minimum tier**（1 次預測，約 $0.28／題＝跟 terra full 同價），順便測「一次強預測 vs 五次中等預測平均」。Fable full tier 約 $1.25／題，不跑。單輪約 60 題、雜訊大，結果只當提示。
  - gpt-6-astra（$10/$50）比照 Fable：只跑 minimum tier（1 次預測）。
  - 價格出處：OpenRouter /api/v1/models 10-17 實查；單題成本＝budget.py 的 token 假設推算。申請額度表單填 300。
- Date／Conditional 題型：碰到就記錄跳過（現況：Conditional 已跳過並列在 Summary；Date 仍會預測）。
- 配速是否偏重 MiniBench（MiniBench 表現好會自動加碼額度）；現在是 11-01 後正賽 80%。
- 失敗止血上線後盯：上游故障期間整批重試的實際花費；探測第一次真跑是否回 200。
- agentic 迭代搜尋（多輪查、查到缺口再查）。
- 已結案相似題＋預測市場（Polymarket／Kalshi／Metaculus 已結案題）查詢，當 base rate 來源。
- 跨家族 ensemble（GPT＋Claude），先小樣本比對再上。
- Platt 校準（用已結算題擬合；binary 先做）。
- 回測：避開 model knowledge cutoff 洩漏（只用 cutoff 之後開的題）。

## 裁決、規矩與坑（舊日誌撈出）
- user 原話：「Forecast bot改」。預測預設 `claude-opus-5-6`（budget.py）；研究 repo var `ANTHROPIC_RESEARCH_MODEL` 改 `claude-sonnet-5-6`（code 內預設仍是 haiku-5-5，沒動）。
- user 12-09 原話：「你要不要去多跑一些Metaculus? 額度放著也浪費」「我看每個月Metaculus放到$90好了」（附 Console 截圖：promo 剩 $52.34／$100，12-15 08:00 到期）。
- 12-02 user 拍板 `ANTHROPIC_BUDGET_USD` 80 -> 90（原話「額度可以調到90, 我應該沒在用」，指 claude -p）。算過：每題約 $0.35，仍是 minimum（lean 約 $0.43）；作用是月底不被 $80 擋停，不是加回預測次數。下一個 job 起生效。
- 同日改對齊 promo 週期（她說 promo 每月 12 號 offset、用不完作廢）：`ANTHROPIC_CREDIT_RESET_DAY` 1 -> 12、`ANTHROPIC_BUDGET_USD` 90 -> 60（≈剩餘 promo $63.19 留一點）。period_start 變 11-12，本機帳從 0 起算（state.period_spent 不同期回 0）。配速估：10 天、n=40/賽事、每題約 $0.74 -> standard（3 次）。
- 改判 12-09：每期 90、12-12 不改 95（見 12-09 條）；Console org 月上限 $150：她 12-02 自己改好（她說的，Chrome 被擋、我沒驗）。
- user 原話：「改，其實額度夠，haiku要改sonnet 可以」。只動 repo variable：`ANTHROPIC_RESEARCH_MODEL=claude-sonnet-5-5`（12:48Z 設）。沒改 code、沒 bump。
- 判決：預測策略不調，等 MiniBench 33169（11-16～12-04）結算後只看 Claude 時代題再判；每題平均 < -10 才算有問題 [G 門檻]，屆時先動研究端（搜尋次數／Sonnet），不動預測次數／effort／clip。
- 已做（v0.4.10）：user 拍板停損改看 Claude 時代每題平均 peer score（見 v0.4.10 條）；score_data 已接。
- user 10-26 裁定：MiniBench 不准停。觸發＝`runner.unusable(r)`：有 `stopped`／`skipped_budget` outcome，或 fatal failed，或 probe fatal（連 non-fatal failed 也搬）。一般單題失敗不觸發（照計數）。
- 換輪 SOP：slug 換到新一輪時，把剛關的那輪 id 加進 `MINIBENCH_PAST`（或設 repo var）[I]。
- 停損統計跨 5.5／5.6 沒切界線：正賽 Claude 時代的 n 從這天起是兩代混算。
- 已知：precheck `pacing_lines` 題數只算未預測題、沒算重答題（runner 有算），配速行可能比實跑樂觀一點。OpenAI 路徑免費額度用完時新題可被延後、重答題（≤12h 截止）照付費 minimum 跑——延後不算預算不足，沒改。
- 已知：precheck 仍把「只剩臨截止題」算有工作（job 會起、不花 LLM、log 短）；closed 題下輪若仍 open 會再試一次。
- 已知盲點：本機記帳看不到同 org 其他流量（Playground、別支 key 吃同一份免費額度）；Test Bot 與 tournament 同時跑 `.state` 互蓋（v0.2.0 就有）；美元 stop 會連免費的 forecast 一起停（research 付費是唯一花費來源）。
- 已知盲點：本機記帳看不到同 org 其他用量（Console、別支 key）；本期 10-13 起若已有花費，`ANTHROPIC_BUDGET_USD` 要先扣掉。403 PermissionDenied 沒列 fatal（會當普通失敗＋探測）。
- 重試被跳過的題：把 MAX_QUESTION_FAILED_RUNS 調高；沒有「清單歸零」按鈕，題目截止後 prune 自動清掉。
