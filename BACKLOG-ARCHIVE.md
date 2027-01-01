# forecast-bot — 舊收工紀錄

> 2027-01-01 從 `BACKLOG.md` 原文搬來，只存不再寫；之後的收工紀錄看 git log。

### 2026-12-28 搜尋上限 10 -> 5（只動 repo variable，沒改 code、沒 bump）
- 原因：上限 10 時每題實花約 $0.70（12-28：26 題 $18.22 [V]），研究段佔約九成；上限 5 時每題約 $0.24（12-01：24 題 $5.65 [V]，Sonnet 5.5，單價相同）。本期 promo 剩 $38.96（13:21Z Console），照 $0.70 只夠約 56 題。
- 對帳 [V]：Console 逐日 vs 本機帳，11-30～12-05 $22.64／$22.65、12-21～12-26 $17.96／$17.93；5.6 的單價填對了，沒有別的東西在花這份額度。
- 每題估價（`A_SEARCHES_PER_RESEARCH = 3`、minimum 估 $0.25）是照上限 5 的年代校的，上限回 5 後應該會準，所以沒改 code。
- 研究段分期每題平均 peer（12-27 20:28Z log，依最後預測時間分）[V]：正賽 Haiku x5 n=5 -31.5（一題 -146.92 拉的）、Sonnet x5 n=20 +18.3、Sonnet x10 n=15 +1.1；MiniBench 33135 Haiku n=17 約 +5.0、33228 Sonnet x10 n=57 +2.8；Market Pulse Haiku n=5 +4.9、Sonnet x5 n=8 +5.0。不是對照實驗：題目不同、Opus 預測次數也不同（x5 對 x1～2），不能拿來判哪個好。

### 2026-12-28 v0.4.14 名次改全榜、加三個賽事、預算 100
- standings.py：`non_metac_standing` 換成 `full_standing`＝官方 rank／未排除的筆數（`exclusion_status` 0），行格式 `第 a/b` 不變、拿掉「（全榜第 N）」。真榜對過：Market Pulse 89/378（舊口徑 66/278）、正賽 514/1061、MiniBench 33228 258/728 [V]。只有 Market Pulse 有真人，另兩個榜全是 bot，名次不變 [V]。
- `precheck.TOURNAMENTS` 加 Market Pulse 27Q1（`market-pulse-27q1`＝33235，01-03 開）、FutureEval Spring 2027（33232，01-25 開）、Animal Futures（33016，無 slug，18 題開放、全是支援題型 [V]）；三個都算 main。27Q1 與 Animal Futures 有接榜。
- `ANTHROPIC_BUDGET_USD` 90 -> 100（repo variable）。本期 06:30Z 已記帳 $46.37；MiniBench 實花約 $0.5–0.7／題，高於配速估的 $0.36 [V]，本期會很緊，靠配速降檔。
- 測試：258 passed、1 failed（既有 test_fallback_is_charged_to_the_openai_ledger）[V]。沒驗：新賽事真的送出預測，要等 11:30Z 後的新 run。
- 副業看板（~/.claude/pm/board）同步：MiniBench 新輪沒結算時顯示上一輪名次；27Q1／Animal Futures 有名次才上板。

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
