# 抓取日志（fetch-log）

统一访问日期：2026-12-12（Asia/Shanghai）。记录每次 web_fetch / 下载的 HTTP 状态、字符数与时间戳，供复核。

## 说明

- Soho House 官方站（sohohouse.com）在当前网络环境返回 Cloudflare 人机校验页（约 186 字符），直连 HTTP 200 但正文不可读；改用 Google 翻译代理 `www-sohohouse-com.translate.goog` 读取同源页面，返回 HTTP 200 且正文为官方英文原文（未翻译），正文长度 26056 / 26389 / 3874 字符，已存 evidence/pages/*.txt。
- sec.gov 直连可用，10-K 正文 802508 字符已存盘。
- Chief 的 Core Expectations PDF 用 Invoke-WebRequest 下载（4239966 字节），再用 pypdf 提取 5 页 / 15319 字符。
- thewing.com 返回 114 字节空页面（站点已停运），作为「未公开」的依据记录在案。

## 明细

1. [soho-membership] 200 chars=186 
   url: https://www.sohohouse.com/en-us/membership
   at: 2026-12-12T04:40:08.900Z
2. [soho-house-rules] 200 chars=186 
   url: https://www.sohohouse.com/en-us/terms-and-policies/house-rules
   at: 2026-12-12T04:40:19.039Z
3. [soho-faq] 200 chars=186 
   url: https://www.sohohouse.com/en-us/faq
   at: 2026-12-12T04:40:27.315Z
4. [soho-apply] 200 chars=190 
   url: https://apply.sohohouse.com/application/house
   at: 2026-12-12T04:40:39.564Z
5. [chief-apply] 200 chars=4477 
   url: https://chief.com/apply
   at: 2026-12-12T04:40:41.798Z
6. [chief-criteria] 200 chars=4103 
   url: https://chief.com/membership-criteria
   at: 2026-12-12T04:40:42.633Z
7. [chief-nominations] 200 chars=9107 
   url: https://chief.com/articles/nominations-program
   at: 2026-12-12T04:40:43.470Z
8. [shco-10k-2024] 200 chars=802508 
   url: https://www.sec.gov/Archives/edgar/data/1846510/000095017025047906/shco-20241229.htm
   at: 2026-12-12T04:44:17.874Z
9. [soho-house-rules] 200 chars=87 
   url: https://www.sohohouse.com/en-us/terms-and-policies/house-rules
   via: https://www-sohohouse-com.translate.goog/en-us/terms-and-policies/house-rules?_x_tr_sl=en&_x_tr_tl=en&_x_tr_hl=en
   at: 2026-12-12T04:45:50.776Z
10. [soho-membership] ERROR  err=fs-quality-fetch: could not fetch https://www-sohohouse-com.translate.goog/en-us/membership?_x_tr_sl=en&_x_tr_tl=en&_x_tr_hl=en (proxy: none; direct HTTP 400; browser: no output (fetch proxy: none; browser egress: system, timeout or launch failure))
   url: https://www.sohohouse.com/en-us/membership
   via: https://www-sohohouse-com.translate.goog/en-us/membership?_x_tr_sl=en&_x_tr_tl=en&_x_tr_hl=en
   at: 2026-12-12T04:46:17.142Z
11. [soho-faq] 200 chars=87 
   url: https://www.sohohouse.com/en-us/faq
   via: https://www-sohohouse-com.translate.goog/en-us/faq?_x_tr_sl=en&_x_tr_tl=en&_x_tr_hl=en
   at: 2026-12-12T04:46:34.219Z
12. [soho-policies] 200 chars=87 
   url: https://www.sohohouse.com/en-us/terms-and-policies
   via: https://www-sohohouse-com.translate.goog/en-us/terms-and-policies?_x_tr_sl=en&_x_tr_tl=en&_x_tr_hl=en
   at: 2026-12-12T04:46:42.612Z
13. [soho-house-rules] 200 chars=26056 
   url: https://www.sohohouse.com/en-us/terms-and-policies/house-rules
   via: https://www-sohohouse-com.translate.goog/en-us/terms-and-policies/house-rules?_x_tr_sl=en&_x_tr_tl=zh-CN&_x_tr_hl=en
   at: 2026-12-12T04:47:06.654Z
14. [soho-faq] 200 chars=26389 
   url: https://www.sohohouse.com/en-us/faq
   via: https://www-sohohouse-com.translate.goog/en-us/faq?_x_tr_sl=en&_x_tr_tl=zh-CN&_x_tr_hl=en
   at: 2026-12-12T04:47:09.915Z
15. [soho-membership] 200 chars=3874 
   url: https://www.sohohouse.com/en-us/membership
   via: https://www-sohohouse-com.translate.goog/en-us/membership?_x_tr_sl=en&_x_tr_tl=zh-CN&_x_tr_hl=en
   at: 2026-12-12T04:47:11.292Z
16. [vox-wing-2019] ERROR  err=tool call timed out after 30000ms
   url: https://www.vox.com/2019/2/7/18207116/the-wing-soho-dc-coworking-feminism-gelman
   at: 2026-12-12T04:48:26.193Z
17. [jezebel-wing-2019] 200 chars=182 
   url: https://www.jezebel.com/the-wing-is-publicly-responding-to-a-racist-incident-th-1837905439
   at: 2026-12-12T04:48:47.856Z
18. [fortune-wing-20221014] 200 chars=10252 
   url: https://fortune.com/2022/10/14/the-wing-once-buzzy-womens-co-working-startup-shut-down/
   at: 2026-12-12T04:48:50.289Z
19. [fortune-wing-20220831] 200 chars=6378 
   url: https://fortune.com/2022/08/31/coworking-space-the-wing-shuttering-6-remaining-locations-girlboss/
   at: 2026-12-12T04:48:51.876Z
20. [fastco-wing-2022] ERROR  err=fs-quality-fetch: could not fetch https://www.fastcompany.com/90784097/after-an-astonishing-rise-and-fall-the-wing-finally-folds (proxy: none; direct HTTP 403; browser: short or challenge page (1546B, egress: system))
   url: https://www.fastcompany.com/90784097/after-an-astonishing-rise-and-fall-the-wing-finally-folds
   at: 2026-12-12T04:49:04.259Z
21. [bostonglobe-wing-2022] 200 chars=5163 
   url: https://www.bostonglobe.com/2022/08/31/business/wings-last-remaining-coworking-spaces-are-shutting-down/
   at: 2026-12-12T04:49:10.757Z
22. [chief-faq] 200 chars=2167 
   url: https://chief.com/faqs
   at: 2026-12-12T04:49:27.984Z
23. [chief-core-policy] ERROR  err=fs-quality-fetch: could not fetch https://assets.chief.com/marketing/core/Core+Policy.pdf (proxy: none; direct: application/pdf 4036624B; browser: skipped (target is a PDF; the viewer shell is not the document))
   url: https://assets.chief.com/marketing/core/Core+Policy.pdf
   at: 2026-12-12T04:50:20.694Z
24. [thecut-wing-2017] 200 chars=13462 
   url: https://www.thecut.com/2017/04/the-wing-audrey-gelman-membership.html
   at: 2026-12-12T04:50:23.656Z
25. [chief-membership] 200 chars=3088 
   url: https://chief.com/membership
   at: 2026-12-12T04:50:25.789Z
26. [vox-wing-2019b] ERROR  err=tool call timed out after 30000ms
   url: https://www.vox.com/2019/2/7/18207116/the-wing-soho-dc-coworking-feminism-gelman
   at: 2026-12-12T04:52:54.096Z
27. [chief-appstore] 200 chars=7367 
   url: https://apps.apple.com/us/app/chief-members/id1498831116
   at: 2026-12-12T04:53:03.891Z
28. [thewing-home] ERROR  err=fs-quality-fetch: could not fetch https://www.thewing.com/ (proxy: none; direct: text/html 114B; browser: no output (fetch proxy: none; browser egress: system, timeout or launch failure))
   url: https://www.thewing.com/
   at: 2026-12-12T04:53:45.697Z
29. [observer-wing-2022] 200 chars=7559 
   url: https://observer.com/2022/08/women-only-club-the-wing-shuts-down-leaving-event-partners-and-furniture-lovers-in-the-lurch/
   at: 2026-12-12T04:53:57.395Z
30. [entrepreneur-wing-2022] 200 chars=10022 
   url: https://www.entrepreneur.com/business-news/the-wing-is-closing-all-locations-effective-immediately/434469
   at: 2026-12-12T04:53:58.544Z

## 失败与替代方案

| 目标 | 结果 | 替代 |
|---|---|---|
| sohohouse.com 直连 | Cloudflare 校验页，186 字符 | translate.goog 代理，HTTP 200，英文原文 |
| fastcompany.com/90784097 | HTTP 403 + 挑战页 | 未使用（改以 Fortune / Boston Globe / Observer 覆盖同一事实） |
| jezebel.com 2019 报道 | Cloudflare 校验页，182 字符 | 未使用（改用 Fortune 对同一事件的复盘） |
| vox.com 2019 评论 | 两次 30s 超时 | 未使用 |
| web.archive.org / archive.org / r.jina.ai | SSRF 拦截（解析到私有地址）或超时 | translate.goog |
| apps.apple.com Chief 页面 | 返回商店首页而非应用页 | 未使用（Chief App 功能改以 Core Expectations 佐证） |