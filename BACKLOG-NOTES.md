# forecast-bot — 備忘

> 已裁決的事與踩過的坑。下次動同一塊沒讀會重犯或重提的，寫這裡；還沒做完的事在 `BACKLOG.md`。

## 已裁決，別回鍋

- user 裁決（2027-01-01）：放棄 AskNews，不申請、不接。原因：註冊頁只收公司或學校信箱，Google 與 GitHub 登入都進不去。code 內既有的 AskNews 分支沒設金鑰就不會跑，不用動。
- user 裁決（12-28）：`ANTHROPIC_WEB_SEARCH_MAX_USES` 10 -> 5（13:26Z 設、讀回 5 [V]）。變數在 job 起跑時讀，跑中的 52285503276（11:28Z 起）仍是 10，約 16:30Z 接力的下一班才生效。
- user 裁決（12-28）：放棄 Haiku。研究段固定 Sonnet x5，不做 Sonnet x5 對 Haiku x10 的成對比較，之後不再重提。code 內預設（budget.py `ANTHROPIC_RESEARCH_MODEL`）仍是 haiku-5-5，repo variable 蓋著、沒動；刪掉該 variable 會退回 Haiku。
- user 裁決（12-28）：名次一律跟全榜所有人比，不要只跟 bot 比；站內其他比賽也去參加；每月 $100 API credit 全給 bot。
- user 裁決：換 5.6 代 model。預測預設 `claude-opus-5-6`（budget.py）；研究 repo var `ANTHROPIC_RESEARCH_MODEL` 改 `claude-sonnet-5-6`（code 內預設仍是 haiku-5-5，沒動）。
- user 裁決（12-09）：多跑 Metaculus、每月預算 $90（當時 promo 剩 $52.34／$100，12-15 08:00 到期）。
- 12-02 user 拍板 `ANTHROPIC_BUDGET_USD` 80 -> 90。算過：每題約 $0.35，仍是 minimum（lean 約 $0.43）；作用是月底不被 $80 擋停，不是加回預測次數。下一個 job 起生效。
- 同日改對齊 promo 週期（promo 每月 12 號 offset、用不完作廢）：`ANTHROPIC_CREDIT_RESET_DAY` 1 -> 12、`ANTHROPIC_BUDGET_USD` 90 -> 60（≈剩餘 promo $63.19 留一點）。period_start 變 11-12，本機帳從 0 起算（state.period_spent 不同期回 0）。配速估：10 天、n=40/賽事、每題約 $0.74 -> standard（3 次）。
- 改判 12-09：每期 90、12-12 不改 95（見 12-09 條）；Console org 月上限 $150：user 12-02 已改（沒驗）。
- user 裁決：研究段 Haiku 改 Sonnet。只動 repo variable：`ANTHROPIC_RESEARCH_MODEL=claude-sonnet-5-5`（12:48Z 設）。沒改 code、沒 bump。
- 判決：預測策略不調，等 MiniBench 33169（11-16～12-04）結算後只看 Claude 時代題再判；每題平均 < -10 才算有問題 [G 門檻]，屆時先動研究端（搜尋次數／Sonnet），不動預測次數／effort／clip。
- 已做（v0.4.10）：user 拍板停損改看 Claude 時代每題平均 peer score（見 v0.4.10 條）；score_data 已接。
- user 10-26 裁定：MiniBench 不准停。觸發＝`runner.unusable(r)`：有 `stopped`／`skipped_budget` outcome，或 fatal failed，或 probe fatal（連 non-fatal failed 也搬）。一般單題失敗不觸發（照計數）。

## 📌 開工必知的坑

- LLM 補助 Spring 2027 起改看名次（官方 resources 頁，01-01 讀）：本季任一輪 MiniBench 或上一季正賽前 5% 才有資格，發完為止；舊的「開源約加倍」已不在頁面上。01-01 名次：正賽 432/1267（前 5% 約第 63 名）、MiniBench 33228 256/729（約第 36 名）。
- repo 維持公開的實際理由是 Actions 免費：12 月約 44,700 分鐘，私人 repo 每月只有 2,000 分鐘。
- 收錄判準：賽事條文或 `bot_leaderboard_status` 讓 bot 上榜領獎才加。27Q1 頁面條文寫 bot 可領獎，但欄位現在是 exclude_and_show（還沒公開），01-03 開賽後要再看一次。其餘有獎金的（Metaculus Cup、Flucasting、POTUS、Labor Hub、Democracy Threat、Climate、Sagan、OWID、Midterms、AI Pathways、ACX 2026）都是 exclude_and_show、條文沒說 bot 可領獎（Labor Hub 明寫不行），沒加 [V]。
- 一人一次：Market Pulse 與 Animal Futures 她個人帳號不可再報。
- Animal Futures：時間平均計分（peer_tournament），bot 答一次＋截止前重答，中途不更新。領獎條件＝三題長期題至少兩題在「大半個賽期」有有效預測；從 12-28 算到 07-01 佔 48%、算到 2028-01-01 佔 65%，官方算到哪天沒寫 [I]。
- 換輪 SOP：slug 換到新一輪時，把剛關的那輪 id 加進 `MINIBENCH_PAST`（或設 repo var）[I]。
- 停損統計跨 5.5／5.6 沒切界線：正賽 Claude 時代的 n 從這天起是兩代混算。
- 已知：precheck `pacing_lines` 題數只算未預測題、沒算重答題（runner 有算），配速行可能比實跑樂觀一點。OpenAI 路徑免費額度用完時新題可被延後、重答題（≤12h 截止）照付費 minimum 跑——延後不算預算不足，沒改。
- 已知：precheck 仍把「只剩臨截止題」算有工作（job 會起、不花 LLM、log 短）；closed 題下輪若仍 open 會再試一次。
- 已知盲點：本機記帳看不到同 org 其他流量（Playground、別支 key 吃同一份免費額度）；Test Bot 與 tournament 同時跑 `.state` 互蓋（v0.2.0 就有）；美元 stop 會連免費的 forecast 一起停（research 付費是唯一花費來源）。
- 已知盲點：本機記帳看不到同 org 其他用量（Console、別支 key）；本期 10-13 起若已有花費，`ANTHROPIC_BUDGET_USD` 要先扣掉。403 PermissionDenied 沒列 fatal（會當普通失敗＋探測）。
- 重試被跳過的題：把 MAX_QUESTION_FAILED_RUNS 調高；沒有「清單歸零」按鈕，題目截止後 prune 自動清掉。

## 週檢與成績紀錄（排程寫這裡，新的放最上面）

### 週檢 2027-01-02（併進特助週檢，不推播）
- 「Forecast on tournament questions」12-26 起 60 筆：success 32／failure 0／cancelled 27／跑中 1；12-26～01-01 每天都有成功 run（4／5／5／5／5／4／4）。
- 本週新交 81（32 個成功 run 的「這輪新交」加總，單一 run 內最多 20）、失敗 0、預算不足跳過 0。
- 53158674182（最近成功，01-01 15:27Z 起，v0.4.14）：開放題 1（Spring 2027 的 [PRACTICE] 一題，已預測）；Fall 2026、MiniBench、Market Pulse 都 0。抓題偶發 HTTP 429（Animal Futures、Spring 2027），另一邊照跑。
- Anthropic 本期（12-12 起、2027-01-12 重置，本機記帳）$81.50／$100、剩 $18.50；配速 minimum（1 次，估 $0.25／題）；預估見底 2027-01-10，早於重置日兩天。
- 本週花 $47.54（上週讀數 $33.96）／新交 81 題＝每題約 $0.59，沒回到 $0.25；週內配速先 lean 後 minimum，哪天換的沒逐筆對。
- 成績：正賽 504/1270；Claude 時代已結算 66 題、每題平均 +5.88（舊時代 39 題 −7.15）。MiniBench 33228 結算 59 題、平均 +2.84。Market Pulse 26Q4 n=21 平均 +8.03。無 fatal、無停損。
- 判斷：有一件（見底日早於重置日）。現在沒有開放的正賽題，01-12 前 Spring 2027 開題才會真的撞到；不動設定，記在 BACKLOG 待辦。帳已校準，不要截圖。
