# forecast-bot — BACKLOG

> 只放還沒做完的事，做完就刪；收工紀錄寫進 commit message。
> **備忘在 `BACKLOG-NOTES.md`**（已裁決別回鍋、開工必知的坑）：動畫面、文案、流程或提建議之前，先用關鍵字搜那檔。
> 舊的收工紀錄在 `BACKLOG-ARCHIVE.md`，只存不再寫。

## 待辦

- 🔴 待辦：每題實花沒回到 $0.25——01-02 週檢量到約 $0.59（12-26～01-01 花 $47.54／新交 81 題，週內先 lean 後 minimum）。先分出 minimum 那幾天的每題實花，還是高就改估價常數。
- 🔴 待辦：本期額度剩 $18.50、預估 01-10 見底，早於 01-12 重置。01-12 前 Spring 2027 若開題會撞到；要不要先把每輪上限壓低，下一個開工的 session 判。
  - 01-02 對帳單頁：這筆額度實際剩 $26.49／$100（01-12 到期），本機記帳少算 $7.99；額度 bot 以外也會扣，所以 bot 實花 ≤ $73.51。本機記帳仍高估，見底日比 01-10 晚；bot 照本機記帳停會提早停。校估價常數時拿這組數字當第二個校準點。
- 🟡 待辦 01-12 額度重置後：看題量，題少、額度有剩再把上限調回 10。5 與 10 只有很弱的數據，見下一條。
- 🔴 待辦：ACX/Metaculus 2027（獎池 $10,000，官方文說 AI agent 可領獎，「2027 年初」開）頁面還沒建，建好就加進 TOURNAMENTS；她個人要不要用真人帳號報，先問。
- 🔴 待辦 01-25 前：Spring 2027 換季＝standings 的「正賽」33121 與停損、`CURRENT_AI_COMPETITION_ID`、參賽表單（每季必填，LLM 額度在同一張表申請；資格見 `BACKLOG-NOTES.md`「開工必知的坑」）都要跟。33232 現在有一題 [PRACTICE]，bot 會答。
- 01-03 Market Pulse 27Q1 開賽後再看一次 bot 能不能領獎（判準見 `BACKLOG-NOTES.md`「收錄判準」）。
- v0.3.0 OpenAI：剩：校正 `O_*` token 假設（Usage 頁 472K tokens／153 requests 可當起點）。
- 45 天內要有 commit（公開 repo 排程 60 天停用）。
- 沒做：effort medium -> high（研究／預測）。沒乾跑驗過，失敗會靜默走 openai 備援，不在沒人看的時候改。
- 沒做：庫內 `retry_with_exponential_backoff` 對 405 的重試（decorator 在 metaculus_client `_post_question_prediction`，要 monkeypatch 內部；每次 post 仍白等 ~2 分鐘）。post 前預檢 close_time 已過也沒做（scheduled_close_time 可能不等於實際）。
- 沒驗：備援真觸發。

### v0.2 清單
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

## 🟡 已知小瑕疵

- README Technical 段除了止血那段，其餘仍有 v0.1.1 以前的描述，沒逐條對過 code；下次動 README 時順手對。
- 🟡 log 沒印每題搜尋次數（budget.py:514 已讀到 web_search_requests，只是沒印）。
- 🟡 數值題尾巴候選：numeric 只標準化一次；評估能否關掉 SDK 自動補尾。user 未拍板。
- 5.1% 尾巴＝SDK 不是 bot 判斷：forecasting_tools numeric_report.py:451-462 開放邊界補 (P10/2)/(100+P90)/2 點＋558-570 `_standardize_cdf` 加 0.1% 底；aggregate 後 publish 再跑一次＝每次 +0.04（5.04→5.08→5.12）。NVIDIA GM 中位 71.7 對結果 71.5，輸在 >73 押 12.4%、社群夠尖。
- 題目頁「My Prediction」0.1% 窄峰那列：本 code 產不出（agent 模擬 cdf_size 21–201 尾巴恆 ≥5.04%），且頁面寫 0 updates。推測是頁面編輯器的顯示、不是交出的預測；真正交出的＝「(previous)」列。沒 Metaculus token 查 forecast history 未結案。
- 測試：`.venv/bin/python -m pytest -q`＝新舊共 1 FAIL：`test_split_provider::test_fallback_is_charged_to_the_openai_ledger`，stash 掉本輪改動一樣紅＝既有的（測試寫死 2026-10-13 的花費，今天 11-15 已落出 Anthropic 重置日 1 號起的週期，period_spent 讀到 0.0）；沒修、不屬本輪。未跑真 API dry-run（standings 的新 board 只有 fixture 驗）。
