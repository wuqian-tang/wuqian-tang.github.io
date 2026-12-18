# 个人主页进度与维护规范

更新日期：2026-12-18。本文用于继续维护当前网站；以后开始更新前，先阅读本文，再检查实际仓库和线上内容。

- 网站：[wqtang.com](https://wqtang.com/)
- 公开仓库：[wuqian-tang/wuqian-tang.github.io](https://github.com/wuqian-tang/wuqian-tang.github.io)
- 发布分支：`master`；GitHub Actions 只发布 `site/`。
- 用户已授权上线、公开网页仓库和继续修改当前网站。原始个人资料仓库保持 private。

## 合并 Recap 与完整 Feedback（2026-12-18，最新）

- 用户已批准新版合并方案，并补充两个链接之间也加中点。Introduction to Programming 改为与其他课程相同的教师／系所段落：`Prof. Yu-Guang Chen · Department of Electrical Engineering · [Vibe Coding I Recap] · [Vibe Coding II Recap]`。取消独立资源行和单独 Feedback 入口；两个中点均沿用行首隐藏规则，新分页与原字号／颜色保留，无 CSS／JS 修改。
- 新版原件 I 为 9 页，II 为 11 页；分别附上对应完整三页问卷，公开合并版共 12／14 页。原横版与 A4 竖版尺寸、旋转、文字和全部评语保留，26 页逐页文字及渲染像素均与来源一致；没有栅格化或拉伸。新增 Activity Recap／Student Feedback 两级入口，原 Slide 书签嵌套保留；完整问卷分别从第 10／12 页开始。
- 两个公开 recap 网址保持，仅更换 PDF 字节和 manifest 中的两条来源记录；旧两份 standalone feedback 文件与网址原字节保留。私人 Teaching 目录保存新原件、`Recap_with_Feedback_..._ZH_EN.pdf` 合并版和完整原问卷；旧 8／11 页原件转存 `Archive/2026-12-18_Before_Recap_Update/`，摘要相同。原 20 页 instructions 沿用私人归档。
- session_materials 增加明确的布尔字段 feedback_included=true，必须提供 recap_url，且不可另提供 feedback_url／slides_url；默认旧分开资源与 session_feedback 行为仍受测试保护。14 个测试方法先出现 21 个预期失败，实现后全部通过，构建／精确白名单通过。公开目录仍 334 份、manifest 286 条；仅首页与两个 recap PDF 改变，331 份其他公开文件、CV、Research、论文、News、其他五门课、CSS／JS 均保持。
- 本轮验证见 `preview/merged-vibe-recaps-validation.json`；截图为 `preview/merged-vibe-recaps-{390-dark,1440-light}.png`。320／390／768／1440px 深浅色八组 Chromium 模拟通过，桌面两链接与教师／系所同行，手机自然换行；字号、字重、颜色与既有 Student Evaluations 相同，三处中点只有在同行时显示。两组共四次真实 PDF 新分页／HTTP/MIME/SHA 核验、七次连续调整窗口宽度及无 JS 的合并版新分页通过，无溢出或脚本错误。已查看手机／桌面截图和合并边界的问卷页。独立只读复核无 Critical／Important／Minor 或保留事项；另独立运行 14 个测试、build/allowlist，并比对 26 页全部渲染／文字／尺寸及书签，均通过。网页提交 31d3dff 与私人资料提交 ae2286f 已分别推送 master／main，Pages run 50236775083 build／deploy success。匿名线上首页、两份合并版与两份旧问卷共五份均 HTTP 200、MIME 正确且等于本地字节；合并版 12／14 页及书签核对正确，旧问卷摘要不变。线上 390px 深色／1440px 浅色、四次 PDF 新分页／SHA 核验、七次调整宽度与无 JS 的合并版入口复测通过。GitHub blob 核验六份私人新原件／合并版／历史原件字节后，才清理根目录两份完全重复的新版来源；全部私人归档保留。上述浏览器检查属于 Chromium 模拟。

## 精简 Teaching 活动入口（2026-12-18）

- 按用户批准的完整方案，移除 Introduction to Programming 的 Course Website 入口，资源行改为 `[Vibe Coding I] [Feedback] · [Vibe Coding II] [Feedback]`。活动名称直接打开对应 Recap，悬停提示 View activity recap；Feedback 对应同一活动的完整三页问卷。四份 PDF 网址与字节均沿用，无新增或删除文件。
- 两个活动各自的名称链接与 Feedback 在同一 nowrap lead 中，组间中点沿用既有 inline-flow，手机换行时隐藏行首中点。原有字号、颜色、新分页、完整无障碍名称与学期提示沿用；其他课程、所有 CV、新闻、论文、Research、CSS／JS 及 manifest 保持。
- 调整现有 Recap 行为测试，先出现名称尚未作为链接的预期失败，再实现；12 个方法与构建／白名单检查通过。320／390／768／1440px 深浅色八组 Chromium 模拟通过，活动／问卷成组、无横向溢出或孤立中点，两组八次真实 PDF 新分页与原摘要核验、无 JS 活动链接均通过。公开目录仅首页改变，其余 333 份文件逐字节相同。
- 验收记录 `preview/compact-vibe-links-validation.json`，截图 `preview/compact-vibe-links-{390-dark,1440-light}.png`。网页提交 09f8fd1 已推送 master，Pages run 50231902482 构建与部署 success；正式首页与四份 PDF 均 HTTP 200、MIME 正确且逐字节等于本地。线上 390px 深色／1440px 浅色复测通过，包括八次 PDF 真实新分页／摘要核验、活动与 Feedback 同行、无行首中点或溢出，以及无 JS 的活动链接。

## Vibe Coding 活动回顾（2026-12-18）

- 按审核方案，将 Introduction to Programming 的公开资源行改为 `[Course Website] · Vibe Coding I: [Recap] [Feedback] · Vibe Coding II: [Recap] [Feedback]`。两份新 Recap 分别为 8／11 页，原始 PDF 字节不变；第一份活动日期 Nov. 30, 2026，第二份 Dec. 17, 2026。完整两份三页 Feedback 及稳定网址均保留。
- 新网址为 `files/teaching/2026-fall-introduction-to-programming-vibe-coding-{i,ii}-recap.pdf`，私人原件采用 `Teaching/2026_Fall_NTHU_Introduction_to_Programming/Recap_2026_Fall_NTHU_Introduction_to_Programming_Vibe_Coding_{I,II}_EN.pdf`。旧 20 页 Vibe Coding II instructions 从公开目录与 manifest 移除，其私人 `Slides_..._II_EN.pdf` 完整保留；没有修改原 PDF 或问卷评语。
- session_materials 增加可选 recap_url，顺序为 Recap / 可选 Slides / Feedback，沿用本地 PDF 路径验证、无障碍名称、新分页与现有排版。两项新增测试先出现 15 个预期失败，实现后 12 个方法全部通过；原有 Slides 与旧 feedback 渲染测试继续通过。
- 公开文件 333 → 334，manifest 285 → 286。原有公开文件仅首页改变、旧 slides 移除，331 份其他文件逐字节保持；两份 Feedback、所有 CV、新闻、论文、Research、其他五门课程、项目页、sitemap、CSS／JS 均保持。私人基线 CV／Teaching 共 16 份文件摘要不变。后续替换 recap 时保留完整原件、同步 manifest 与来源摘要，不将活动回顾当成课程评量或助教奖。
- 本轮验收记录为 `preview/vibe-recaps-validation.json`，截图 `preview/vibe-recaps-390-dark.png` 与 `preview/vibe-recaps-1440-light.png`。320／390／768／1440px 深浅色八组 Chromium 模拟通过，无横向溢出、行首孤立分隔符或脚本错误；两组桌面／手机共八次真实 PDF 新分页、HTTP/MIME/SHA 校验，以及无 JS 的 Recap 新分页均通过。旧公开 slides 在本地与线上均 HTTP 404。独立只读复核无 Critical／Important／Minor 或保留事项，另独立运行 12 个测试与构建均通过。网页提交 020f2cc 与私人资料提交 f5178a7 已分别推送 master／main；Pages run 50203808294 build 19 秒、deploy 17 秒，均 success。匿名线上首页与四份 PDF 共五份均 HTTP 200、MIME 正确且字节等于本地；390px 深色与 1440px 浅色共八次真实 PDF 新分页／摘要校验、无 JS 的 Recap 新分页复测通过。两份私人 Recap 又经 GitHub blob 原字节核验后，才清理根目录两份完全重复的来源 PDF；私人归档与完整原件保留。上述浏览器检查属于 Chromium 模拟。

## Trinity / ICLR 2027 与 Vibe Coding II（2026-12-18）

- 用户已确认新版方案并授权执行、两个仓库同步和上线。Trinity 从 P1 预印本转为 C21 / ICLR 2027 / To appear，仍在 More；RTLREX、TAPCO-G 显示编号依次改为 P1、P2，其余 C/J 编号沿用。内部 id p1/p2/p3 是稳定网址标识，不随显示编号改变，避免旧网址指错论文。Research Interests 的数据、生成 HTML、文字、href 与顺序逐字节保持；四篇 Selected 与 21 篇 More 保持。
- 删去原十月 Trinity 预印本 News，在顶部加入 Dec 2026 / `Our paper Trinity has been accepted to ICLR 2027.`，资源 Project / arXiv / Code，内部日期为邮件日期 2026-12-17；News 仍八条。录取依据为用户提供的通知，会议全名与 Apr. 26–30, 2027 经 https://iclr.cc/Conferences/2027 核对。尚未补未经核验的 OpenReview、DOI 或展示类型。
- 主页与项目页共享 p1 引用，改为 @inproceedings / trinity2027 / International Conference on Learning Representations / 2027 / note=To appear。项目状态、摘要与分享摘要同步为 ICLR 2027 已录取；保留现有 arXiv v1 PDF 和 datePublished 2026-10-04，不将录取日当成正式发表日。科学内容、配图、分享图片、版式和脚本沿用。
- 两套 Full CV 各自原稿修改：Conference Papers 顶部加入 C21，Preprints 移除原 Trinity 并将两篇改为 P2/P1；其余章节及论文记录归一化比较相同。两套均编译两次、保持四页，公开仍 25 篇，私人 24 篇；无 Overfull 或缺字警告，原联系方式及私人／公开差异保留。三个公开 CV 字节相同，LaTeX 包与 Website_Preview.zip 中现用 CV 同步；两页冻结归档与 Original 原字节保持。
- Introduction to Programming 继续为 Fall 2026 / Prof. Yu-Guang Chen / Department of Electrical Engineering。新增独立资源行 `[Course Website] · Vibe Coding I: [Feedback] · Vibe Coding II: [Slides] [Feedback]`；第一份完整问卷及原网址保留。第二次资料为 20 页投影片与完整三页匿名问卷，私人原字节归档在 Teaching/2026_Fall_NTHU_Introduction_to_Programming/，公开为 files/teaching/2026-fall-introduction-to-programming-vibe-coding-ii-{slides,feedback}.pdf。没有截取、压缩、改写或删评语，首页不列评分；已在两仓库推送与线上核验后清理根目录两份完全重复的来源文件，私人归档和公开 PDF 均完整保留。
- session_materials 使用显式 session / terms / feedback_url / 可选 slides_url，拒绝空或不完整数据、非匹配学期、外部／穿越／缺失／非 PDF 路径；旧 session_feedback 行为保留，两种字段不能并存。新增行为测试先出现 31 个预期失败，五个旧测试继续通过；实现后十个方法全部通过。原有另外五门课的生成 HTML 原字节保持。复用既有 inline-flow 和课程字号，不改 CSS／JS。
- 资料日期与 sitemap 同步为 2026-12-18；公开文件 331 → 333，新增两份教学 PDF，旧文件只有首页、sitemap、Trinity 项目页与三份 CV 改变，其余 325 份原字节保持。manifest 283 → 285，仅新增两份 PDF 与刷新三份 CV 摘要。验证记录为 preview/iclr2027-teaching-validation.json；计划与规范见 docs/superpowers/{plans,specs}/2026-12-18-iclr2027-teaching*。320／390／768／1440／2560px 深浅色十组 Chromium 模拟通过；新旧三份教学 PDF 共六次真实新分页与 HTTP/MIME/SHA 校验、两组主页与项目页共享 BibTeX 实际复制、C21/P1/P2 标签与原锚点、More、News 替换、项目状态、无 JS 的 PDF 和原生引文均通过；没有横向溢出、行首孤立分隔符或脚本错误。已查看手机／桌面资源行、论文条目及四页 CV。独立只读复核无 Critical、Important、Minor 或保留事项；复核者独立运行十个测试与 build/allowlist 均通过。网页代码提交 eb21eb1、私人资料提交 3ff9a9b 已分别推送；Pages run 50196531645 的 build 19 秒、deploy 24 秒，均 success。正式首页、sitemap、项目页、三份 CV、新旧三份教学 PDF 共九份均 HTTP 200、逐字节等于本地，PDF MIME 与 4／20／3 页数正确。390px 深色／1440px 浅色线上原锚点、News、资料分组、六次 PDF 新分页／摘要校验、主页和项目页实际引文复制、无 JS 链接／引文复测通过。上述窗口与主题检查属于 Chromium 模拟。后续待 OpenReview 公开时核验并补链接；收到 camera-ready 后再更新 PDF，正式出版后再核对 To appear 与引文。

## 移除 ISPD Contest 奖项（2026-12-06）

- 用户要求从网页删除 ISPD Contest。已从 Awards → More 删除 Second Place, ISPD Contest（ispd-2026）；主列表 9 项沿用，More 24 → 23 项，其余记录与倒序保持。
- 移除公开独立图库、证书 PDF、JPEG 来源与 WebP 预览，并从公开资产清单和生效的旧网址转址表删除对应记录；首页媒体注册与 sitemap 随构建去除该奖项。content/image-previews.json 属于历史优化报告，旧维护记录也保留，均不会发布为网页内容。
- 更新日期为 2026-12-06，页脚自动变为 Updated December 2026。CV、私人获奖原件、About 获奖统计及其他栏目数据沿用；本次只移除公开网页中的该奖项。核验仅删除该奖项与更新日期，其他 profile 栏位完全一致；公开文件 335 → 331，删除该奖项四份文件，仅首页、404 转址与 sitemap 改变，其余 328 份原字节保持。390px 深色／1440px 浅色 Chromium 预览确认 9 项 Selected、23 项 More，More／Less、排版与脚本正常。构建／公开清单及 diff 检查通过，记录见 preview/remove-ispd-validation.json。提交 eb1f14a 已推送；Pages run 47627088540 的 build 18 秒、deploy 22 秒，均 success。正式首页、sitemap 与 404 页均 HTTP 200、逐字节等于本地；已删除的独立图库及三份证书资产均返回 HTTP 404，确认不再发布。

## Introduction to Programming 专场问卷（2026-11-30）

- 用户确认公开 session-questionnaire (5).pdf 的完整三页，包含全部匿名回覆；不是只公开第一页摘要。已核对课程为 Introduction to Programming，11510EE231001，Fall 2026，教师 Prof. Yu-Guang Chen，Department of Electrical Engineering。问卷主题为 Special Session on Vibe Coding，74 / 110 回覆；首页只增加资源链接，不列评分、图表或额外段落。
- Teaching 对应课程原教师／系所行的 Course Website 后增加 [Session Feedback]，沿用同一 inline-flow 分组、点分隔、窄屏换行与既有字体。新链接用 aria-label / title 标明 Vibe Coding 和 Fall 2026；PDF 新分页打开，noopener noreferrer，无下载按钮。其余五门课和五个 Student Evaluations 沿用。
- 完整 PDF 原字节归档至私人 Teaching/2026_Fall_NTHU_Introduction_to_Programming/Questionnaire_2026_Fall_NTHU_Introduction_to_Programming_Vibe_Coding_ZH_EN.pdf，并在私人 README 增加 Teaching 目录。公开地址 files/teaching/2026-fall-introduction-to-programming-vibe-coding-feedback.pdf，61,387 bytes，3 页，SHA-256 211c581e5fc444a7157a8a99e5fb278487c51c4682343767c4c7154001ecf9c1。没有删页、改评语、重新导出或压缩。两个仓库推送与线上核验完成后，已清理外层完全重复的来源文件，私人归档与公开副本均完整保留。
- 渲染器新增可选 session_feedback {url, terms, session}，拒绝外部／穿越／缺失／非 PDF 路径、空专场名称和不匹配学期；复用现有课程链接样式，不改 CSS 或 JS。scripts/test_session_feedback.py 的五个测试涵盖实际渲染、新分页标签、18 个无效资料案例及既有可选行为；先观察新能力缺失时的失败，再验证通过。独立复核发现显式空对象被忽略，已区分栏位缺席与无效对象，并以回归测试核验。既有课程渲染原字节保持。
- 资料日期与 sitemap 为 2026-11-30，页脚仍为 Updated November 2026；25 篇论文、CV、News、奖项、所有既有 PDF 与样式／脚本保持。公开目录 334 → 335，仅新 PDF、首页和 sitemap 有变化，原有 332 份其他公开文件保持原字节。公开资产 manifest 285 → 286。
- 320／390／768／1440px 深浅色八组 Chromium 模拟检查通过，链接字体一致、无孤立行首分隔符、无横向溢出；实际 PDF 新分页、HTTP／SHA 和禁用 JS 的原生链接检查通过。验证记录见 preview/session-feedback-validation.json。计划与确认范围见 docs/superpowers/plans/2026-11-30-session-feedback.md 和对应 design。私人归档提交 c9e1c95 与网页提交 177be14 已分别推送；Pages run 46404744203 的 build 19 秒、deploy 17 秒，均 success。正式 HTTPS 首页、sitemap 和完整三页 PDF 均 HTTP 200、逐字节等于本地，PDF MIME 为 application/pdf；390px 深色／1440px 浅色线上新分页、字体、分隔符、无溢出及禁用 JS 原生链接复测通过。以上为 Chromium 模拟，不等同于实体设备检查。

## Recent News 精简 CAD Contest 资源（2026-11-25）

- 用户要求仅移除现有 ICCAD 2026 CAD Contest 获奖 News 的 Department，资源为 [Certificate] [Official]。正文、Nov 2026 日期与八条 News 的顺序保持；Awards → More 与独立图库仍提供 Department。
- profile.updated 与 sitemap 更新为 2026-11-25，页脚仍为 Updated November 2026。所有论文、CV、证书、样式及脚本沿用。构建和公开清单检查通过；主页资源与来源数据核对一致。 提交 c8b9be4 已推送，Pages run 45535865037 的 build 17 秒、deploy 20 秒，均 success。正式首页和 sitemap 均 HTTP 200、逐字节等于本地，线上该条 News 仅有 Certificate / Official。

## Publications 移除年份小标题（2026-11-24）

- 用户确认去掉 Publications → More 中重复的年份小标题。渲染器只移除 2027、2026、2025、2024 四个标题，继续按年份倒序及原有组内顺序输出论文；每篇 venue badge 仍显示会议／期刊与年份。
- 已核对首页恰好等于旧首页删去四个 h3.publication-year 后的结果。25 篇论文的文章内容与次序、四篇 Selected、21 篇 More、编号、BibTeX、CV、图片／PDF、样式及脚本均沿用；334 份公开文件中只有 index.html 改变，其余 333 份原字节保持。README 同步说明不再显示年份分组标题。
- 构建、公开资产清单与 diff 检查通过。390px 手机与 1440px 桌面验证 More 深链接、展开／收起、Less 标签、C20 实际 BibTeX 复制及无横向溢出，无脚本错误。属于 Chromium 视口模拟。提交 6e926ad 已推送；Pages run 45344253345 的 build 26 秒、deploy 17 秒，均 success。正式首页 HTTP 200、逐字节等于本地，确认不再输出年份小标题。

## DATE 2027、Full CV 与 CAD Contest 证书（2026-11-24）

- 用户已审核并授权全部更新。新增 C20 / Beyond Equivalence: Checking Task Completion in LLM-Based Netlist Analysis, Editing, and Optimization，作者顺序为 Ming-Yang Zheng、Yi-Ting Li、Wuqian Tang、Yung-Chih Chen、Chun-Yao Wang，无共同贡献星号。DATE 2027，Dresden, Germany，Mar. 22–24, 2027；列于 More / 2027，显示 To appear，BibTeX note 仅为 To appear。按用户决定，C1 和 C20 不额外加类型标注，C1 原记录及所有既有编号、四篇 Selected 均保持。
- 不新增 DATE News。现有八条消息保留，只在 ICCAD 2026 CAD Contest 获奖 News 的 Official / Department 前加 Certificate；正文和 Nov 2026 日期沿用。Awards → More 同一奖项移除 Materials 占位，改为 Materials: [Certificate] │ Announcements: [Official] [Department]，不增加重复奖项。
- 证书为用户提供的单页英文原 PDF，横向正确，原字节 SHA-256 ea253e7470ab3105f2c6c9feb71de1b1d830b9da702eaf199b18846d73bddeff。五位学生、三位指导老师与官方 Problem A / cada1020 一致。公开地址为 assets/awards/iccad-contest-2026/2026-iccad-contest-certificate-1.pdf；1800 × 1391 WebP 预览为 151,390 bytes。弹窗仅加载 WebP，View Original 新分页打开原 PDF；补建 awards/iccad-contest-2026.html，保留无 JS 查看路径。JPEG 仅作现有图像维护流程的来源，网页展示使用 WebP。
- 本地与公开 Full CV 的 Conference Papers 顶部均加入 C20，只加粗本人姓名，to appear 仍位于末尾句号前。两版均保持四页；公开 25 篇（C20/J2/P3），私人 24 篇（C20/J1/P3）。除新 C20 外，逐节归一化文字与更新前相同；字号、间距、联系方式各自沿用，工作经历完整在第一页，无溢出或缺字警告。三个公开 CV 地址原字节相同，现用申请副本、Full LaTeX ZIP 和预览 ZIP 的 CV 同步；两页归档与历史文件保持原字节。
- 原始决策邮件、匿名七页编译稿及 Overleaf 源码仅在本地 Publications 归档，继续被私人仓库的现有规则排除。在线 Overleaf 克隆需认证；编译来源是本机同一项目的干净副本 bf50e1c，未推断在线最新版，也未编辑原论文。公开资产不含邮件、匿名稿或 Overleaf 源码。新获奖证书加入私人 Awards_and_Honors 年月日目录并随本次私人资料更新推送。
- 资料更新日为 2026-11-24，页脚仍为 Updated November 2026。公开文件 330 → 334：新增证书 PDF、JPEG 来源、WebP 预览与图库页；旧文件仅首页、sitemap 和三份 CV 改变，其余 325 份原字节保持。公开 manifest 282 → 285，只增加三份证书资产并更新三份 CV 的摘要。样式、脚本、Research、About、Teaching 及其他论文与奖项数据保持。
- 验收记录为 preview/date2027-cad2026-update-validation.json：320／390／768／1440／2560px 深浅色十组、C20 与获奖 More 深链接、两次实际 BibTeX 复制、News／Awards WebP 弹窗、原 PDF 与 CV 新分页、图库和无 JS 后备路径均通过，无页面溢出或脚本错误。已查看公开 CV、桌面论文条目、手机深色奖项与证书弹窗。构建、公开清单、JS 语法与 diff 检查通过。浏览器使用 Chromium 模拟，不代替实体设备验收。私人提交 50bf55d、网页提交 6103a5f 已分别推送；Pages run 45340860952 的 build 17 秒、deploy 16 秒，均 success。正式首页、sitemap、三个 CV、证书 PDF／JPEG／WebP 和新图库页共九份均 HTTP 200、逐字节等于本地；线上 390px 手机深色与 1440px 桌面浅色的实际复制、弹窗、新分页、图库及无 JS 后备路径复测通过。

## RTLREX 最新作者稿与 ORCID 更正（2026-11-23）

- 用户已重新提交 arXiv，并授权从 2026_TCAD_Reverse_Engineering 目录取最新 PDF 更新网站。采用 paper_preparation/arxiv_20261123/RTLREX-arxiv-preview.pdf：14 页、7,900,517 bytes、SHA-256 a51eb6eb986a399cabaf14fe635f23b8e826b2540cb1822dc84dac4781c81476。干净版无批注，题名与六位作者顺序保持；独立 verification PDF 原字节相同，latest build 的全部页面文字和渲染一致。
- 已直接验证 PDF 首页 Chun-Yao Wang 的 ORCID 链接为 https://orcid.org/0000-0002-4536-214X，旧误链 0000-0003-4850-8332 已不存在。该文件还包括最新正文与图表修改，整份按作者原字节替换，不在网页维护中改写／重编译论文。
- 稳定地址继续为 https://wqtang.com/files/papers/2026-arxiv-rtlrex.pdf；P2 的资源顺序仍为 arXiv / PDF / Code / BibTeX，新分页行为保留。编号、Selected、初次提交日期、引文、CV、About、样式和导航均沿用。原版可从 Git 历史取得，原论文项目只读，不改其文件或推送其仓库。
- profile 的 PDF 来源更新为 2026-11-23 作者替换稿，并同步公开资产清单的摘要、大小、页数与核验日，不再把该本地文件标为旧 v1。核验时 arXiv 公开记录仍列 v1；网站先提供作者确认的最新文件，不自行推定公开修订号。待新版本公开后可再核对 arXiv 的实际版本。
- 资料更新日为 2026-11-23，页脚仍为 Updated November 2026，sitemap 同步。公开目录共 330 份，只有 RTLREX PDF、首页不可见更新日期和 sitemap 改变，其余 327 份逐字节保持；manifest 仍为 282 项，仅这一份 PDF 的记录更新。维护记录及手机／桌面真实 PDF 新分页、HTTP MIME 和 SHA-256 验证见 preview/rtlrex-pdf-20261123-validation.json。PDF 页面已用 PyMuPDF 检查；浏览器验证新分页和 PDF 响应，不将无界面 Chromium 的内置 PDF 阅读器行为概括为实机验收。

- 网页提交 eb5dcb9 已推送，Pages run 45144996792 的 build 25 秒、deploy 25 秒，均 success。线上首页、sitemap 与 PDF 均 HTTP 200 且逐字节等于本地；已从线上 PDF 再次核对 14 页、正确 ORCID 存在和旧误链不存在。手机／桌面实际新分页与 PDF 完整性复测通过。

## 导航落点与手机顶栏协调（2026-11-21）

- 用户先审核方案后授权实施。线上复现确认：桌面 root scroll-padding 与 section scroll-margin 相加，标题停在约 208px，而顶栏高约 83px；390px 手机合计约 184px，自动跳转还触发顶栏隐藏。深层论文只有 root 留白，因此与栏目落点不同。
- 首页统一只使用 root scroll-padding：实际收起状态的顶栏高度加 1rem；删除首页 section／target heading 的额外 margin。顶栏 ResizeObserver 和窗口 resize 维护实际高度，收起菜单和初始菜单同步必须同步测量，不能等之后的观察器回调再更新，避免直接锚点尤其减少动态效果下偶发使用展开菜单高度。
- 手机点击同页栏目、论文、奖项及姓名返回链接时，先收起菜单、更新尺寸，再保留原生片段和平滑滚动。手动导航期间保持顶栏可见，直到真实正文滚动恢复自动识别；滚轮、单指触控和翻页键输入只结束原生定位保护，页面实际移动后才清除手动选择；到达页底无法继续滚动时仍保持手动选择。继续保留滚动条的识别，侧栏／弹窗滚动不取消手动选择。每个栏目均有同样的手动优先级。原生 scrollend 还须核对当前目标的实际落点（包含页底限位），避免旧焦点／布局滚动的结束事件提前解除后一次平滑导航保护。
- 自动识别读取同一份 computed scroll-padding，保留按实际视口和区块高度计算的尾部补偿，不写死分辨率。Teaching／Hobbies 因页底限制无法正常贴顶时保持自然落点，手动点击仍高亮该栏目。About 从包含 tagline 的区块起点定位。
- 没有 JS 的手机首页菜单仍完整显示；顶栏跟随文档滚走，原生锚点保留 1rem 留白，避免展开的菜单遮住目标。图库的头部、媒体弹窗与新分页规则沿用。
- 缓存版本统一为 20261121-navigation-landing：首页、33 个相册与 404 的 CSS，以及首页／相册的 JS。论文、奖项、日期、正文、CV、图片／PDF、引文和公开资产 manifest 均保持原字节；本地翻译草稿不改。
- 可重复浏览器检查位于 scripts/check_navigation.cjs，支持 --smoke；完整检查覆盖九种 320–2560px 窗口、八个栏目、More、实际派发的触控事件、双向自动高亮、手动优先、历史、字体放大、减少动态效果、无 JS 与图库回主页／照片弹窗。等待滚动和顶栏实际稳定后判断，避免对长距离平滑滚动用固定短延时验收。全部 100 项通过；构建、清单与语法检查通过。验证记录为 preview/navigation-landing-validation.json；采用 Chromium 模拟，不代替实体设备检查。

- 网页提交 84a64ac 已推送，Pages run 44873019960 的 build／deploy 均 success。线上首页、CSS 和 JS 与本地逐字节一致；390px 手机／1440px 桌面复测 4/4，2560×1440 的 More 开合后重复 Teaching 导航、页底滚轮与翻页键不移动时保持手动高亮也通过。以上仍是浏览器模拟测试。

## CAD Contest 2026 系所公告（2026-11-18）

- 用户已审核并授权新增清大资工系公告：https://dcs.site.nthu.edu.tw/p/406-1174-318534,r109.php 。原网址 HTTP 200，标题明确列有唐梧遷与 CAD Contest@ICCAD 2026 定题组入选，内容为系所贺图。
- Awards → More 的 iccad-contest-2026 在 Official 后新增 Department；当前资源行为 `Materials: [to appear] │ Announcements: [Official] [Department]`。贺图通过 Department 原公告查看，Materials 继续等待正式证书／现场照片。
- 同一条 Recent News 句末资源为 `[Official] [Department]`；消息正文、显示 Nov 2026 和内部 2026-11-08 日期沿用，不另发重复消息。新链接沿用新分页、noopener noreferrer 及现有响应式标签格式。
- profile.updated 与核验日期为 2026-11-18。核对仅修改既有获奖／新闻的链接和维护日期；所有论文、PDF、CV、照片、奖项归属与条目数量保持。公开目录只变更首页与 sitemap，其余 328 份文件字节一致。验收记录为 preview/cad2026-department-announcement-validation.json：320／390／768／1440／2560px 深浅色共十组、More 深链接与无 JS 链接检查通过；Official / Department 顺序、新分页属性、单个 Materials 占位和月份格式均正确，无溢出或脚本错误。已查看桌面浅色与手机深色截图；构建／清单及 diff 检查通过。提交 3368af3 已推送，Pages run 44255108099 成功；正式首页与 sitemap 均 HTTP 200、逐字节等于本地，线上奖项及 News 各有一个正确的 Department 新分页链接，Materials 占位保留。

## ICCD 2026 论文、Slides 与 Poster（2026-11-16）

- 用户已审核三份材料归档及网页方案，并指定 Arculus 地区以 USA 为准；随后提供 ICCD2026_Paper195_Final.pdf，明确以该 Final 为准。当前论文为该文件原始字节，4 页、397,739 bytes，机构已为 USA；没有对 Final 做编辑、压缩或重新导出。
- C19 / Observability-Aware Pattern Generation for Hardware Trojan Detection 继续在 Publications → More。资源行新增 PDF / Slides / Poster，BibTeX 保持最后；三个文件分别为 files/papers/2026-iccd-hardware-trojan-detection.pdf、files/slides/2026-iccd-hardware-trojan-detection-slides.pdf、files/posters/2026-iccd-hardware-trojan-detection-poster.pdf。
- Slides 为原 Talk 文件，10 页、1,438,919 bytes；Poster 为原 A0 文件，1 页、175,885 bytes。两者均保留原始字节，海报机构同为 USA。公开清单记录三个文件的来源、SHA-256、页数和字节数；Poster 与 Slides 一样只允许已存在的本地 PDF 路径，全部资源均新分页打开且无 download 属性。
- 私人 Publications/Papers、Slides、Posters 保存三份现用材料；更早的 camera-ready v1 原字节存入 Originals，仅作私人历史归档。当前方案和资料说明以 Final 为唯一现用论文版本。四个根目录来源文件在两个仓库推送和线上核验后清理。
- 论文未标 DOI；C19 既有 To appear、作者／题名、引用、More 归属和所有 CV 继续保持。Recent News 无新增重复消息。资料更新日为 2026-11-16，页脚月份仍为 Updated November 2026。
- 验收记录为 preview/iccd2026-materials-validation.json：十组 320／390／768／1440／2560px 深浅色布局、六次真实 PDF 新分页打开和文件 HTTP／SHA 校验、两次实际 BibTeX 复制、无 JS 的资源与引文展开均通过；无溢出或脚本异常。Final、Slides、Poster 与源文件逐字节一致，四份来源均有私人原字节归档。原有 279 份公开资产保持，现有 282 份；公开文件由 327 增至 330，旧文件仅首页和 sitemap 更新，其他 325 份保持原字节。已查看 Final 首页、讲稿封面、A0 海报及手机／桌面条目截图。Poster 外部、缺失、错误目录与穿越路径负例均被拒绝；构建、公开清单及 diff 检查通过。独立复核无实质问题。私人归档提交 4570531、网页提交 01f6d26 已分别推送；Pages run 43797542221 的 build 20 秒、deploy 14 秒，均 success。正式首页、sitemap 和三个 PDF 均 HTTP 200、逐字节等于本地，线上论文 SHA-256 为 7428a51c…20d90，与用户指定 Final 原件一致。确认私人提交中的四份归档与来源原字节一致后，已清理四个根目录来源文件；现用 Final、Slides、Poster 与旧 camera-ready 私人历史副本全部保留。

## Full CV 章节重排与两页版冻结（2026-11-11）

- 用户已确认章节顺序：Education → Work Experience → Teaching Experience → Technical Skills → Selected Awards and Honors → Publications。整节奖项后移，技能放在两个长列表之前；网页和本地现用 CV 只维护 Full。
- 两套 Full 源码移除短版条件分支，保留各自全部内容、字号、章节间距及联系信息设置。Work Experience 作为短区块整体分页，机构和职位均完整留在第一页；各级标题与首条内容同页，奖项可在条目之间自然分页。
- 用户追加要求保留两页版作归档、之后不更新。私人 CV/Archive/2026-11-11_2Page 保存最后两页 PDF、包装源码和当时配套的 Full 源码，原字节冻结；CV 根目录不再保留短版或其编译产物，现行 LaTeX ZIP 只含 Full 源码、Full PDF、说明三项。Original 与历史申请归档保持原样。
- 用户另已明确要求删除弃用求职资料夹，已在私人工作目录清理；不维护或发送其中的求职草稿。现用申请 Full 和本地预览包中的公开 CV 同步，三个公开 CV 地址仍逐字节一致，manifest 同步 SHA-256 与字节数。
- 逐节抽取文字并忽略排版空白比较，全部内容与重排前一致：公开 24 篇、本地私人 23 篇、各 19 条奖项；C/J/P 分组、原编号、作者重音、共同贡献及待刊状态保持。两套均为 4 页，工作／教学／技能均在第一页。验收记录为 preview/full-only-cv-validation.json。两页归档经独立编译，逐页文字及渲染像素与存档 PDF 一致；全部现用 Full 副本／压缩包匹配，原字体与 PDF 外链保持。构建、清单和 diff 检查通过；公开目录只变更三个 CV 文件，其余 324 份文件逐字节保持，包括首页与全部 HTML。已查看四页公开版截图，独立审阅无实质问题。网页提交 28afe9c、私人 CV 提交 f5fcbd1 已分别推送；Pages run 43045289828 的 build／deploy 均为 20 秒、success。正式首页及三个公开 CV 均 HTTP 200、逐字节等于本地；线上 CV 均为四页、章节顺序正确，工作经历完整在第一页。

## CAD Contest 2026 官方结果与 CV 同步（2026-11-11）

- 用户已审核并授权执行。官网 Winners 确认 Problem A 的 Honorable Mention：cada1020 队，包含 Wuqian Tang；官方 News 公告日期为 2026-11-11。采用固定年份链接 https://www.iccad-contest.org/2026/Winners.html，避免之后随新一届比赛覆盖。
- Awards → More 的既有条目保持题名、题目全称与顺序；资源改为 `Materials: [to appear] │ Announcements: [Official]`。没有经核对的新奖状、照片或院系新闻，暂不补文件、不建空图库、不公开私人通知邮件。
- 替换原 Recent News，不新增重复消息：`Our team received an Honorable Mention in Problem A of the ICCAD 2026 CAD Contest. [Official]`。日期继续只显示 Nov 2026，内部维持用户指定的会议首日 2026-11-08；核实日期与结果公告日另存来源字段。
- 公开 CV、本地 Full 和 2Page 的 Selected Awards and Honors 顶部加入 `Honorable Mention (Prob. A) in ICCAD 2026 CAD Contest` / `Nov. 2026`，其余条目、论文分组与联系方式各自沿用。公开三个 CV 地址、现用求职／申请副本及 ZIP 同步；Original 与历史申请归档不改写。
- 已核实国际赛事奖项数从 11 增至 12，About 的 more than ten awards 和三个冠军仍准确，无需改写。Research 不变。
- 验收记录为 `preview/cad2026-results-validation.json`：三套 CV 各编译两次，无溢出或缺字警告；除一项新增奖项外，抽取文字归一化后与旧版完全一致，页数保持 4／4／2。新增条目导致深圳研究院机构与职位可能跨页，以 nobreak 将两行留在同页，保留字号和原章节间距。十组 320／390／768／1440／2560px 深浅色检查通过，资源与 More 深链接、无 JS 官方链接正常；无页面溢出或脚本错误。构建／清单及 diff 检查通过；部署仅首页与三个 CV 改变，其余 323 个文件保持原字节。已查看公开第一页、短版第二页及手机／桌面奖项截图。网页提交 68c17c5、私人 CV 提交 0546490 已分别推送；Pages run 43041907831 的 build 16 秒、deploy 13 秒，均 success。正式首页及三个公开 CV 均 HTTP 200、逐字节等于本地；线上新闻／Official／Materials 占位和新增 CV 奖项均核对正确。

## 页脚更新月份自动同步（2026-11-11）

- 用户指出页脚仍显示 Updated October 2026。复现确认 profile.updated 已为 2026-11-11，但模板可见文字固定写着 October；仅 datetime 属性随数据更新。
- 模板改用 UPDATED_LABEL，构建器从同一个 updated 日期生成英文月份与年份，当前显示 Updated November 2026。日期数据、研究内容、作者重音、全部 CV 和其余资源沿用。
- 以实际 render() 核对当前十一月、十二月和跨年至次年一月，分别生成 November 2026、December 2026、January 2027；临时验证数据不写入文件。公开目录只有首页这一处月份标签改变，其余 326 份文件字节一致。构建和 diff 检查通过，验收记录为 preview/footer-month-validation.json。提交 fb34ace 已推送；Pages run 42979513741 的 build 28 秒、deploy 17 秒，均 success。正式首页 HTTP 200、页脚为 Updated November 2026，逐字节等于本地；TAPCO-G 网页及公开 CV 的 Angélica 重音继续正确。

## TAPCO-G 作者姓名重音更正（2026-11-11）

- 用户指出 TAPCO-G 的 Laura Angelica 漏了 e 上的重音。网页作者与公开／本地 CV 统一更正为 Laura Angélica Shion-Korsak，与 TAPCO 和原稿一致；不再移除人名重音。
- BibTeX 使用与 TAPCO 相同的 LaTeX 重音写法；复制结果保留重音命令，避免引用姓名丢失符号。作者顺序、共同贡献标记及其余论文数据保持。
- 重新编译公开 CV、私人 Full/2Page，并同步公开三个 CV 地址、现用求职／申请副本、两份 ZIP 和 manifest。验收记录为 preview/tapcog-author-accent-validation.json：四组手机／桌面深浅色显示与实际 BibTeX 复制通过，三套 PDF 编译无警告，逐字核对除 é 外内容和页数一致；其他 323 个部署文件保持。现用 CV 副本与 ZIP 同步，私人联系方式保留在私人版。 网页提交 e8affd8、私人 CV 提交 ae07c5f 已分别推送；Pages run 42978964788 成功，正式首页及三个公开 CV 均 HTTP 200、字节等于本地，线上 PDF 的 TAPCO 和 TAPCO-G 作者均含 é。

## Research 总述使用动词开头（2026-11-11）

- 用户确认将 Research Interests 总述改为 `Developing AI-driven algorithms for faster, smaller, and more energy-efficient circuits.`，以 Developing 开头；前两个方向刚完成的说明精简保持。
- 数据源、生成首页、README 与现行格式规范同步。标题、顺序、九个证据链接、论文和 CV 沿用；只替换这句总述。验收记录为 preview/research-intro-validation.json：320／390／768／1440／2560px 深浅色共十组通过，桌面端保持单行，手机端自然换行，无溢出或脚本错误。构建与 diff 检查通过，其余 326 份公开文件保持原字节。提交 573bbf6 已推送；Pages run 42966423951 的 build 20 秒、deploy 17 秒，均 success。正式首页 HTTP 200，已显示新总述，且逐字节等于本地生成文件。

## Research 说明微调（2026-11-11）

- 用户要求将 01、02 的说明稍微精简，长度接近 03。01 改为 `Optimizing timing, power, placement, and sizing with LLM-guided algorithm discovery and learned models.`；02 改为 `Using online learning and evolutionary search to find synthesis strategies for smaller, faster circuits.`。
- 两句分别为 103 和 104 个字符，03 原文为 107 个字符。标题、三组顺序及九个论文／比赛链接沿用；只改这两段说明与生成首页，不修改 CV 或其他公开资源。
- 验收记录为 preview/research-description-validation.json。320／390／768／1440／2560px 深浅色共十组通过，桌面端三条说明行数相同，手机端自然换行，无重叠或横向溢出。构建、公开清单与 diff 检查通过；其余 326 个公开文件保持原字节。提交 36ab1b7 已推送；Pages run 42965746503 的 build 20 秒、deploy 21 秒，均 success。正式首页 HTTP 200 且逐字节等于本地生成文件。

## Research 标题精简与全称（2026-11-11）

- 用户确认将 01 改为 Machine Learning for Physical Design，02 改为 Learning-Guided Logic Synthesis；03 保持 LLM-Guided RTL Recovery，顺序仍为物理设计、逻辑综合、RTL 恢复。
- 三组说明与九个论文／比赛链接沿用；只修改前两个标题。手机端沿用自然换行，不压缩字号；CV 与其他栏目沿用已上线版本。
- 数据源、生成首页与 README 同步更新。验收为 preview/research-titles-validation.json：320／390／768／1440／2560px 深浅色共十组通过，标题自然换行，无文字重叠、横向溢出或脚本异常。仅首页两处标题改变，其余 326 份公开文件及全部 CV 字节保持。提交 715f76c 已推送；Pages run 42961755487 的 build 29 秒、deploy 12 秒，均 success。正式首页 HTTP 200、三个标题正确，且逐字节等于本地生成文件。

## Research 重分组、TAPCO-G 与 CV 同步（2026-11-11）

- 用户已审核并授权执行、同步本地 CV 和推送两个仓库。Research 保留 AI for EDA 总主线及原有三条编号卡片，改为 ML for Physical Design、ML for Logic Synthesis、LLM-Guided RTL Recovery。每组仍为一句英文说明，不增加科研图片或改变全站样式。
- 01 将原算法发现和物理设计合并，独立链接 TAPCO（C17）、TAPCO-G（P3）、HyPAS（C15），不放比赛。02 链接 CB-EVO（J2）、IWLS 2026、CAD Contest 2024 Problem A（Reinforcement Logic Optimization for a General Cost Function）。03 链接 RTLREX（P2）、DATE 2024（C1）、CAD Contest 2022 Problem A（Learning Arithmetic Operations from Gate-Level Circuit）。引用继续使用稳定页内锚点，More 内目标自动展开。
- 新增 P3：TAPCO-G: LLM-Guided Design-Adaptive Timing and Power Co-Optimization with Graph-Based Physical Priors；arXiv 2611.13931，v1 首次提交 2026-11-10，27 页。八位作者顺序按官方 arXiv HTML 和 PDF 核对，新稿未标共同一作，不继承 TAPCO 会议版星号；人名采用完整原文写法，Laura Angélica Shion-Korsak 保留 é；此前 ASCII 转写已按用户要求更正。
- P3 状态为 Preprint，独立放入 More / 2026，不替换会议版，不宣称期刊录用。资源为 arXiv / PDF / BibTeX；没有经核实的独立代码链接，不补空链接。PDF 原样本地托管为 files/papers/2026-arxiv-tapco-g.pdf，905,764 bytes；引文为 Tang2026TAPCOG / @misc，包含 arXiv ID、cs.AR 类别与 preprint note。官方原稿和网页元数据分别核验，不因 API 收录延迟而捏造出版记录。
- Selected 仍为 RTLREX、TAPCO、HyPAS、CB-EVO 四篇；论文共 24 篇，More 为 20。Recent News 首条为 TAPCO-G arXiv 上线消息，日期显示 Nov 2026，内部日期为 2026-11-10，位于 CAD Contest 与 RTLREX 消息之前。
- CV 分为 Conference Papers → Journal Papers → Preprints，组内倒序，编号沿用。公开完整 CV 为 19C + 2J + 3P，私人 Full 为 19C + 1J + 3P；私人版原来未收录甲骨文期刊，继续保持该范围。预印本为 P3/TAPCO-G、P2/RTLREX、P1/Trinity，arXiv 编号可点击，未录用稿不写 to appear。两份完整 CV 自然延展至四页，不缩字号。
- 本地两页版保留六篇代表作：TAPCO、HyPAS、DATE 2024、CB-EVO、TAPCO-G、RTLREX。删去的旧精选仍完整保存在 Full。保留旧版 C7/C6/C1 与 J2 编号，不按显示位置重编号；新预印本使用稳定 P3/P2。旧手动断行改为自然换行；两页版的 Selected Publications 与 Full 一样放在经历／技能之后，避免标题孤立在前一页。保留原字号与两页成品。Original Word/PDF 和历史申请归档不改写。
- 公开 CV 保留两邮箱且无电话；私人 CV 保持原有联系方式。公开三个地址 cv-wqtang.pdf、cv.pdf、Wuqian_Tang_CV.pdf 内容相同。同步本地 CV 源文件/Full/2Page、说明、当前求职和申请副本及现用 ZIP。公开部署只含公开版 CV，私人 CV 不进入网站。
- 实施方案为 docs/superpowers/plans/2026-11-11-research-cv.md；验收记录为 preview/research-cv-validation.json。网页提交 b0dc165、私人 CV 提交 5741f93 已分别推送；Pages run 42960742047 的 build 19 秒、deploy 18 秒，均 success。线上首页、新论文 PDF、三个 CV 地址与 sitemap 均 HTTP 200 且逐字节等于本地。320／390／768／1440／2560px 深浅色共十组、九个 Research 链接、六次 More 深链接定位、两次实际 BibTeX 复制、PDF 新分页和无 JS 引文展开通过；独立审阅发现的清单字节数和短版孤立标题已修正。完整／短版 PDF 编译无警告，文字在页面范围内。求职／申请副本、两份现用 ZIP 及申请清单已同步，原 Word／PDF、历史归档及用户未提交内容保留。
- 后续：TAPCO-G 如有新版本、录用或独立代码，再核对作者、共同贡献、版本、PDF 和正式出处后更新；维持 P3 与已有 C17 记录独立。公开图片/文件清单必须同步 SHA-256；不因新增预印本移除已发表论文的 DOI。

## GitHub Pages 重复部署超时修复（2026-11-10）

- 用户反馈 build 成功、deploy 十分钟后失败。run `42783141218` 两次尝试均已结束：第一次一直停留 `syncing_files`；第二次到 `finished_file_sync` 后停滞，最终由 `actions/deploy-pages@v5` 在 600000ms 超时并取消。Pages API 现为 `deployment_cancelled`，两条环境记录均为 failure，无仍在进行中的旧发布。
- 成功的 `b1c45ee` 与失败的 `c78e7ac` 在 `site/` 中没有任何文件变化；后者只更新维护文档和验收记录。两个发布包均约 203MB，上传成功。现有 326 份公开文件与此前成功上线版本 SHA-256 相同，故故障发生在 GitHub Pages 发布阶段，未发现页面构建或资源内容错误。官方 v5 源码将 timeout 限制为最多 600000ms，单纯增大参数无法解决。
- 通过官方 Pages API 原样重新保存 `build_type=workflow`，核对域名 `wqtang.com`、HTTPS 强制、证书及访问地址均未变化；没有切换到分支根目录发布。
- `.github/workflows/pages.yml` 为 push／pull_request 增加相同路径筛选：`content/**`、`site/**`、`scripts/**`、`.github/workflows/pages.yml`。论文、网页、图片／PDF、构建脚本及发布配置仍触发检查与上线；README、维护记录、预览报告及方案文档不再触发重复部署。保留 workflow_dispatch 手动发布，沿用原 master 分支、权限、并发设置与 build／deploy 步骤。
- 重新保存设置后的新 run `42790511080` 仍停在同步相同文件的阶段，已先通过 Pages API 取消该发布再替换验证包，避免叠加队列。首页模板增加不可见 HTML 注释 `Homepage release: 2026-11-10-pages-recovery`，使新包有可验证的实际文件变化；正文、链接和所有可见页面内容逐字保持，其余 325 个公开文件 SHA-256 一致。该验证用于区分重复包同步问题与普遍发布故障。
- 验收报告为 `preview/pages-deploy-fix-validation.json`。YAML 解析、真实 c78e7ac 文档差异与正反触发样例、构建一致性、JS 语法及 diff 检查通过；除该不可见标记外，公开目录保持。实际结果：提交 `eee197e`、run `42791047608` 的 build 用时 17 秒、deploy 用时 20 秒，均 success，Pages API 为 succeed；线上首页带新标记，首页、RTLREX PDF、CV 和 sitemap 均 HTTP 200 且与本地逐字节一致。域名、HTTPS、证书与原翻译草案再次核对未变。此结果说明带实际内容变化的新包已恢复发布，不能据此断定 GitHub 内部卡顿的具体实现原因。最终部署记录单独提交，用真实 push 验证路径筛选不会重复上线。

## RTLREX 预印本与公开代码（2026-11-10）

- 用户审核后授权更新网页，并补齐 GitHub 论文链接。新增 P2：`RTLREX: LLM-Guided Framework for Exact High-Level RTL Recovery`，arXiv `2611.10798`，v1 首次提交 2026-11-07，14 页。作者顺序为 Wuqian Tang、Fangzhou Liu、Ruijie Wang、TingTing Hwang、Bei Yu、Chun-Yao Wang；本人为第一作者与通讯作者，网页仅按既有方式加粗姓名，不添加共同一作星号。
- 状态为 arXiv / Preprint / 2026，不虚构正式会议或待刊状态。默认 Selected 仍为四篇，顺序为 RTLREX、TAPCO、HyPAS、CB-EVO；C1（DATE 2024）移入 More，原编号、DOI、PDF 和深链接保持。论文总数为 23，More 为 19；P1（Trinity）仍在 More。
- Recent News 新增经审核的文案：`RTLREX, our new preprint on LLM-guided RTL recovery, is now available on arXiv with open-source code.`，句末为 `[arXiv] [Code]`。日期只显示 Nov 2026；内部按提交日 2026-11-07 排在现有 2026-11-08 CAD Contest 之后。Research 的 Logic Synthesis & RTL Recovery 以 `[RTLREX · arXiv 2026]` 替换原 DATE 2024 引用，说明文字与另外两项证据保持。
- 论文资源顺序为 arXiv / PDF / Code / BibTeX。正式代码为 `https://github.com/wuqian-tang/RTLREX`；官方 PDF 原样存入 `files/papers/2026-arxiv-rtlrex.pdf`，7,270,367 bytes，SHA-256 `4c0821906f9908108d1744749f25f0eac52ab5228cde3236abf5ec7c2e6f17b0`。manifest 增至 278 条，其余 277 条资产记录与文件字节保留。BibTeX 为 `Tang2026RTLREX` / `@misc`，包括完整六位作者、arXiv ID、cs.AR 类别与 preprint note。
- RTLREX 仓库 README 顶部与引用段落补上 arXiv 链接及一致的 BibTeX；`CITATION.cff` 增加 preferred-citation，保留原软件作者、版本与 MIT 许可，并按官方 CFF 1.2.0 schema 校验。项目介绍继续使用 GitHub README。
- 当前改动不涉及 CV、照片、获奖资料、About、CSS／JS、域名与 Google 验证标签。本地翻译草案保留。实施方案为 `docs/superpowers/plans/2026-11-10-rtlrex-publication.md`，验收报告为 `preview/rtlrex-publication-validation.json`。320／390／768／1440／2560px 深浅色共十组通过，BibTeX 实际复制、PDF／Code 新分页、C1 深链接、More 与无 JS 原生键盘展开通过，无横向溢出或脚本异常；CFF 官方 schema 校验通过。网页内容提交 `b1c45ee`、代码仓库提交 `1f167a5` 已分别推送；Pages run `42782879901` 成功，正式首页、PDF、sitemap 均 HTTP 200 且与本地逐字节一致，GitHub README／CFF 也已核对一致。本地网站 master 已同步，原翻译草案 SHA-256 保持。
- 后续如有 arXiv 修订版，先核对版本与作者，再同步本地 PDF、manifest、版本记录及引用；正式录用或 DOI 可用后，按正式书目信息更新，保持 P2 深链接可访问。

## DAC 2026 CV 待刊状态核对（2026-11-07）

- 用户要求删除 HyPAS（C15）与 QUBO LBR（C16）在 CV 中的 To appear，分别同步网页及私人资料仓库。Crossref 本次两条查询均 HTTP 200，题名与作者一致：HyPAS DOI `10.1145/3770743.3804137`（1–7 页，登记日期 2026-11-06），QUBO DOI `10.1145/3770743.3807713`（1–2 页，登记日期 2026-10-22）。核对来源为各 DOI 的 `https://api.crossref.org/works/` 记录。
- 网页公开 CV 的两篇论文原本已没有 To appear，三个地址 `files/cv-wqtang.pdf`、`files/cv.pdf`、`files/Wuqian_Tang_CV.pdf` 在线均 HTTP 200，且与本地公开 PDF 逐字节一致；继续保留正确的三页文件、公开源文件与 manifest。三个地址 SHA-256 均为 `bd0e383020dbe4da38b006b14cf70a04dbda0be5d7ec4bc99a9842034a27419f`。现用网站预览 ZIP 内的 CV 也已与此文件一致。
- 私人完整版源文件删除 C16 的 `\forthcoming` 和 C15 的 `\ifallpapers\forthcoming\fi`，重新编译后仍为三页，并同步求职完整版附件、现用申请 CV 及 LaTeX ZIP。本地两页版重新编译确认逐页文字与渲染一致；它和 Original Word／PDF 原本就没有这两项待刊标记，保留原正确文件。旧申请历史归档沿用。
- 待刊标记属于条目正文，置于句号前，示例为 `2026 (to appear).`；现有 publication 宏原本符合这一顺序，无需额外调整。其他论文、共同贡献标记、作者、编号、会议时间、字体、章节间距及两种 CV 的联系方式保持原内容；私人联系方式不复制到公开版。
- 验收记录为 `preview/cv-dac-status-validation.json`：私人完整版除 C15／C16 的两个 `(to appear)` 外，全部文字一致，待刊标记总数从 6 变为 4；第 1、3 页渲染逐像素相同，第 2 页差异仅在两个被删除标记处。私人三个现用 Full 副本逐字节一致，LaTeX ZIP 共享源文件与 PDF 一致；公开全部 325 份部署文件及 277 份 manifest 资产保持原样。网站仓库仅更新维护文档与核验记录，私人仓库仅提交 CV 源文件、完整版 PDF 及说明。
- 原有用户修改、私人未跟踪资料及本地翻译草案均未纳入本次提交。两个仓库分别推送，公开 Pages 部署后复核三个 CV 地址。

## 正式域名、canonical 与 Google 收录修复（2026-10-25）

- 用户已选定 `wqtang.com` 为正式主页，并自行完成 GitHub Pages Custom domain 与 Cloudflare DNS；HTTPS 证书覆盖根域名及 www，Enforce HTTPS 已开启。旧 `wuqian-tang.github.io`、www 与 HTTP 入口均以 301 跳转到 HTTPS 根域名，相册、Trinity 与 CV 等文件保留对应路径，不把所有旧地址重定向到首页。本次未更改 DNS、托管设置或仓库名称。
- Search Console 的 2026-10-24 抓取报告显示新域名为 Alternate page with proper canonical tag，用户声明及 Google 选择的 canonical 均为旧 `https://wuqian-tang.github.io/`。原因是域名绑定后的站内迁移尚未完成，旧 canonical 与新域名的 301 信号冲突；不是 robots 禁止抓取或 noindex。报告还显示 sitemap Temporary processing error，不能仅凭这一条确定是网络问题或旧地址造成。
- `content/profile.json` 的 `site_url` 改为 `https://wqtang.com`、更新日期为 2026-10-25。首页和 33 个相册的 canonical、og:url、分享图片绝对地址及首页 Person JSON-LD 统一使用新域名。Trinity 改为 `{{SITE_URL}}` 占位符，构建器从同一配置替换其 canonical、分享地址、ScholarlyArticle.url 和论文 contentUrl；预印本的原始发表日期保持 2026-10-04。
- sitemap 的全部 35 个页面和 95 个图片引用、robots.txt 的 Sitemap 地址同步切换。每个页面的 canonical 指向该页面的新地址，相册及项目页不能统一指向主页。新增构建校验，要求 site_url 为完整 HTTPS origin，并逐项确认 sitemap 页面与其 canonical、og:url 一致，防止后续换域名遗漏硬编码项目页。Google 原验证标签完整保留，未添加 noindex 或阻止旧域名抓取。
- 分享图只替换底部网址，保留原照片、文字、字号与版式。首页新增 `social-preview-20261025-v1.png/jpg`，Trinity 新增 `2026-trinity-social-preview-20261025.png/jpg`；均为 1200×630，PNG 保留，JPEG RGB quality 95／4:4:4。34 个个人页面使用新首页分享图片，Trinity 使用独立新图片；273 份既有资产字节与清单条目全部保留，manifest 增至 277 份。旧分享图保留供历史链接访问。
- 验收记于 `preview/domain-migration-validation.json`：核对 35 页 metadata、sitemap、结构化资料、验证标签和已有资源；321 份原部署文件中仅 37 份 HTML／robots／sitemap 更新，另外 284 份原样保留，新增四份分享图。正文只更新资料日期，课程、论文、引用、照片、CV、CSS／JS 和旧资源保持原样；桌面／手机检查见报告，上线后还需核对线上标签与跳转。`MULTILINGUAL_NOTES.md` 仍是用户本地草案，不提交。
- 上线后用户在新域名的 Search Console 资源提交 `https://wqtang.com/sitemap.xml`；检查 `https://wqtang.com/`，先 Test live URL 确认新 canonical，再 Request indexing。确认同一账号拥有新旧资源后，在旧资源 Settings → Change of address 选择新域名并提交迁移。不要用 Removals 删除旧站，也不要反复改回旧 canonical。报告可能继续展示上次抓取结果，只有 Google 重新抓取处理后才会改变；本站部署成功不代表新域名已被 Google 收录。

## 课程网站链接移至教师与系所行（2026-10-23）

- 用户补充要求 `[Course Website]` 放到课程名称下面，与 `[Student Evaluations]` 同样处理。现改为教师／系所段落末尾的 `· [Course Website]`，课程名称单独保留原文；使用相同的 `inline_group` 和行内分隔符处理，链接换到新行时隐藏前导中点，方括号保持整体。
- 目标地址、新分页行为、字号、教师、系所、学期及五个评量链接沿用；不调整 CSS／JS 或缓存版本。更新构建器、生成首页、README 和现有课程链接验收记录，其余 320 份部署文件字节一致。
- `preview/course-website-validation.json` 已按新位置重新核对：320／390／768／1440px 的深浅色共八组，课程标题内无链接、资源属于下方教师／系所段落且位于系所之后。检查链接不拆开、换行后没有孤立中点、字号与评量一致，无横向溢出或脚本异常；桌面实际点击可在新分页打开课程公共登录页。构建一致性与公开文件清单检查通过后推送 master，由 Pages 发布。

## 课程网站链接与自定义域名方案（2026-10-23，上一版）

- 用户确认在 Teaching 的 Introduction to Programming 课程名称后面增加 `[Course Website]`，指向 `https://itp.wqtang.com/`。链接采用现有蓝色资源样式、13px 常规字重，保持方括号整体换行，以新分页打开，并带 `noopener noreferrer` 和包含课程名称的可访问说明。
- 在课程数据中增加可选的 `website_url`，构建时校验为完整 HTTPS 地址；其余五门课程的评量链接、教师、系所和学期不变。共享 CSS 缓存版本为 `20261023-course-website`，首页、33 个相册和 404 同步，JS 版本沿用。
- 验收见 `preview/course-website-validation.json`：320／390／768／1440px 四种宽度分别检查深浅色，共八组，无横向溢出或脚本异常；仍有六门课程、五个 Student Evaluations 链接。课程链接与评量链接字号一致，方括号不拆开；桌面实际点击在新分页打开 ITP Demo Portal 的公共登录页，未登录。321 份部署文件中，首页新增一处课程链接、CSS 增加该链接样式，其余 34 份 HTML 仅更新样式缓存参数，另外 285 份文件逐字节一致。
- 用户选定未来正式域名 `wqtang.com`，`www.wqtang.com` 跳转根域名；当前任务要求教授绑定步骤，没有代为更改 GitHub Pages 设置或 DNS。核对到 DNS 由 Cloudflare 管理，根域名暂无 A 记录、www 暂未配置；GitHub Pages 当前为 GitHub Actions 发布、custom domain 为空，正式地址仍是 `https://wuqian-tang.github.io/`。不要误用 `wqtang.github.io`。
- 待用户按指导完成 GitHub Pages Custom domain、Cloudflare 的四条根域名 A 记录和 www CNAME、HTTPS 后，再核对三个入口、文件和项目页的路径跳转，更新 `site_url`、canonical、Open Graph／Twitter URL、Person JSON-LD、robots、sitemap，以及维护文档中的正式访问地址，并指导新域名的 Search Console 配置。现阶段保留原 canonical 与全部绝对地址，避免指向尚未启用的域名。当前部署使用自定义 Actions workflow，不需要添加 CNAME 文件；域名在仓库 Pages 设置中配置。

## QUBO 正式 DOI 与发表信息（2026-10-23）

- 用户审核后授权更新 C16 `Late Breaking Results: QUBO Approaches to Logic Equivalence Checking and Testing`。DOI 为 `10.1145/3770743.3807713`；Crossref 记录的题名、八位作者顺序与 DAC 2026 会议均匹配，正式页码为 1–2，在线发表日期为 2026-10-22。
- 去掉网页 To appear，Conference 入口替换为 DOI，仍在 More 的 2026 年分组，编号、作者与原题名沿用。会议信息保留 Long Beach／Jul. 26–29, 2026，并补充 pp. 1–2；2026-10-22 为在线发表日期，不替换会议日期。
- BibTeX 保留引用键 `Huang2026QUBO`，论文集采用 `Proceedings of the 63rd ACM/IEEE Design Automation Conference`，补页码、篇幅、ACM 出版方、DOI 和 URL，删除 To appear note；核实日期与来源同步更新。资源顺序为 DOI／BibTeX，BibTeX 继续一键复制。
- 官方 PDF 地址 `https://dl.acm.org/doi/pdf/10.1145/3770743.3807713` 本次仍返回 HTTP 403，尚未取得可核对的文件，因此不显示空 PDF 入口。后续取得官方 PDF 后核对题名、八位作者和 2 页篇幅，以 `2026-dac-qubo.pdf` 本地托管，再加入 PDF 入口和公开资产清单。
- 本次仅更新 QUBO；HyPAS、DAC 2025、其他论文与 CV 沿用。网页 CV 的 C16 已没有 To appear，原统一排版继续使用。维护记录中的 QUBO DOI 待办已完成，PDF 保留待补；资料更新日期改为 2026-10-23，并同步生成首页、页脚日期和 sitemap。
- 验收见 `preview/qubo-publication-validation.json`：320×740、390×844、1440×1000、2560×1440 四种窗口的 `#paper-c16` 均自动展开 More 并定位，导航选中 Publications、目标不被页首遮挡，无横向溢出或脚本异常。四次 BibTeX 实际复制均与更新后的引用逐字节一致，Copied 状态正常；DOI 的新分页属性正确。其他论文、引用、CV 与全部资产不变；除首页和 sitemap 外，其余 319 份部署文件字节一致，首页其他栏目仅页脚 datetime 更新。构建一致性、公开资产清单与 diff 检查通过后推送 master，由 Pages 发布并核对线上条目。

## Research 链接悬停下划线（2026-10-13）

- 用户确认修复 Research Interests 中带 `·` 的四条链接：TAPCO／CB-EVO／HyPAS／CAD Contest。此前 `.inline-flow-lead` 为 inline-block，父链接下划线不能覆盖 MLCAD／TODAES／DAC／Problem 等被包裹的词，形成明显缺段。
- 仅在 `.research-evidence` 内将 `.inline-flow-lead` 改为 inline，保留共用 white-space: nowrap 与分隔符隐藏／换行处理；其他栏目继续使用原来的 inline-block。链接文字、定位目标、间距、字号、颜色和交互沿用，不改变页面内容或 JS。
- 共享 CSS 缓存版本更新为 `20261013-research-underline`，首页、33 个奖项图库和 404 同步；JS 仍为 `20261010-navigation`。论文、CV、奖状、图片及资料内容沿用。
- 验收见 `preview/research-underline-validation.json`：320／390／768／1000／1440／2560px 六种窗口分别检查深浅色，共 12 组；7 条链接共 84 次悬停下划线生效，四条受影响链接的截图确认此前缺失的词下方恢复下划线。改动前后各链接宽高和分隔符显示／换行状态一致，无横向溢出或脚本异常；桌面／手机共 14 次实际点击定位和导航栏目正确。其他栏目 inline-flow-lead 仍为 inline-block。
- 修改前后示例为 `preview/research-underline-{before,light,dark}.png`。35 份 HTML 仅更新 CSS 缓存参数，CSS 仅增加局部覆盖与说明；其余 285 份部署文件、个人资料和本地翻译草案字节一致。构建一致性、公开资产清单与 diff 检查通过后推送 master，由 Pages 发布并核对线上首页及样式。

## ISPD Contest 移入 More（2026-10-13）

- 按用户要求，将 `Second Place, ISPD Contest`（Mar 2026，`ispd-2026`）由 Awards 主列表移入 More；主列表现为 9 项，More 内为 24 项，共 33 项。More 中按时间倒序放在 Jun 2026 的系友奖之后、Oct 2025 的条目之前。
- 奖项日期、说明、稳定 id、证书与系所公告链接沿用；两组继续按确认的获奖时间规则倒序排列。`#award-ispd-2026` 沿用自动展开 More 的直接定位行为。About 的获奖统计、CV、论文与公开文件保持原内容。
- 资料更新日期为 2026-10-13，重新生成首页、页脚日期及 sitemap；不调整 CSS／JS。
- 验收：33 项奖项的原始记录、生成条目与媒体注册内容逐项一致，More 内排序位置正确。390×844、1440×1000、2560×1440 三种窗口的 More／Less 与 `#award-ispd-2026` 自动展开定位通过，导航选中 Awards、目标不被页首遮挡，无横向溢出或脚本异常。除首页和 sitemap 外，其余 319 份部署文件字节一致；首页其他栏目仅页脚 datetime 更新。构建一致性、公开资产清单与 diff 检查通过后推送 master，由 Pages 发布并核对线上版本。

## Research 总述精简与 About 文字调整（2026-10-12）

- 用户确认将 Research Interests 总述精简为 `I develop AI-driven algorithms for faster, smaller, and more energy-efficient circuits.` 保留 AI 方法与性能、面积、能效目标，具体方法由三个研究方向展开。
- 用户补充确认：去掉 About 中 Bei Yu 后的 `(CUHK)`，只保留导师姓名与主页链接；Education & Experience 的导师资料沿用。
- 用户补充确认：About 的荣誉段保持纯文字，去掉 `international EDA contests` 与 Synopsys 奖学金名称的两处页内链接；原文与数字表述沿用。
- 更新 `content/profile.json` 的 `research_intro`、About 模板并生成首页；沿用自然响应式换行，不增加 nowrap，不改字号或 CSS／JS。后续维护以本节总述和导师写法为准，以下历史记录中的长句与 CUHK 括号为旧版。
- 验收：Chromium 实际渲染中，1280／1440／2560px 桌面宽度下 Research 总述均为一行，320／390px 手机宽度下自然换成两行，五种窗口无横向溢出或脚本异常。About 保持三段、荣誉段没有链接，原学校／导师主页链接保持新分页。与更新前逐字节核对，首页仅包含上述三项调整，其余 320 份部署文件一致。构建一致性、公开资产清单与 diff 检查通过后推送 master，由 Pages 发布并核对线上首页。

## About 背景合并与代表荣誉（2026-10-12）

- 用户审核后确认 About 保持三段：身份／导师与既有学历合为第一段，第二段沿用 LLMs for EDA 研究主线，第三段用两句概括国际 EDA 比赛成绩与 Synopsys 奖学金。
- 第一段导师归属写为 `Prof. Chun-Yao Wang and Prof. Bei Yu (CUHK)`，CUHK 括号紧随 Bei Yu。National Tsing Hua University 保留全名，不增加 NTHU 简称；学历用 `an M.S.` 和 `a B.S.`，不使用重复的 my。
- 荣誉段为 `I have received more than ten awards in international EDA contests, including three first-place awards in the ICCAD CAD Contest and CADathlon. I am also a recipient of the Synopsys – Prof. Chung Laung Liu Ph.D. Scholarship.` 不加 Together with my teammates，采用 first-place awards。
- 数量依据：CAD Contest（2022 A、2023 A、2024 A／B、2025 A／C）6 项、CADathlon（2024／2025）2 项、MLCAD／IWLS／ISPD 2026 各 1 项，共 11 项。未计尚待公布的 CAD Contest 2026，也未依赖麒麟杯或 EDAthon 的国际赛事分类。三个冠军对应 CAD Contest 2022 A、2025 C 和 CADathlon 2025。
- `international EDA contests` 定位当前页 Awards，奖学金名称定位 `#award-synopsys-scholarship-2024`；原学校及导师链接沿用新分页规则。仅修改 About 模板、生成首页和维护文档；CSS／JS、分享与搜索摘要、CV、论文、奖项及修正版证书沿用。
- 验收见 `preview/about-bio-validation.json`：逐段核对审核文字，研究段原样保留，CUHK 括号只接在 Bei Yu 后；首页 About 以外的内容及其余 320 份部署文件字节一致。320／390／768／1440／2560px 五种窗口无横向溢出；桌面／手机两处荣誉链接共 4 次实际点击定位正确、目标不被页首遮挡，导航选中 Awards，无脚本异常。预览为 `preview/about-bio-{1440,390}.png`；手机功能测试仍为 390×844，完整预览用 390×1100。构建一致性、公开资产清单和 diff 检查通过后推送 master，由 Pages 发布并核对线上首页。

## Synopsys 奖学金证书修正版（2026-10-12）

- 用户取得发行方修正版，将标题中的 Chung Luang Liu 更正为 Chung Laung Liu。公开证书 `assets/awards/synopsys-scholarship-2024/2024-synopsys-scholarship-certificate-1.pdf` 已原样替换，与私人归档的新原件逐字节一致；SHA-256 为 `3887994b258aa472f207dd87b32025bc30285ef4a3c9ce459c4d273590faf927`。
- JPEG 和 WebP 证书预览已从修正版 PDF 重新生成，尺寸保持 1800×1273；公开 manifest 和预览来源记录同步更新。仅此证书增加 `asset_version=20261012`，网页与图片查看器给预览和原件链接附加版本参数，避免继续使用旧缓存。
- 证书说明和 alt 采用落款日期 2024-12-20，奖学金资助期间仍为 Sep 2024–Present。照片、CV、论文、联系方式及其他公开资料保持现有内容。验证结果记录于 `preview/synopsys-certificate-validation.json`。

## Awards 主列表精简与倒序（2026-10-12）

- 用户审核后确认 Awards 主列表由 17 项精简为 10 项，More 由 16 项增加为 23 项。新竹市优秀青年保留在主列表，行健奖移入 More。
- 主列表按倒序保留：MLCAD 2026 第二名、Excellent Teaching Assistant Award 2026、IWLS 2026 第二名、新竹市优秀青年 2026、ISPD 2026 第二名、CAD Contest 2025 Problem C 第一名、CADathlon 2025 第一名、Synopsys 奖学金（Sep 2024–Present）、麒麟杯 2023、CAD Contest 2022 Problem A 第一名。
- 新移入 More：Outstanding Teaching Assistant Award × 3、Distinguished Alumnus Award、CAD Contest 2025 Problem A 第二名、Presidential Hsing Chien Award、CAD Contest 2024 Problem A 第二名、CADathlon 2024 第二名、EDAthon 2023 第三名。
- 两组各自按获奖年月倒序，More 的新旧条目混合排序。多次合并条目按最近一次获奖年月排序；以 Present 结束的持续奖学金按开始年月排序。同月保持原先相对顺序，源数据数组与页面显示顺序一致。
- 所有奖项记录、稳定 id、日期、说明、奖状／照片／公告链接完整保留。Research 的奖项定位、Recent News、Teaching、独立图库、CV 和公开资产沿用；不调整 CSS／JS。后续维护须按上述规则将新增记录插入各自数组。
- 验收见 `preview/award-selection-validation.json`：320×740、390×844、1440×1000、2560×1440 四种窗口的 More／Less 和排列正确，无横向溢出；9 次 Awards／Teaching／Hobbies 上下滚动检查共 496 个采样点均按顺序识别，包括高窗口展开 More 的情况。桌面／手机共 4 次移入 More 的奖项直接定位能自动展开，4 次媒体弹窗使用 WebP、原件新分页，助教照片翻页正常，无脚本异常。
- 主列表高度在 1440px 下由 1695px 降至 997px，在 390px 下由 2631px 降至 1554px，约缩短 40%；预览为 `preview/award-selection-{1440,390}.png`。33 个奖项条目及媒体注册内容逐项一致；首页其他栏目字节内容沿用，独立图库和全部文件资产不变。部署仅首页与 sitemap 排列变化，sitemap 每个 URL、图片及日期保持原值，其余 319 份部署文件字节一致。构建一致性、公开资产清单与 diff 检查通过后推送 master，由 Pages 发布并核对线上版本。

## C3 移入 More（2026-10-12）

- 按用户要求，将 C3 `Model Reduction Using a Hybrid Approach of Genetic Algorithm and Rule-based Method`（SOCC 2024）移入 Publications 的 More／2024 分组。主列表现有 4 篇，More 内 18 篇，共 22 篇。
- 仅调整 C3 的 `selected` 字段并重新生成首页；论文编号、题名、作者、DOI、BibTeX 和 CV 沿用。More／Less 及 `#paper-c3` 自动展开沿用现有交互。
- 构建与公开资产检查通过，并核对桌面／手机的展开、收起和直接定位后推送 master，由 GitHub Pages 发布。

## AI for EDA 研究方向与成果链接（2026-10-12）

- 用户审核纯文字预览后确认：Research Interests 标题右侧展示 `AI for EDA`，总述为 `I develop AI-driven algorithms for chip design, using LLMs, learning, and search to build faster, smaller, and more energy-efficient circuits.` 不加入论文框架图，沿用现有浅色块、蓝色编号和纵向排列。
- 三个方向及一句话说明：`LLM-Guided Algorithm Discovery` — `Using LLMs and circuit feedback to discover and adapt optimization algorithms.`；`Logic Synthesis & RTL Recovery` — `Recovering RTL from gate-level circuits and learning synthesis strategies that reduce circuit complexity.`；`Physical Design Automation` — `Combining learned models and optimization to improve placement, cell sizing, timing, and power.`
- 每项下方用小字号方括号链接保留成果支撑：第一项 `[TAPCO · MLCAD 2026]`／`[MLCAD Contest 2026]`；第二项 `[CB-EVO · TODAES 2026]`／`[DATE 2024]`／`[IWLS Contest 2026]`；第三项 `[HyPAS · DAC 2026]`／`[CAD Contest 2025 · Problem C]`。用户指定在本研究链接中用 CAD Contest 替代 ICCAD Contest；Awards 正式条目名称沿用。
- 链接通过 `paper`／`award` 类型和稳定 id 定位现有论文／奖项；渲染时验证引用类型与目标记录。DATE 2024 独立定位 `#paper-c1`，不再与 CB-EVO 共用入口。全部在当前页定位，沿用手动导航优先；已有资源链接的新分页规则沿用。Flex 换行和现有 inline-flow 保护分隔符，在极窄空间允许链接内部按词换行。
- `content/profile.json` 用 `research_theme`、`research_intro` 和各项 `links` 维护研究内容，更新日期为 2026-10-12；首页和 sitemap 同步生成。共享 CSS 缓存版本为 `20261012-research`，首页、33 个图库和 404 同步；JS 保持 `20261010-navigation`，无研究图片资产新增。论文、CV、引用、图片原件与本地翻译草案不改。
- 验收见 `preview/research-validation.json`：9 种 320–3840px 窗口没有横向溢出；另查 280px 下 Research 无内部溢出，页面原有教学奖 Announcements 组合仍使整体宽度达 290px，与改动前一致，本次未扩大此已有问题。320px 下 200% 字号 Research 无内部溢出。七个成果链接在桌面／高窗口／手机共 21 次实际点击中定位正确、目标不被导航遮挡，布局事件保持正确栏目；无 JS 的论文和比赛原生点击通过。
- 四种窗口的 732 次自动上下滚动采样完整识别八个栏目，四次本栏目浅／深色无障碍扫描无报告项，所有浏览器检查无脚本异常。预览为 `preview/research-{light,dark}-{1440,390}.png`，已查看；手机完整栏目截图使用 390px 宽、1100px 高，功能检查仍为 390×844。部署文件中 37 份变化，其他 284 份字节一致；除首页新内容、CSS 和 sitemap 外，其余页面仅更新样式缓存地址。构建一致性、公开资产清单和 diff 检查通过后推送 master，由 GitHub Pages 发布。

## 首页标题与 News 导航（2026-10-12）

- 用户审核后确认：首页浏览器标题、Open Graph 与 Twitter 分享标题统一为 `Wuqian Tang`，移除 ` | Homepage`。分享摘要和图片沿用，子页保留各自标题。
- 导航顺序更新为 About / News / Research / Publications / Experience / Awards / Teaching / Hobbies；News 放在 About 后，链接 `#news`，正文仍为 Recent News。现有导航从实际链接生成目标列表，News 自动接入滚动识别、直接片段与手动优先，不另加固定位置判断。
- 本次修改首页模板、生成首页和维护文档；CSS／JS、公开资产、CV、论文和本地翻译草案不改。上线前核对标题标签、桌面单行排列、手机菜单、自动上下高亮及手动导航。
- 验收记录为 `preview/news-title-validation.json`：12 种 320–3840px 窗口，桌面导航保持一行，手机／平板菜单可见且无横向溢出；5 种窗口的 964 次上下滚动采样依次识别八个栏目。桌面／高窗口／手机 24 次手动选择及布局事件保持通过，三个 `#news` 直接链接与恢复自动识别通过；无 JS 的 News 原生链接可用，所有检查无脚本异常。截图为 `preview/news-navigation-light-1440.png` 与 `preview/news-navigation-dark-390.png`，已查看。仅首页部署 HTML 有变化，其余部署文件与公开资产字节一致。

## About 研究主线与文案精简（2026-10-11）

- 用户审核后确认研究段以 LLMs for EDA 为主线，强调算法发现与面向不同设计的自适应优化，以 RTL recovery、logic synthesis、physical design 的既有工作作为基础。进一步确认简介直接采用缩写，并精简第二句。最新两句文案为：`My research focuses on LLMs for EDA, particularly algorithm discovery and design-adaptive optimization. Building on my work in RTL recovery, logic synthesis, and physical design, I explore LLM-guided optimization across the circuit design flow.` Research Interests 的 `LLMs for Electronic Design Automation` 标题提供 EDA 全称。
- 保持三段结构，身份／导师和学历段沿用。Research Interests、Tagline、搜索及分享摘要、CV 不改。本次仅替换首页研究段，并同步维护记录；构建、公开资产和差异检查通过后推送 master，由 GitHub Pages 发布。

## 简介标题精简（2026-10-11）

- 用户确认将首页正文标题 `About Me` 改为 `About`，与已有导航文字一致。保留 `#about`、标题 id、简介文案和布局；README 与当前格式规范同步采用 About。以下历史记录中的 About Me 指同一栏目。
- 修改首页模板并重新构建，通过构建一致性和差异检查后推送 master，由 GitHub Pages 发布。

## 高窗口导航补偿与手动导航优先（2026-10-10）

- 用户确认 2560×1440 最大化 Chrome 下 Awards 直接跳到 Hobbies、Teaching 被跳过；同类问题在 2560×1360 与 3840×2160 可复现。原因是旧版末段完整可见优先早于 Teaching 的正常进入位置，且高窗口的 Teaching 进入位置可能超过实际可滚动范围。用户审核后授权：根据实际布局补偿、保留正常窗口判断、所有段落手动导航优先。
- 自动识别读取实际区块坐标／高度、导航底部、CSS anchor offsets、根字号和页面可滚动范围；阅读内偏移为根字号的 1.5 倍，现有 16px 字号仍对应 24px。没有写死目标分辨率、补偿距离或主要触发像素。仅以 4px 做微小防抖与页底容差。
- 只在原末段进入规则会早于前段的正常进入位置时启用尾部补偿。此时暂停末段的完整可见优先，末段按正常位置或实际页底识别；前段获得其高度与可见正文高度较小值的一半作为阅读区间，必要时向前协调相邻区间。正常布局继续使用原末段完整可见／页底判断。自动上下滚动不修改 URL hash。
- 首页所有七个栏目统一手动优先：普通同页链接点击、直接片段与历史 hash 定位立即选中其所属栏目，`#paper-*`／`#award-*` 等深层片段也定位其栏目。平滑定位、图片／字体加载、窗口调整、More 展开收起、手机菜单和导航焦点变化均保留选择；页面滚轮、单指纵向滑动、翻页键，或原生定位结束后的滚动条操作恢复自动识别。侧栏／弹窗内部滚动、多指缩放、Ctrl／Command 滚轮缩放及修改键新分页点击不会取消当前选择。
- 使用原生锚点与浏览器平滑滚动，保留 reduced-motion；scrollend 与无该事件时的静止回退仅区分原生定位过程，不限定手动高亮的保持时间。已知布局引起的滚动锚定变化也保留手动选择。沿用 passive／requestAnimationFrame 合并更新，每次仅一个 aria-current，有变化才写入。
- 验收见 `preview/adaptive-navigation-validation.json`：12 种窗口、2716 次连续上下滚动采样；之前正常的 9 种窗口在相同位置及方向下与旧版逐项一致，3 种高窗口均按 Awards → Teaching → Hobbies／反向顺序识别。5 种桌面／平板／手机共 35 次手动栏目点击，图片加载、尺寸调整、菜单展开收起以及直接 Teaching 链接均通过。
- 另外验证三种桌面原生平滑滚动的 225 帧高亮稳定、真实手机触控、原生可见滚动条拖动、侧栏内部滚轮／键盘、深层论文 More 自动打开、带滚动锚定的两个 More 展开收起、补偿边界微动、跨补偿状态调整尺寸、两种窗口 200% 字号。两次无障碍扫描零报告项，无 JS 原生导航通过；所有浏览器检查无脚本异常。截图为 `preview/adaptive-navigation-2560x1440.png`。测试采用 Chromium 的视口模拟，不代替实体设备验收。
- 共享脚本缓存版本更新为 `20261010-navigation`，首页及 33 个图库同步；CSS 仍为 `20261009-stable-sidebar`。35 个 site 文件只改变主导航脚本及 34 页缓存版本，286 个部署文件、273 条公开资产及页面内容字节保留；固定侧栏、菜单收放、媒体／引文逻辑在导航块之外不改，CV 和私人资料不改。本地翻译草案继续不修改、不提交。
- README 更新为当前规则；经构建、JS 语法、公开资产与 diff 检查后推送 master，由 Pages 发布并核对线上首页、版本脚本、高窗口上下顺序与手动优先。以下旧导航记录中的无条件末段完整可见规则，以本节的条件补偿与手动优先规则为准。

## 期刊论文编号与 CV 更正（2026-10-09，上一版）

- 用户指出 J1／J2 颠倒，并授权修正网页及 CV。编号现按首次发表先后：J1 = The Lunar-Month-Interval Algorithm for Dating Oracle Bone Inscriptions（DADH 2025）；J2 = CB-EVO: Contextual Bandit Tuning with Evolutionary Search for Logic Synthesis（TODAES 2026）。编号与列表显示顺序／Selected／More 无关；甲骨文仍在 More，CB-EVO 仍在主列表。
- `content/profile.json` 的 label／id、研究方向对应 paper、`content/citations.json` 的对应记录一起更正。现在 `#paper-j1` 指向甲骨文，`#paper-j2` 指向 CB-EVO；BibTeX 文本、引用键、作者、题名、年份、DOI、PDF／Code／Journal 顺序全部保留。来源字段使用现用的 year-venue-short-title PDF 路径。历史文件名 `J1-CB-EVO.pdf`／`J2-Oracle-Bone.pdf` 继续作为原论文的兼容地址，不重新分配它们的内容。
- 公开 CV 源码及三份成品 `files/cv-wqtang.pdf`／`files/cv.pdf`／`files/Wuqian_Tang_CV.pdf` 同步修正，两篇期刊编号分别为 J2／J1，现有行顺序保留。三份成品字节一致；主链接及无查询参数格式沿用。
- 私人 Full／2Page／Original 中现有 CB-EVO 条目改为 J2，保持各自论文取舍和联系方式；源码、PDF、Original Word、求职／现用申请副本及两个现行 ZIP 同步。私人文件仅在原私人目录与仓库维护，不加入公开网站。旧申请历史归档不改。
- manifest 仍为 273 条，仅刷新三个 CV 的摘要／长度及主文件更正记录，其余 270 份公开资产字节不变。CSS／JS、照片、论文原文与 Slides 保持原字节，最新导航脚本仍为 `20261009-navigation`。本地翻译草案未修改或加入提交。
- 验收见 `preview/journal-numbering-validation.json`：公开三页版、私人三页版／两页版逐页文本只改变编号，编号之外的像素一致；所有现用 CV 副本、Word 与 ZIP 校对通过。桌面／手机两篇论文的编号、标题、直接定位、More 自动展开、实际 BibTeX 复制、研究链接和无脚本引文均正确。首页字节对比只变化编号及对应片段／引用标识。
- 经构建、公开资产检查与 diff 检查后分别推送私人资料仓库及公开网页仓库，由 Pages 发布，再核对线上首页与三个 CV 地址。后续新增期刊编号按首次发表顺序递增，不能按显示位置编号。以下历史记录中曾用的相反编号，以本节的新对应关系为准。

## 页尾导航高亮与统一识别（2026-10-09，上一版）

- 用户审核后授权优化自动高亮：高窗口中 Hobbies 很短，旧版 15%–40% 观察带无法覆盖它，即使滚到底仍选中 Teaching。改为单一位置计算，不依赖 IntersectionObserver 回调顺序。
- 正常阅读的判定线放在 CSS 的 scroll-padding-top 与区块 scroll-margin-top 合计之后 24px，并位于当前实际导航底部下方；上限为视口内部。按导航对应的区块顺序选择最近经过判定线的区块。进入／退出分别预留 4px，减少微小往返移动带来的闪动，并保证矮窗口点击导航也能及时选中目标。
- 对实际可滚动的页面，最后一个导航区块完整进入可视区域，或距离页底不超过 4px 时，优先选中它。完整可见的进入／退出也保留小幅容差。向上离开末段后重新依据正常判定线选择，不锁定 Hobbies，不修改网址 hash。
- 使用 passive 滚动事件与 requestAnimationFrame 合并更新，每帧至多执行一次导航计算；只有选中区块变化时才写 aria-current，始终只有一个当前栏目。resize、hashchange、pageshow、details toggle、字体就绪／加载、图片加载，以及页面布局／导航的 ResizeObserver 都调用同一个调度入口。
- 首页及 33 个奖项图库的共享 JS 缓存版本为 `20261009-navigation`；CSS 继续为 `20261009-stable-sidebar`。左侧栏固定／内部滚动、内容、照片、文件、图标、配色、项目页及链接行为沿用。35 个 site 文件仅为主脚本及 34 份 HTML 的脚本版本变化，其余 286 个 site 文件字节不变；个人资料、引用和资产清单也不改。
- 验收见 `preview/navigation-validation.json`：8 种桌面／平板／手机宽高，112 次区块上下定位、页底及距页底 50px、导航点击及 #hobbies 直达均通过；两次不额外滚动的窗口高度变化、两个 More 的展开／收起、10 次边界微动均正确。原生滚轮逐帧记录仅从 Teaching 切换到 Hobbies，未往返闪动。
- 两次桌面／手机无障碍扫描无报告项；手机菜单打开后导航到 Hobbies、延迟加载图片、照片与奖牌 WebP 弹窗、无 JS 原生定位、无首页导航的奖项图库均通过。预览为 `preview/navigation-{light,dark}-desktop.png`。构建、JS 语法、diff 及公开文件清单检查后推送 master，由 Pages 发布并核对线上导航。

## Hobbies 区块链接（2026-10-09，上一版）

- 用户授权将爱好区块由 `#beyond` 改为 `#hobbies`，明确不保留旧片段的兼容定位。
- 首页导航、区块 ID、标题 ID 和 `aria-labelledby` 同步更新。导航脚本按链接片段查找区块，无需修改；现有样式类名保持不变。
- 验收：构建及公开文件清单通过；1440×1000、1440×600、1024×768、390×844 四种窗口的直接定位、导航点击、手机菜单关闭和标题处理，以及关闭脚本后的原生定位均通过，无脚本异常或横向溢出。区块位置与导航高亮对比上版一致；较高桌面窗口在页尾仍可能高亮 Teaching，这是既有的观察区域规则，本次不调整。推送 master 后由 Pages 发布并核对线上片段。

## 双栏侧栏固定与滚动稳定性（2026-10-09，上一版）

- 用户审核后授权：桌面双栏始终固定左栏，页首与滚动后的位置一致；矮窗口在侧栏内部滚动，手机单栏保留原布局。移除原先 `profile.scrollHeight + header.offsetHeight + 40 > innerHeight` 就切换 `is-tall`／static 的规则；830／831px 附近不再出现窗口更高反而取消固定的问题。
- 屏幕宽度至少 1000px 时采用原生 `position: fixed`，正文明确放在网格第二栏；侧栏的自动水平位置沿用网格静态位置，宽度与网格共用 `--profile-width`（244px，1120px 及以下为 225px）。顶部共用实际导航高度与页面上边距（60px 或 48px），从页首到页尾保持相同位置，消除旧版先上移 21–35px 再吸附、回到顶部再下移的过程。
- 本次 Chromium 复现中，旧 sticky 在 1.25 倍设备比例下坐标不变但侧栏像素随滚动变化。原生 fixed 在相同复现条件下滚动前后像素一致；1／1.25／1.5／2 倍比例的逐帧位置和全视口侧栏截图比较均通过。测试仅为浏览器模拟，不将未经实机复现的现象概括为所有浏览器的行为。
- 新增内部 `.profile-scroll`，使用 vh／dvh 限制可见高度并预留底部 24px；内容超高时显示原生细滚动条，滚动正文不改变侧栏内部位置。10px 内边距配合负外边距保持原内容起点，保护头像角线与链接焦点框。29px／58px 角线、照片尺寸／比例、字号及短窗口的照片缩小规则保留。
- 只有双栏且实际超高时，滚动区获得 Tab 焦点、group 语义和 `Scrollable personal information` 可访问名称；原生滚轮／Page Down／End 可操作该区，CV 焦点能完整进入可见区域。可滚动区禁止继续把滚动传到正文；高度足够时移除这些属性，在侧栏上滚轮可正常滚动整页。没有键盘拦截脚本。JS 只在导航／滚动区尺寸变化或窗口 resize 时同步尺寸与焦点属性，不在滚动事件中改写侧栏位置。
- 999px 及以下以及打印时，内部 wrapper 使用 `display: contents`；手机／平板的子项网格选择器同步指向 wrapper 的子项，保持原照片、姓名、独立地名行、邮箱、社交链接与 CV 的实际位置。原手机菜单隐藏／显示、照片弹窗、BibTeX、More／Less 与返回主页规则保留。
- 首页、33 份相册和 404 的 main.css 缓存版本，以及首页／相册 main.js 均改为 `20261009-stable-sidebar`。Trinity 页面、项目 CSS／JS、科研图表和资源均不改。人物／课程／奖项／论文／引用数据、全部 273 份已登记资产（包括 CV、照片、PDF 与分享图）保持原字节；主页正文只增加侧栏 wrapper。维护中的本地翻译草案不加入提交。
- 验收见 `preview/stable-sidebar-validation.json`：80 组双栏宽高及页首／少量滚动／中段／往返滚动，3 组原生滚轮逐帧检查，2 组短窗口的独立滚动／CV 焦点／键盘 End，9 次窗口与布局断点往返，4 种设备比例的固定坐标和相同侧栏像素均通过。手机／平板六种宽度各 15 个关键组件与上版的坐标、字体及颜色一致；8 次浅／深色桌面／手机无障碍扫描无报告项。无 JS 和打印检查通过；模拟传统浏览器滚动条的五组水平对齐检查、高度足够时在侧栏上滚轮仍滚动整页的检查也通过。
- 预览为 `preview/stable-sidebar-{light,dark}-{1440x1000,1440x600,1024x831,390x844}.png`。通过构建、原公开文件清单、链接和资产摘要、JS 语法及 diff 检查后推送 master，由 Pages 发布，并核对线上正常／矮窗口、临界高度、手机版及实际资源版本。

## 中性深灰配色与全站链接规则（2026-10-08，上一版）

- 用户审核后授权：深色参考本地 JPG 的灰黑背景；所有网页／文件入口开新分页，所有返回主页链接在当前分页跳转，照片预览保留现有弹窗。参考图只用于配色核对，不作为网站资产上传。
- 深色页面 `#141414`，导航／研究卡片／照片和引用弹窗 `#1F1F1F`，正文 `#E8E8E8`，辅助文字 `#B3B3B3`，分隔线 `#363636`；按钮、时间线与文件分隔边框使用中性灰。链接保留 `#8DB8FF` 与既有重点标识。Trinity 的深色背景／界面卡片同步灰黑色，原科研图表、视频与系列配色保留。浅色、实时系统切换、减少动态效果与浅色打印沿用。
- 将原先只处理外部 HTTP 链接的生成规则改为 `link_targets()`：外部网站、本地页面和文件统一为 `target="_blank" rel="noopener noreferrer"`，无需 JS 才能生效。首页六份论文 PDF、News／Publications 的 Project、Trinity Paper／LICENSE.txt／NOTICE.txt 和无脚本的视频入口补齐；既有 CV、Slides、Student Evaluations、View Original 继续新分页。没有下载属性或 window.open 脚本。
- 所有回主页链接用 `data-navigation="home"` 明确标记并保持当前分页：33 个图库的姓名／顶部返回／底部返回、Trinity 顶部返回和底部署名，以及 404 返回，共 102 处。以后新增类似链接必须加同一标记。用明确主页 URL 而非 history.back，保证从外部直接访问子页面也可以返回。
- 页内片段导航、Back to Top、邮箱、More／Less 与 BibTeX 沿用原行为。主页的 Certificate／Photos 等普通点击仍弹出 WebP 预览；电脑右键、修饰键点击或无 JS 时可以新分页打开独立图库／预览。图库资源的页内片段继续定位或弹窗，View Original 始终新分页。没有添加单独的 Gallery 入口。
- 首页／相册／404 与 Trinity 的深色 theme-color 同步 `#141414`；两份 CSS 缓存版本改为 `20261008-neutral-dark`，主站 JS 保持 `20261008-resource-wrapping`。36 份页面的正文内容、原链接 URL／顺序在去除 target／rel／新增返回标记后与上一版一致；人物／课程／奖项／论文／引用、主站和项目脚本均不改。manifest 仍 273 条，仅更新 Trinity CSS 摘要与适配来源，其余 272 份资产字节保持。
- 验收和预览见 `preview/neutral-dark-validation.json` 及 `neutral-dark-home-{light,dark}-{390,1440}.png`、`neutral-dark-photo-{light,dark}-390.png`、`neutral-dark-bibtex-{light,dark}-390.png`。全站 36 页的本地引用和链接属性、浅色 CSS 保持、资源摘要均已核对；深浅各 9 个屏幕宽度、6 次相册检查、4 类无 JS 页面、实时主题往返、减少动态效果、浅色打印、手机菜单、照片翻页及引用复制通过；8 次桌面／手机／弹窗无障碍扫描无报告项。浏览器为 Chromium，手机和平板为模拟视口。
- 桌面／手机实际点击验证 32 次新分页打开与 14 次当前分页返回，照片弹窗、修饰键打开独立图库、无 JS 图库入口和 More 奖项返回均通过。PDF 点击测试用小型 HTML 响应代替 PDF 渲染，仅核对真实链接的新分页导航；PDF 成品仍通过独立文件存在与原摘要检查。共 39 处本地 PDF、8 处外部 PDF 链接，全部开新分页。
- 通过 build、JS 语法与 diff 检查后推送 master，由 Pages 发布，再核对线上首页、样式、相册、404 和项目页。

## 跟随系统的深浅模式（2026-10-08，上一版）

- 用户审核后授权加入自动跟随系统的浅色／深色模式；页面打开期间更改系统或浏览器偏好会实时同步，不需要刷新，也不在导航增加切换控件。沿用 CSS 颜色变量，通过 `@media screen and (prefers-color-scheme: dark)` 选择深色，仅 CSS 即可运行，没有新增主题脚本、存储或依赖。
- 浅色保留现有配色；深色页面 `#101827`、卡片和弹窗 `#172235`、正文／标题 `#E6EDF7`、辅助文字 `#A8B6C9`、链接 `#8DB8FF`、悬停链接 `#B7D2FF`、分隔线 `#2C3B50`。导航半透明背景、简介加粗文字、刊会徽章、PDF／DOI／BibTeX、时间线、助教荣誉说明、媒体载入提示、弹窗及关闭／翻页按钮的固定颜色均改为主题变量。浅色桌面和手机各 32 个关键组件的实际颜色、字体和尺寸与旧样式一致。
- 首页、全部 33 个奖项相册和 404 同步声明 `color-scheme: light dark`，头部在样式前放置相同声明；两份带 media 的 theme-color 分别沿用浅色 `#2458AD` 和深色 `#101827`。各浏览器按自身支持调整原生控件及地址栏。初次以深色访问直接应用深色，未出现先应用浅色的主题脚本。
- 颜色过渡为 180ms；手机导航保留 260ms 平移动画，媒体翻页和图框高度动画沿用原实现。系统启用减少动态效果时关闭过渡。深色规则只作用于屏幕；打印固定浅色并关闭颜色过渡，正文、图注与链接恢复浅色版配色。
- 照片、奖状、论文 PDF、WebP 预览、分享图与「唐」方印保持原始颜色和字节，不添加图片滤镜。头像装饰保持 29px／58px 和 2px 线宽；浅色继续 `#B5CBEA`，深色为 `#55729B`。字体、段落顺序、日期、内容、链接、More、Department 简写阈值和换行分隔规则均保留。
- Trinity 已有自动深色，保留原暖色背景与科学图表、视频和交互；补上早期 color-scheme／两套 theme-color 声明、180ms 界面颜色过渡和白底浅色打印。其 CSS 仍从原固定上游版本派生，新增适配写入 public-assets 来源记录和摘要；项目 JavaScript 与全部数据、图片、视频字节不变。
- 首页／相册／404 的 CSS 缓存版本和 Trinity project.css 均为 `20261008-system-theme`；主站 JS 继续 `20261008-resource-wrapping`。全部 36 份生成 HTML 的 body 与上一版一致；manifest 仍为 273 条，只更新 Trinity CSS 摘要，其余 272 个资产保持字节一致；人物、课程、奖项、论文、引用与私人资料均未修改。
- 验收记录 `preview/system-theme-validation.json`：浅／深色各 9 种尺寸（320、359、360、390、600、601、820、1024、1440px），无横向溢出，79 个分隔符与 53 个资源前缀保持换行规则；系统实时往返切换、初始深色、减少动态效果、手机菜单、WebP 弹窗翻页和 View Original、BibTeX 实际复制及手动复制回退均通过。6 次相册检查和 4 类无 JS 页面通过；8 次桌面／手机／弹窗无障碍扫描无报告项；主页和 Trinity 在深色系统下的打印实际为浅色。36 页元数据、全部本地引用、外部新分页和资产摘要核对通过。测试浏览器为 Chromium，设备尺寸为模拟视口。
- 预览为 `preview/system-theme-home-{light,dark}-{390,1440}.png`、`system-theme-photo-{light,dark}-390.png`、`system-theme-bibtex-{light,dark}-390.png` 和 `system-theme-print.png`。通过 build、JS 语法和 diff 检查后推送 master，由 Pages 发布，并核对线上首页、样式、相册、404 和项目页。

## 换行分隔符与新闻月份统一（2026-10-08，上一版）

- 用户确认新方案：`·` / `│` 只在前后信息同处一行时显示；后一组换到下一行时隐藏分隔符并保留换行，不让符号孤立在行首或行尾。Teaching 的教师、完整系所和评量链接仍在同一段落；奖项资源与说明、论文刊会信息、经历说明和首页图注共用此规则，不改变内容顺序。
- `Materials:` / `Announcements:` 与各组第一个资源作为不可拆分的行内前缀，如 `Announcements: [Official]`；后续链接可独立换行。待公布资源同样将标签与 `[to appear]` 绑定。首页、More 和独立相册使用同一生成函数。
- 严格小于 360 CSS px 时，奖项／新闻／相册的 `[Department]` 和 `[Department (2025)]` 显示为 `[Dept.]` 和 `[Dept. (2025)]`；360px 及以上保留全称。悬停标题和可访问名称保留完整来源说明。Teaching 的系所全称不简写，奖项日期仍在原来的左列，没有移动到标题上方。
- 布局在 resize、原生 details 展开、字体加载或字体/容器尺寸变化后合并到一个动画帧重新计算；每次先恢复自然布局，再逐组决定分隔符，避免反复隐藏／恢复导致抖动。无 JS 时不显示装饰分隔符，但标签与第一个链接仍绑定，所有原生链接、More 和 BibTeX 内容可用。
- Recent News 所有日期统一为英文三字母月份加年份：`Nov 2026`、`Oct 2026`、`Sep 2026`、`Aug 2026`、`Jun 2026`、`May 2026`。第一条 ICCAD 2026 CAD Contest 不再显示日期中的日；生成的 time 标签统一使用 `YYYY-MM`。资料中的完整日期仍保留作来源记录，新闻正文和末尾单个 `[to appear]` 保留。
- 后续按用户补充要求，Awards → More 的 `iccad-contest-2026` 显示日期也由 `Nov 8, 2026` 改为 `Nov 2026`，与 Recent News 一致；资料中的 `datetime: 2026-11-08` 与会议日期来源仍保留。More 归属、左列日期排版和两组 `[to appear]` 沿用。
- 前述换行调整未修改 CV、课程/奖项/论文数据、引用、图片和 PDF；manifest 仍为 273 条，全部已登记资产保持字节一致，618 个原有锚点的地址、属性与顺序保留。首页与全部相册 CSS / JS 缓存版本统一为 `20261008-resource-wrapping`；翻译草案仍只在本地。
- 前一项已授权的私人资料整理现已完成：三份助教评量源报告按六个课程／学期归入对应的三个 `Awards_and_Honors` 获奖目录，Computer Architecture 保留两页续页，原七页完整。采用 `Evaluation_YYYY_Spring/Fall_NTHU_Course_ZH.pdf`；核对并推送 `wuqian-profile/main` 的 `2524715` 后，删除根目录三个原报告。详见私人 `Organization_Plan.md` 第 31 节。公开五份课程 PDF 和 CV 不受这次归档影响。
- 验收记录为 `preview/resource-wrapping-validation.json`：14 种代表宽度、332 个逐像素宽度、9 次相册检查、字体变化与往返 resize、More 收合及深链接、无 JS、桌面/手机无障碍扫描均通过；79 个行内分隔符按所在行显示或隐藏，53 个资源前缀保持标签与首个资源同行，无横向溢出或脚本错误。既有照片 WebP 弹窗和 BibTeX 复制通过回归检查。截图为 `preview/resource-wrapping-{teaching,news,award}-{320,390,1440}.png`。
- 通过 build、精确公开清单、JavaScript 语法与差异检查后发布 `master`，并核对 Pages 部署及线上首页、样式、脚本和代表相册的实际内容。

## 行内分隔符与 CV 单行排版（2026-10-08，上一版）

- 用户审核后授权：Teaching 的资源格式改为 `教师 · 系所 · [Student Evaluations]`。新增浅灰中点与评量链接作为一个行内不可拆分的整体，窄屏时一起换行；保留每门课程一个链接、原有字体、学期提示和新分页属性，没有单独的资源段落。
- 修改前浏览器检查发现手机端若干 Awards & Honors 条目会把 `│` 留在上一行末尾，例如 320px 下的 MLCAD、ISPD、CADathlon 和待公布的 ICCAD 2026。现在将 `│` 与 `Announcements:` 标题绑定换行，后面的公开链接仍可独立折行；保持 Materials / Announcements、资源顺序、颜色及符号。共用生成函数同时修复首页奖项、More、Recent News 中相同资源行及相册页。
- CV 的 Hardware Security 改用 `Profs. Yu-Guang Chen and TingTing Hwang, Institute of Information Security`，两位教师及系所全称均保留，课程仍为 11 bp，右侧 Spring 2026 保持单行对齐，正文结束至日期空隙约 14 pt。该课程不再需要续行，两页版下边距恢复为原来的 36 bp。完整版 / 两页版 / 公开版保持三页 / 两页 / 三页。Original Word 的该课程也移除手动换行、使用复数称谓，并恢复原下边距。
- CV 源码、各 PDF 成品、Original Word/PDF、求职/申请副本及两份现行 ZIP 已同步。公开三个 CV 地址字节一致；主入口仍为 `files/cv-wqtang.pdf`，不加查询参数。两份邮箱等既有内容保留。
- manifest 仍为 273 条，仅更换三个 CV 的摘要；其余 270 份资产保持原字节，包括五份课程评量 PDF。课程/奖项数据、论文、BibTeX、新闻文本、照片与分享图不变。首页及全部相册 CSS 版本为 `20261008-inline-resources`，JavaScript 保持原版本；本地翻译草案与三份原评量文件保持原状。
- 验收见 `preview/inline-resources-validation.json`：14 种视口宽度及 320–600px、980–1030px 共 332 个逐像素宽度，逐条核对 20 个奖项分隔符和五个 Teaching 中点；无孤立行尾、无横向溢出。额外检查独立相册、无 JS、桌面/手机无障碍、CV 单行位置与字号、各副本和 ZIP、原资料摘要及全部本地链接。截图 `preview/inline-teaching-*.png`、`preview/inline-award-*.png`、`preview/inline-cv-teaching.png` 供复查。
- 通过检查后推送私人 `wuqian-profile/main` 与公开网页 `master`，由 Pages 发布并核对线上首页、样式、三个 CV 及代表相册的实际内容。

## Teaching 评量与 CV 系所更正（2026-10-08，上一版）

- 用户确认 Hardware Security 的系所原来写错，现统一为 `Institute of Information Security`。依据为清华大学正式课程 `11420IIS500800`（https://eeclass.nthu.edu.tw/course/info/31565）和研究所英文官网（https://iis.site.nthu.edu.tw/?Lang=en）；两位教师及 Spring 2026 学期保留。侧栏本人 Department of Computer Science 的系所不受影响。
- 每门已有评量的课程仅有一个 `[Student Evaluations]`，直接接在教师 · 系所的同一段落末尾；不另建资源行、不展示分数或人数。链接为本地 PDF，在新分页打开，没有下载属性；手机宽度不足时允许自然换行。可访问名称和悬停提示列出实际评量学期，不把 Fall 2025 报告暗示成 Fall 2024。
- 三份学年报告整理为五份课程 PDF，存于 `site/files/teaching/`，共七页。Advanced Logic Synthesis 合并两个学期，Spring 2026 在前、Spring 2025 在后；Computer Architecture 保留连续两页，第二页含匿名评语的续页。其余 Hardware Security、Introduction to Integrated Circuit Design、Design Automation (I) 各一页。Introduction to Programming 的 Fall 2026 尚无本次评量，不补造链接。
- 拆分/合并保留原生 PDF 页面，全部统计与匿名评语完整保留；每页文本及逐像素渲染均与源页一致。原始三份报告继续留在私人工作目录，未删除或更改。manifest 记录每份课程文件的来源学期、课程编号、源报告页码及 SHA-256。以后课程有新学期报告时更新该课程 PDF 的来源记录、链接提示和 manifest，而不是只覆盖文件。
- 公开 CV 源码及 `files/cv-wqtang.pdf`、`files/cv.pdf`、`files/Wuqian_Tang_CV.pdf` 同步更正，三个 PDF 字节一致，主链接继续没有查询参数。公开版仍为三页，既有两邮箱、字号、间距及论文内容保留；较长系所单独续行，学期日期仍在首行右侧。私人 Full / 2Page 源码与 PDF、Original Word/PDF、求职/申请目录副本及两份现行 ZIP 同步更正；私人完整版三页，两页版两页。两页版下边距调整为 20 bp 以容纳一条续行，其余字号/间距保留。Original PDF 同步经内容核对的两页 LaTeX 成品。个人资料副本仍在私人目录，不加入网站仓库。
- manifest 由 267 增至 273 条：新增五份课程 PDF 的记录，并将原本单独白名单允许的 `files/cv.pdf` 兼容文件补录为有摘要的 manifest 资产。三个 CV 同步更换，265 份其他原有 manifest 资产字节保持不变；没有额外增加第四份 CV。首页与全部相册 CSS 缓存版本为 `20261008-teaching-evaluations`，JavaScript 版本不变。新闻、奖项、论文资源顺序、BibTeX、头像及分享图沿用上一版；翻译草案不纳入提交。
- 本轮验收见 `preview/teaching-evaluations-validation.json`；截图 `preview/teaching-evaluations-desktop.png` 与 `preview/teaching-evaluations-mobile.png`。检查四种视口、无 JavaScript 的本地 PDF 链接、系所及学期对应、完整页面保留、CV 别名一致、公开清单及旧资产摘要。构建检查后推送 master，通过 GitHub Pages 发布并核对匿名线上首页与八个 PDF 地址。

## CB-EVO 官方代码链接（2026-10-08，上一版）

- 用户授权为 CB-EVO（J1）加入 Code，放在 BibTeX 前。仓库为 `https://github.com/sallyliu921/CB-EVO`，正式论文第 25 页脚注 1 直接给出该地址，仓库说明与论文题名相符；数据记录核对来源与日期。
- J1 资源顺序为 DOI / PDF / Code / BibTeX，Code 沿用统一资源按钮，在新分页打开并带 `noopener noreferrer`。仅更新该篇链接、生成首页及维护说明；PDF、引用、公开资产清单、Teaching、奖项与新闻保持上一版。
- 三份新助教评量 PDF 仍在私人工作目录，仅用于讨论展示方案，未复制、拆分或加入公开网站。本轮发布不包含这些文件；评量方案等待用户审核。

## HyPAS Slides（2026-10-08，上一版）

- 用户授权将工作目录的 `HyPAS(1).pdf` 加入 HyPAS（C15）论文条目，并在上线核对后删除外部原文件。网站副本为 `site/files/slides/2026-dac-hypas-slides.pdf`，11 页、3,123,316 bytes，题名和作者已与论文核对；保留原始 PDF 字节，SHA-256 为 `1cd74e7fd6620481bcbf2e0c37d3d389fd6d84dca6d60cc1e232546e480ea75b`。
- HyPAS 资源顺序为 DOI / PDF / Slides / BibTeX，与 TAPCO 一致；Slides 新分页打开，没有下载按钮或 download 属性，无 JS 时仍可查看。沿用已有构建与样式，不新增渲染逻辑。
- 更新论文链接、公开 manifest、生成首页及维护说明。manifest 从 266 增至 267 条，只新增这一份 Slides PDF；其他论文资料、引用、照片、CV、奖项及新闻保持上一版。ICCAD 2026 Recent News 句末仍仅为单个 `[to appear]`，Awards 保留两组占位。本地翻译草案不纳入提交。
- 构建一致性、文件清单与链接顺序通过检查后推送 master，由 Pages 发布；核对匿名首页、Slides 的 HTTP 200 / application/pdf 和原文件摘要，再删除外部 `HyPAS(1).pdf`。未来替换 slides 时同步文件及 manifest，保持年份在前的命名与本地链接。

## Recent News 待公布标记精简（2026-10-08，上一版）

- 按用户补充要求，最新新闻完整显示为 `Our team has been selected for an Honorable Mention in Problem A of the ICCAD 2026 CAD Contest. [to appear]`，句末仅一个浅灰纯文本占位，不显示 Materials、Announcements 或分隔符。
- 新闻使用独立的 `resources` 项：`label: "to appear"`、`pending: true`；构建支持直接渲染方括号占位。Awards → More 继续保留 `Materials: [to appear] │ Announcements: [to appear]`，日期和 TAPCO Slides 保持上一版。
- 以后公开资源可用时，分别更新奖项分组与新闻句末链接。本轮只更新新闻数据、渲染支持、生成首页和维护说明；检查电脑／手机显示及构建一致性后推送 master，由 Pages 发布。

## TAPCO Slides 与 ICCAD 2026 Honorable Mention（2026-10-08，上一版）

- 用户授权将工作目录中的 `TAPCO_MLCAD2026_Presentation.pdf` 加入网页，上线确认后删除外部原文件。网站副本为 `site/files/slides/2026-mlcad-tapco-slides.pdf`，15 页、1,328,288 bytes，原始字节保留；SHA-256 为 `42b8279bb0ba3ee13c420d32c50b465f200fad6a8b04da3ba1980e4611c3b815`。Slides 内容的实际报告日期为 Sep 8, 2026，与本次新增 ICCAD 奖项日期无关。
- TAPCO（C17）资源顺序为 DOI / PDF / Slides / BibTeX，沿用统一按钮样式。Slides 用新分页与 `noopener noreferrer`，没有下载属性；无 JavaScript 时仍可查看。后续 slides 统一保存为 `files/slides/年份-会议-短题名-slides.pdf`，构建要求链接为现有的本地 PDF，并纳入公开 manifest。
- 根据用户提供的主办方通知，新增 `Honorable Mention (Problem A), ICCAD CAD Contest`，放在 Awards → More 第一项；描述仅为官方完整题名 `LLM-Assisted Netlist Exploration and Transformation`，依据 [2026 官方题目列表](https://www.iccad-contest.org/2026/Problems.html)。不公开邮件、回复表或尚未提供的通知附件。
- 用户指定奖项与 Recent News 的日期均用 ICCAD 会议第一天。已核对 [ICCAD 2026 官网](https://iccad.com/2026)，会议为 Nov 8–12, 2026，故记录 `Nov 8, 2026` / `2026-11-08`；在当前 Oct 8 的维护时间这是未来会议日期。新闻写 `Our team has been selected for an Honorable Mention in Problem A of the ICCAD 2026 CAD Contest.`，不声称已出席颁奖。
- 奖项与新闻使用同一资源行 `Materials: [to appear] │ Announcements: [to appear]`。占位为浅灰纯文本，不生成失效链接；`pending_resources` 记录待公布分组，新闻的 `award_resources` 引用相同奖项数据。某组已有实际资源时自动替换该组占位，之后删除对应待公布标记。当前不加入比赛介绍页或尚未公布结果的网页。
- 新奖项没有媒体，构建不生成空相册或对应 sitemap URL。当前 Awards 为 17 条 Selected / 16 条 More，另有 1 条爱好奖项；原有 33 个相册、87 份媒体归属不变。论文为 22 篇、5 条 Selected / 17 条 More，Recent News 共 6 条。
- 公开 manifest 从 265 增至 266 条，仅新增 Slides PDF；此前全部资产摘要和字节保持一致。CSS 缓存参数为 `20261008-slides-award`，JS 不变。Google 验证标签、新头像、分享图、CV 与所有引用内容继续保留已确认版本。本地翻译草案 `MULTILINGUAL_NOTES.md` 不纳入本轮提交。
- 验收记录 `preview/tapco-slides-iccad-2026-validation.json`，截图为 `preview/tapco-slides-{1440,390}.png`、`iccad-2026-news-{1440,390}.png` 和 `iccad-2026-award-{1440,390}.png`。1440 / 820 / 390 / 320px 下奖项 More 归属、完整日期、共享占位、Slides 顺序和新分页、BibTeX 实际复制、深链接、原有 IWLS 奖状弹窗与无横向溢出通过；电脑／手机针对新增内容的无障碍扫描无报告项，无 JS 展开与 Slides 通过。静态核对旧资源渲染不变、所有旧资产和引用不变、sitemap 仍为 35 页面 / 95 图片引用 / 92 唯一图片；构建一致性、JS 语法和 diff 检查通过后推送 master，由 Pages 发布。
- 后续在官方结果、证书或照片公布时更新 `iccad-contest-2026`：核对本人团队与 Problem A，添加明确的结果／公告 URL，将 Materials 更新为已审核奖状／照片及 WebP 预览，补充 manifest 和图注后重新构建。媒体归属必须独立，不复用其他 Problem 的合照；有媒体后才自动生成相册。上线后核对主页与 Slides 的匿名 HTTP 响应、PDF 摘要，再删除工作目录中的同名原 PDF，不能删除其他资料。

## 首页 Tagline（2026-10-07，上一版）

- 用户指定将 About Me 上方文字改为 `AI FOR EDA · OPTIMIZATION ACROSS RTL, LOGIC SYNTHESIS, AND PHYSICAL DESIGN`。沿用原蓝色、全大写、字号与字距，在窄屏自然换行；当前说明以这句为准。1440 / 390 / 320px 浏览器检查无横向溢出，分别显示为 1 / 2 / 3 行；构建一致性与公开文件清单通过。修改首页模板并重新构建后推送 master 发布。

## CV 文件名与系所中文链接（2026-10-07，上一版）

- 用户指定将 CV 主文件名改为 `cv-wqtang.pdf`。首页链接为 `files/cv-wqtang.pdf`，不带查询参数，点开后网址为 `https://wuqian-tang.github.io/files/cv-wqtang.pdf`；继续使用新分页查看 PDF。
- PDF 内容保持原字节，旧 `files/cv.pdf` 和 `files/Wuqian_Tang_CV.pdf` 留作兼容副本。新主文件加入公开 manifest；以后编译 CV 时同步三份 PDF 及相应摘要，不能只更新旧文件。当前公开资产清单共 265 条。
- 按用户补充要求，左侧栏系所链接使用中文官网 `https://dcs.site.nthu.edu.tw/`；NTHU 使用英文官网 `https://nthu-en.site.nthu.edu.tw/`。两项均继续新分页打开；这条最新语言选择取代上一轮的系所英文链接。
- 更新首页模板、生成首页和维护说明；构建一致性与公开清单检查通过后推送 master，由 Pages 发布，再核对新链接的 HTTP 状态、PDF 类型及内容摘要。其余网页内容沿用已确认版本。

## 系所与学校英文链接（2026-10-07，上一版）

- 左侧栏 Department of Computer Science 新增官方英文主页 `https://dcs-en.site.nthu.edu.tw/`；National Tsing Hua University 改为学校官方英文主页 `https://nthu-en.site.nthu.edu.tw/`。About Me 中的 NTHU 链接同步使用英文入口；构建统一加上新分页及 `noopener noreferrer`。
- 两个目标均已核对官方中文站的英文入口及实际英文页面，HTTPS 访问 HTTP 200。文字、布局、头像和分享图继续沿用已确认版本；更新时间仍为当天 2026-10-07。
- 修改 `content/homepage.html` 后重新构建，检查公开文件清单、生成一致性及链接属性；推送 master 后由 Pages 发布并核对线上首页。学校使用官方英文入口，系所语言以本文最新记录为准。

## 新头像与个人分享图（2026-10-07，上一版）

- 用户已确认采用新浅蓝衣服、白底头像，并授权直接更新和上线。来源为工作目录的 `photo.png`，1122×1402、1,918,886 bytes；原文件未修改，SHA-256 为 `a9dc63065c516797b02148886be4981a28ae51b27a0a0e8ea6bdf91149b4515b`。原 PNG 不复制到公开 `site/`。
- 新公开头像为 `assets/images/profile-20261007.webp`，800×1000、43,832 bytes，Lanczos 缩小、WebP quality 86 / method 6；文件保留原构图。网页通过居中 `object-fit: cover` 和 `aspect-ratio: 413 / 603` 收紧两侧，约对应原图左右各 81px，不裁掉头顶或肩部。桌面 / 平板 / 手机既有宽度、圆角及右上 29px、左下 58px 浅蓝角线保持原规范；原 `assets/images/profile.jpg` 保留以兼容旧链接。
- 个人分享图换用新头像，1200×630、既有文字和布局。新增 `social-preview-20261007-v1.png`（157,918 bytes）与 RGB JPEG `social-preview-20261007-v1.jpg`（122,957 bytes，quality 95、4:4:4、optimized）。首页及全部 33 个相册的 OG / Twitter / image_src 使用同一绝对 HTTPS JPEG 地址；旧分享图继续可访问。Trinity 子页及其独立分享图保持上一版。
- CSS 缓存版本改为 `20261007-profile`；JS 版本不变。首页及相册的更新时间为 2026-10-07，sitemap 头像地址同步；35 个页面 URL、95 处图片引用、92 个不同图片 URL 的数量不变。Google 验证标签保留。
- 验收记录为 `preview/profile-update-validation.json`，截图为 `preview/profile-20261007-{1440,820,390,320}.png`，另有 `profile-20261007-crop.png`。实际浏览器确认新 WebP 解码、413:603 显示比例、手机邮箱 / 地点对齐、无横向溢出、无 JS 头像可见；普通浏览只请求新约 44 KB WebP，不请求原 PNG 或旧头像。人工查看电脑、平板、小手机及分享图，确认头部和肩部构图完整。
- 当前 22 篇论文、5 篇 Selected / 17 篇 More 和全部论文、奖项内容保持既有记录。上一版 261 个 manifest 资产逐字节不变，新清单共 264 条。构建一致性、公开文件清单和 JS 语法通过；本轮随 master 推送由 GitHub Pages 发布，维护时核对最新工作流及线上首页、新头像和分享图。翻译草案 `MULTILINGUAL_NOTES.md` 仍只留本地，不纳入本轮提交。
- 以后换头像时同步修改 `content/homepage.html`、`content/social-preview.html` 与 `scripts/build.py` 的 sitemap 头像入口，记录新派生文件参数及摘要；重新生成 PNG / JPEG 分享图，更新个人页面模板中的版本地址后运行构建。分享平台已生成的卡片可能保留缓存，本轮不声称清除其服务端缓存。

## Trinity 移入 More 与项目页字体调整（2026-10-06，上一版）

- 用户要求直接修改并上线。Trinity `[P1]` 移入 Publications → More 的 2026 年分组，位于该年首项；当前共 22 篇，5 篇 Selected、17 篇 More。Recent News 的 Oct 2026 新闻与 Project 链接继续作为子页入口，`#paper-p1` 直接访问会自动展开 More。
- 项目页正文使用与主页完全相同的系统无衬线字体栈，正文 15px / 1.75 行高，简介 16px；主标题从原来的最大 48px 降为 26–32px，栏目标题与主页统一为桌面 25.6px、手机 23.2px，字重 650。作者为桌面 14px / 手机 13px，机构、图注与公式说明 13px；子标题约 16px，表格和引用代码相应缩小。保留数学字体 STIX Two Text 和数据等宽字体 JetBrains Mono，避免公式与数值阅读受影响。
- 仅调整 P1 的 selected 状态、项目 CSS 和 CSS 缓存版本 `20261006-trinity-typography`。原题名、正文、作者、引用、项目 JS、图表、视频、PDF 和分享图保持一致；CSS 的公开资产摘要已更新。Inter 字体仍用于分享图源码，不删除既有已审核字体资源。
- 验证记录为 `preview/trinity-typography-validation.json`，覆盖 1440 / 1024 / 820 / 390 / 320px：实际字体与主页匹配、无整页横向溢出、More / 2026 归属、深链接自动展开、BibTeX 实际复制、交互控制及无 JS 原生展开通过；电脑、手机浅色及手机深色的 3 次自动无障碍扫描无报告项。新截图为 `preview/trinity-typography-*.png` 和 `preview/trinity-more-*.png`。构建一致性与公开资产摘要检查通过；本轮随 master 推送由 Pages 发布，维护时仍核对最新工作流和线上实际内容。

## Trinity 预印本与项目子页（2026-10-06，上一版）

- 用户审核并授权加入 Trinity 新闻、预印本条目和原宣传页的完整本地副本。Recent News 最上方新增 Oct 2026，文字为 `Trinity, our new preprint on generative floorplanning, is now available on arXiv.`，句末资源为 `[Project] [arXiv] [Code]`；Project 指向本站子页，外部链接继续新分页。
- 新子页为 `https://wuqian-tang.github.io/projects/trinity/`，保留原页配色、完整论述、十位作者顺序、机构、共同一作与通讯作者标记、图表、统计表、实际模型输出的交互示例及 30/60/100-block 视频。顶部增加 Back to Homepage，底部保留 Kohaku Lab 署名并补原页、本站托管、LICENSE 和 NOTICE。没有向聊天平台发消息或发布宣传帖。
- 以 gh-pages 固定版本 `8ad62521a0f486a32db33e77255b5ae4d9aa3e43` 为来源，原 HTML 和逐文件摘要留在 `content/projects/trinity/`；科学图片和六个视频字节保持一致。代码 LICENSE / NOTICE 来自 main 版本 `51334c5701945fd31f7b7f6797c85f2cb7098a6a`。本站副本明确标注原始来源。
- Publications 首位新增 `[P1]`，完整题名为 `Trinity: One Differentiable Physics for Training, Refining and Scoring Generative Floorplanners`，标注 arXiv / Preprint / 2026，arXiv:2610.04957，Submitted Oct. 4, 2026。前两位作者带共同一作星号，本人加粗。共 22 篇，6 篇 Selected、16 篇 More；J/C 编号、旧引用和原有论文/奖项归属保持稳定。
- 官方 arXiv v1 PDF 存入 `files/papers/2026-arxiv-trinity.pdf`，共 85 页、3,395,620 bytes。原页 arXiv soon 和 citation to appear 替换成真实链接和已核对引用；不把预印本标成会议录用。项目资源为 Paper / arXiv / Code / Models / BibTeX，无下载按钮。P1 资源行最后仍为 BibTeX。
- 预印本引用依据官方 arXiv BibTeX 和 PDF，保存为 `@misc{trinity2026,...}`，含完整作者、eprint、archivePrefix、primaryClass、url 与 arXiv preprint note。构建脚本验证其字段，并将项目模板的 `{{PROJECT_BIBTEX}}` 替换为同一份引用。项目顶部和底部可一键复制，拒绝或缺少剪贴板 API 时滚到引用并选中文本以手动复制；无 JS 仍显示引用与视频直达链接。
- 三种视频各有真实演示帧生成的 WebP poster（17.833333 秒、宽 1400px、quality 86），保持各自实际画面比例。视频进入视口才加载，离开或后台暂停；仅加载浏览器支持的编码。733,825 bytes 的交互轨迹 JSON 接近所在栏目时才加载，离开视口停止动画；减少动态效果时视频不自动播放、交互显示最终帧。项目字体本地托管，并附 Inter / JetBrains Mono / STIX Two Text 的 SIL OFL。
- 子页独立分享图为 1200×630，采用实际 FloorSet 布局、Trinity、大字号方法说明、Training / Refinement / Scoring、arXiv 编号与本站地址；JPEG 129,415 bytes，保留 PNG 和 `content/projects/trinity/social-preview.html` 源码。子页有独立 canonical、Open Graph / Twitter large-card 与 ScholarlyArticle JSON-LD；首页分享图和 Google 验证标签保持原值。
- sitemap 增加项目页及 4 个研究图/分享图，现有 35 个页面 URL、95 处图片引用、92 个不同图片 URL。公开资产 manifest 共 261 条；发布仍仅限 `site/`，源页面快照、预览和本地翻译草案不发布。
- 本轮验证记录在 `preview/trinity-browser-validation.json` 和 `preview/trinity-static-validation.json`，截图为 `preview/trinity-*.png`。六种尺寸（1440 / 1024 / 844 / 820 / 390 / 320px）无整页横向溢出，全部完成视频切换、实际播放、交互控制及复制检查；深色模式、减少动态效果、复制拒绝与无 JS 回退通过。5 次自动无障碍扫描无报告项；为本地适配提高深色说明文字、表格异常值的对比度，手机演示按钮至少 44px，宽表格可键盘聚焦滚动。静态验证确认 36 个 HTML 页、674 处本地引用、112 个外部新分页锚点及全部资产摘要。继续维护时先查看这两份报告、最新 Pages 工作流与实际线上内容。
- 网站内容提交 `4eded7402a94f69b7d486368a69fb1f34629bc27` 已通过 Pages 工作流 [37434940463](https://github.com/wuqian-tang/wuqian-tang.github.io/actions/runs/37434940463) 上线。线上首页、子页、sitemap、PDF、JS / CSS、交互数据、字体和分享图均 HTTP 200 且字节与本地一致；三种视频均支持 HTTP 206 分段读取。实际 HTTPS 电脑和手机浏览器完成新闻跳转、引用复制、交互示例、100-block 视频播放及返回首页检查，无脚本错误。详情见 `preview/trinity-live-validation.json`；爬虫 UA 可读取分享元数据，但不等同于实际聊天平台卡片测试。
- 后续论文出现新 arXiv 版本或正式发表时，分别核对 arXiv / 出版方元数据、PDF、`profile.json`、`citations.json`、项目页和 manifest；预印本正式录用后再更新 venue/status，保留已有 P1 引用锚点或明确兼容，不凭日期推断录用。原宣传页有后续变更时先比较固定版本再更新本地副本，不能盲目覆盖本站适配。

## 资料命名与图片搜索信息（2026-10-06，上一版）

- 用户审核并授权实施：文件名不加姓名，年份在最前面。活动、比赛资料使用 `年份-活动-资料类型-序号`，例如 `2026-iwls-contest-photo-1.jpg`、`2026-iwls-contest-certificate-1.jpg`；对应 WebP 使用同一主体加 `-preview.webp`。统一小写、连字符，现有相册目录、相册页面地址和奖项锚点保持稳定。
- 206 个文件完成重命名，逐一核对新旧 SHA-256 一致；原图、PDF、WebP 和 PDF 用于生成预览的 JPEG 都没有重新编码。完整映射及迁移时摘要记录于 `content/asset-renames.json`；引用、公开 manifest、预览编码记录和 `optimize_images.py` 的原始图片入口同步更新。
- 跨年合并条目按每份资料的实际年份分别命名。助教奖加颁奖月份：`2025-08-nthu-outstanding-ta-certificate.pdf` 对应 Spring 2025；`2026-02-nthu-outstanding-ta-certificate.jpg` 对应 Fall 2025；`2026-08-nthu-outstanding-ta-certificate.pdf` 对应 Spring 2026。Excellent 奖杯为 `2026-08-nthu-excellent-ta-trophy.jpg`。同次颁奖照片按 `photo-1`、`photo-2` 区分；说明保留学期和颁奖年月，不把颁奖年份直接当作教学学期。
- 五篇论文分别改为 `2026-todaes-cb-evo.pdf`、`2026-mlcad-tapco.pdf`、`2026-dac-hypas.pdf`、`2024-date-hybrid-approach.pdf`、`2025-dadh-oracle-bone.pdf`。CV 主入口为 `files/cv.pdf`；头像、品牌和分享图继续使用功能或版本名称。论文编号、正式题名、作者、DOI、BibTeX 和 CV 内容保持现有记录。
- 已查看 26 张活动照片，逐张区分团队颁奖、获奖者合照、证书展示等场景；全部 87 份媒体都有独立 `alt` 字段。相册、弹窗和首页三张活动照片统一使用同一份准确说明，可见图注保持简短。不能确认本人入镜的现场照仅描述实际活动，不强行写本人在照片中；CAD Contest 照片继续独立归属于对应 Problem。
- sitemap 现在包含首页及全部 33 个相册，共 34 个页面 URL；采用当前的 `image:image` / `image:loc`，共 91 处图片引用、88 个不同图片 URL（头像加 87 张 WebP）。不使用已经废弃的图片 caption/title 标签。Google 验证标签和现有 sitemap 地址保持不变，页面更新日期为 2026-10-06。
- 六个旧论文 / CV PDF 地址保留字节一致的兼容文件，不作为页面主入口，也不放入 sitemap；合计增加 11,624,478 bytes 的发布文件，不影响正常网页浏览的图片请求。以后更新对应 PDF 时同步旧兼容副本及 manifest 摘要。旧奖项图片、奖状和预览的直达链接由 Pages 404 页做客户端跳转；这不是 HTTP 301，也不能保证第三方旧图片内嵌地址继续有效。不能通过重新复制所有大图来兼容，否则会大量增加发布体积。
- 首页和相册 JS / CSS 缓存版本为 `20261006-asset-names`。弹窗和页面仍请求 WebP，只有 `View Original` 打开原 JPEG / PDF。没有增加多语言或访问统计，本地 `MULTILINGUAL_NOTES.md` 仍不纳入本轮提交。
- 本轮验收记录为 `preview/asset-naming-validation.json`，包括文件摘要、35 个 HTML 页面、全部本地引用、外部链接新分页、教学学期与日期、sitemap 结构，以及浏览器图片加载、相册、弹窗、手机滑动和旧链接检查。新截图为 `preview/naming-iwls-1440.png`、`naming-iwls-390.png`、`naming-teaching-mobile.png`。
- 后续可在 2026-10-13 起通过 Search Console 复查 sitemap 处理情况和 IWLS 等相册页面的索引状态；图片搜索表现需待 Google 实际抓取、收录后查看。文件名仅提供轻微主题线索，不能承诺某个搜索词的排名或收录时间。参考 [Google 图片说明](https://developers.google.com/search/docs/appearance/google-images)与[图片 sitemap 文档](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps)。已有论文 DOI 待激活等后续事项继续按下文记录跟进。

## 图片弹窗统一 WebP 与按需原图（2026-10-05，上一版）

- 用户审核并授权实施：首页三张活动照片、奖项与爱好相册、弹窗及翻页均使用现有 WebP 预览。补齐 Hobbies 羽毛球弹窗的遗漏，从约 4.8 MB 原 JPG 改为 137,866 bytes 的 787 × 1400 WebP；普通照片和奖状继续沿用现有预览尺寸与质量。
- 首页照片锚点直接指向 WebP，原文件另存于 `data-original`；右键、新分页以及禁用 JavaScript 时也打开预览。只有 `View Original` 打开对应 JPEG 或奖状 PDF，新分页属性保持一致。构建脚本移除原文件回退，弹窗加载器仅接受 WebP；预览失败显示提示，不自动请求原图。
- 弹窗直接插入已解码的预览，避免重复解码。最多缓存 6 张解码图片；当前图显示后仅预加载前后一张。翻页加载期间保留当前图，180 ms 后显示小型加载提示，准备好后沿用渐隐、位移动画。关闭或新请求会取消过期界面更新及尚未执行的预加载；快速关闭、重开不会被上一轮异步关闭事件清空。
- 网页内羽毛球半身裁切继续由现有 CSS 控制，弹窗仍裁去顶部 25% 窗帘。手机箭头保持在照片下方，触摸滑动、键盘及 Escape 正常；加载提示和翻页尊重减少动态效果偏好。
- 首页和 33 个相册的 CSS / JS 缓存版本更新为 `20261005-webp-viewer`。图片、PDF、公开 CV 及资产 manifest 没有重新编码或修改字节。
- 验收见 `preview/webp-viewer-validation.json`：87 份唯一媒体均实际在弹窗解码，浏览与翻页无原文件请求；1440 / 820 / 390 / 320 px 下首页照片、裁切、边界、缓存翻页和原图按钮通过。另验证桌面键盘、手机真实触控、慢网保留当前图与加载提示、预览失败、关闭后重开、减少动态效果、无 JS WebP / MIME 回退及独立相册。3 次弹窗无障碍检查无报告项。35 个 HTML 页面的 90 个图片入口及全部媒体注册表仅指向 WebP，Google 验证标签及 Faculty 公告链接保留。
- 新预览为 `preview/webp-badminton-desktop.png`、`webp-badminton-mobile.png`、`webp-viewer-loading-desktop.png` 和 `webp-certificate-mobile.png`；构建、JS 语法与 diff 检查通过后推送 master，由 GitHub Pages 发布，再核对匿名线上访问及实际图片请求。

## 补充 CUHK 学院获奖公告（2026-10-05，上一版）

- 用户指定将 [CUHK 工程学院公告](https://www.erg.cuhk.edu.hk/erg/node/2955)加入 `First Place (Problem C), ICCAD CAD Contest`（Oct 2025，`iccad-contest-2025-c`），紧接现有 `College`。随后确认按照官方 `Faculty of Engineering` 名称，将标签从 `College2` 改为 `Faculty`。
- 首页和该奖项独立相册同步为 `Announcements: [Official] [College] [Faculty] [Department]`，外部链接继续在新分页打开；可访问名称注明 CUHK Faculty of Engineering。
- 该公告报道 2025 Problem C 冠军，不关联 Problem A 亚军。获奖公告合计 35 处引用、30 个不同 URL；首页更新日期与 sitemap 日期同步到 2026-10-05。
- 本轮通过构建、静态一致性和链接顺序检查后，推送 master 并核对 GitHub Pages 工作流及线上首页、相册。多语言方案仍暂存于本地 `MULTILINGUAL_NOTES.md`，未加入网站。

## Google Search Console 所有权验证（2026-10-04，上一版）

- 用户提供了 Google Search Console 的 HTML 标签，已将 `google-site-verification` 加入 `content/homepage.html` 的 `<head>`，由构建脚本写入公开首页。后续更新必须保留此标签。
- 构建和静态检查通过；模板及生成首页都恰有一个验证标签，位置与代码正确，除新增标签外页面内容与上一版一致。由 master 推送触发 GitHub Pages 发布，完成后核对匿名访问的线上首页。
- 对应网址前缀资源为 `https://wuqian-tang.github.io/`。标签发布后，由用户回到 Search Console 点击 Verify；网站加入标签不代表 Google 已确认所有权或完成收录。
- 验证成功后，由用户在 Search Console 提交 `https://wuqian-tang.github.io/sitemap.xml`，通过网址检查查看首页状态并请求编入索引。Google 的验证、抓取与收录状态以 Search Console 实际结果为准。

## 精选条目调整（2026-10-04，上一版）

- 甲骨文论文 `J2 · The Lunar-Month-Interval Algorithm for Dating Oracle Bone Inscriptions` 移入 Publications → More 的 2025 年分组；当前为 5 篇精选论文、16 篇 More。
- `Silver Award, ICPC Asia Taipei–Hsinchu Regional`（Nov 2020）移入 Awards & Honors → More，放在 Dec 2020 条目之后；当前为 17 项精选奖项、15 项 More。
- 两项的题名、说明、日期、DOI / PDF / Journal / BibTeX、奖状、纪念牌及新闻链接全部沿用原记录。稳定锚点仍为 `#paper-j2` 和 `#award-icpc-2020`，相册 URL 保持 `awards/icpc-2020.html`。
- 本轮针对性验收见 `preview/more-selection-validation.json`：1440px、820px、390px、320px 下主列表 / More 数量和两项目标位置正确，收起时隐藏、展开后显示，More / Less 标签与深链接自动展开正常，无横向溢出。电脑及手机上的 J2 BibTeX 实际复制、ICPC 奖状弹窗翻页和相册返回定位通过；手机禁用 JS 时原生展开、引文及相册回退通过。
- 已刷新电脑、平板、手机首页及论文 / 奖项展开预览。构建、JS 语法及 diff 空白检查通过；87 份媒体的唯一归属、引用代码、公开资产清单、CV 和 ICPC 相册字节保持一致。本轮由 master 推送触发 GitHub Pages 发布，维护时继续以工作流及线上页面核对为准。

## 获奖说明、RTL 表述与 More / Less 修订（2026-10-04，上一版）

- 用户已确认本轮方案并授权开始实施。会议比赛说明不再重复会议名称、ACM / IEEE 或会议简称，直接列题目或比赛内容。ICCAD CAD Contest 的 6 个 Problem 条目只保留原有完整题名；ISPD 仅写 Post-placement buffering and sizing。
- MLCAD 描述改为 `LLM-based Algorithm Discovery for Timing Optimization`，与[官方比赛仓库](https://github.com/ASU-VDA-Lab/MLCAD26-Contest)题名一致。
- IWLS 描述采用已查看的证书中团队方案题名：`LLM-based heterogeneous portfolio of AIG seeds, refined by evolutionary multi-tool synthesis and Pareto search.`，含句末句点。来源为 `site/assets/awards/iwls-2026/certificate-1.jpg`；这是本人团队的方案题名。
- 2024 / 2025 CADathlon 描述统一为 `ACM/SIGDA CADathlon Programming Contest · Olympic Games of EDA`，Programming 按奖杯正确拼写；不加英文引号或「」。两年的奖杯均印有比赛全名，ACM/SIGDA 是该完整比赛名称的一部分，按用户要求保留。后半句采用 [ICCAD 官方介绍](https://iccad.com/2026/cadathlon-at-iccad-2026)对 CADathlon 的称呼。
- Student Scholar Program Award 仍在 More，只写 `IEEE/ACM International Conference on Computer-Aided Design`，去掉参与及差旅支持描述。非会议比赛的奖项沿用机构及已确认的描述例外。共更新 12 个获奖记录，首页和相册说明同步生成，34 处公告引用及所有媒体归属保持一致。
- Research Interests 第二个方向标题为 `Logic Synthesis & RTL Recovery`，不带 Optimization。说明为 `Developing optimization methods for logic synthesis and recovering functionally equivalent RTL representations from gate-level circuits.`。代表工作完整保留 `CB-EVO · TODAES 2026; DATE 2024`。About Me 与搜索 description 同步使用 `logic synthesis and RTL recovery`；正式论文题名、作者、DOI 和 BibTeX 保存出版原文。
- Publications 和 Awards 的原生展开控件：收起显示 More ＋，展开显示 Less −；原位置、字号、留白保持一致，不显示数量。两个文本标签由原生 details 的 open 状态控制，从相册返回、直接访问折叠条目的锚点以及禁用 JS 时均可同步；可访问名称中附带隐藏的 publications / awards and honors 上下文，并随可见文字切换。
- 首页和全部相册的 CSS / JS 缓存版本更新为 `20261004-wording-disclosures`。本次仅增加 3 条文本状态 CSS 规则，复用原有 +/- 图形与原生展开行为。
- 当前栏目顺序、18 项主列表 / 14 项 More、33 个相册、87 份媒体与 206 项公开资产 manifest 均保持一致。最新验收记录为 `preview/wording-disclosure-validation.json`：7 种屏幕尺寸、12 个改动相册在桌面及 320px 手机的 24 次排版检查、8 次 WCAG 扫描、3 种无 JS 尺寸全部通过；More / Less 的点击、Enter / Space 键盘切换、控件宽高、加减符号、原生无障碍名称及展开状态、直接锚点和相册返回均通过。实际 BibTeX 剪贴板、无 JS 引文展开、图片弹窗及回退通过；35 个 HTML 页面的 750 处本地引用及 101 个外部新分页锚点核对通过。

- 已刷新电脑、平板、手机首页，Awards 主列表及展开列表、Publications 展开列表，以及 IWLS / CADathlon 独立相册的电脑和手机预览。静态构建、JS 语法及 diff 空白检查通过；本轮随 master 提交经 GitHub Pages 工作流发布，后续维护仍须核对最新工作流及实际线上页面。

## 栏目与获奖条目整理（2026-10-04，上一版）

- 已按用户最终审核实施。正文顺序为 About Me → Recent News → Research Interests → Publications → Education & Experience → Awards & Honors → Teaching → Hobbies；Education & Experience 放在 Publications 之后。顶部导航同步为 About / Research / Publications / Experience / Awards / Teaching / Hobbies。
- Publications 与 Awards & Honors 右侧统一显示 `Selected`，不带句点；Publications 下方仅显示 `* denotes equal contribution.`，不加括号。删除 Publications 右侧的 Google Scholar，侧栏链接保留。论文与奖项的展开控件均只显示 `More`，不显示数量；可访问名称分别是 More publications 与 More awards and honors。
- Awards 主列表 18 项，More 14 项。Student Scholar Program Award、全部 Honorable Mention、Mainland China Student Scholarship 放在 More。JSON 的 `earlier_awards` 键保留以兼容构建，但含义已改为 More，不能再按“全部较早”处理。全部奖项合计 32 个条目，另有羽毛球爱好相册，合计 33 个相册页。
- 获奖说明统一为 `机构 · 描述`；会议主办比赛用会议全名。铭传 Distinguished Alumnus / Outstanding Contribution 两项仅写 `Department of CSIE, Ming Chuan University`，保持 CSIE 缩写；Synopsys 奖学金仅写 `Synopsys Taiwan & Taiwan IC Design Society`，不写 TICD 括号简称；陆生奖学金仅写 `National Tsing Hua University`。上述四项不追加描述或分隔点。EDAthon 写 IEEE CEDA Hong Kong Chapter，再接比赛描述；MLCAD 描述为 Agentic algorithm discovery for timing-power co-optimization。
- CAD Contest 不同 Problem 拆成独立条目，用官方题目全名，不以分号合并。2025 Problem C 冠军与 A 亚军分别显示；2024 Problem A 亚军在主列表，Problem B Honorable Mention 在 More。2023 Problem A Honorable Mention 也在 More。题名依据官方 [2022 Problems](https://www.iccad-contest.org/2022/Problems.html)、[2023 Problems](https://www.iccad-contest.org/2023/Problems.html)、[2024 Problems](https://www.iccad-contest.org/2024/Problems.html)、[2025 Problems](https://www.iccad-contest.org/2025/Problems.html)，保留原题大小写与用词（包括 2022 的 Circuit 单数）。

| 条目 | 相册 ID / 文件名 | 独立媒体归属 |
| --- | --- | --- |
| 2025 Problem C | `iccad-contest-2025-c` | certificate-2.pdf、plaque-2.jpg、photo-3.jpg、photo-4.jpg |
| 2025 Problem A | `iccad-contest-2025`（保留旧 URL） | certificate-1.pdf、plaque-1.jpg、photo-1.jpg、photo-2.jpg |
| 2024 Problem A | `iccad-contest-2024`（保留旧 URL） | certificate-1.pdf、plaque-1.jpg、photo-1.jpg |
| 2024 Problem B | `iccad-contest-2024-b` | certificate-2.jpg、plaque-2.jpg、photo-2.jpg |

- 上表各文件仍在原有年份的资产目录，预览文件也沿用原路径。已查看对应 6 张照片，按 Problem 分开，没有共同合照；不得把其中任一照片重复分配给另一 Problem。全部 87 份媒体一份不漏、各有唯一归属，原文件、WebP 预览、206 项公开 manifest 均未改字节。
- 公告按实际报道归属：2025 [学院公告](https://cosr.site.nthu.edu.tw/p/406-1536-299166,r11272.php?Lang=zh-tw)只报道 Problem C 冠军，仅关联 C；2024 [校讯第 1379 期第 13 页](https://my.nthu.edu.tw/~nthunews/NTHU1379.pdf#page=13)分别包含本人 Problem A 与 B 的获奖记录，允许关联两项。系所公告分别关联各自 Problem，拆开后标签精简为 Department。同一官方结果页报道同年多个 Problem 时允许各条目使用同一来源，这不表示媒体可以共用。
- 当前共有 34 处获奖公告引用、29 个不同 URL；新增的是拆分条目后对相应同一来源的引用，没有额外加入比赛介绍或项目详情。
- 本次验收通过，记录在 `preview/content-organization-validation.json`：7 种屏幕尺寸均无横向溢出，Selected / More、栏目与导航顺序、长题目换行、教育栏目定位、手机双向滑动和 More 相册返回定位均通过；33 个相册的 87 张预览全部实际解码，电脑／手机 BibTeX 剪贴板内容正确，6 次 WCAG 自动扫描无报告项，无 JavaScript 的 More 和相册回退通过。静态检查核对 35 个 HTML 页面的 750 处本地引用及 101 个外部锚点。首页、奖项相册及网站地图均由构建脚本生成；`build.py --check`、脚本语法和 diff 空白检查通过。
- 本地 Python 3.10 预览服务器的默认 MIME 数据库缺少 WebP，直接打开预览时会当下载处理；验收服务器显式映射为 image/webp 后，无 JS 图片导航通过。已匿名核对 GitHub Pages 同一文件返回 HTTP 200、Content-Type: image/webp；这是本地预览环境差异，不是网站新增下载按钮。
- 最新预览包括 `preview/awards-more-desktop.png` / `awards-more-mobile.png`、`publications-more-desktop.png` / `publications-more-mobile.png` 和 Problem B / C 的独立相册截图；首页电脑、平板、手机及相关栏目截图已刷新。本轮由 master 的 GitHub Pages 工作流发布；继续维护时仍应检查最新工作流及线上实际内容。

## 公开 CV 联系方式更新（2026-10-03）

- 用户确认公开 CV 继续不放电话号码，并明确授权在原邮箱后增加 `mark.wqtang@gmail.com`。
- CV 顶部联系方式单行居中：`wqtang@cs.nthu.edu.tw | mark.wqtang@gmail.com`，字号与原版一致。按用户补充要求，对照原版「电话 | 邮箱」使用普通单空格，移除竖线两侧的 `\quad`；保持原版字号、字体与上下留白。
- 修改 `content/Wuqian_Tang_Public_CV.tex` 后使用 LuaLaTeX 编译，更新 `site/files/Wuqian_Tang_CV.pdf`；仅修改公开 CV，网页简介邮箱保持原样。核对 PDF 仍为 3 页 A4，两邮箱顺序正确，除此之外提取文本与上一版一致。
- 首页 CV 链接使用最新版本参数 `v=20261003-email-spacing`，使浏览器请求更新后的 PDF。
- 用户已明确确认保留本地的奖项行距与 Work Experience 标题间距修改并上线：完整 CV 的奖项行间距为 6.96bp，Work Experience 上方间距为 7.8bp，与其他主栏目一致，保持 3 页。两页版的原有条件分支保留。这次公开源文件与 PDF 同步包含邮箱及已确认的间距调整。

## 当前完成的内容

- 英文主页，姓名为 Wuqian Tang（唐梧遷）；使用最新确认的浅蓝衣服头像，保留 LinkedIn、Google Scholar、公开版 CV。
- Recent News 只保留 2026 年，目前 6 条；右侧使用 Latest Updates。句末加方括号资源链接，移除 TAPCO 的正文跳转。助教新闻仅对应 Spring 2026 的奖状、奖杯与照片；最新 ICCAD 2026 新闻句末仅显示单个 `[to appear]`。
- 删除 About Me 最后的研究标签、甲骨文研究介绍句和 Technical Skills 栏目；甲骨文论文仍保留在 Publications 中。
- 主栏目与 Education、Work Experience 等子标题统一为 Title Case，取消子标题的 CSS 全大写转换。
- 爱好栏目使用 Hobbies，标题与其他栏目一致；删除 Off the Clock / Personal Interests 引导文字。包含 badminton、swimming、table tennis。
- 羽毛球首页照片为 4:3 半身展示，文字与照片顶端对齐；弹窗只裁去上方 25% 的窗帘区域，保留其余全身照片。[Medal] 放在获奖那句话结尾，移除重复的 [Photo]。原图字节不变，通过 View Original 查看完整原图。
- 首页获奖展示照改为新竹市优秀青年照片第 2 张；保留行健奖照片。IWLS 完整照片仍在对应相册中。
- 王老师主页链接为 `http://nthucad.cs.nthu.edu.tw/~wcyao/`。
- 6 门助教课程先写教师，再写 Department of Computer Science、Department of Electrical Engineering 或 College of Semiconductor Research。
- Teaching 中的助教获奖括号写获奖对应的学期，而不是颁发月份：Excellent 为 Spring 2026；Outstanding 为 Spring 2025、Fall 2025、Spring 2026。已逐张查看奖杯及三张奖状上的学期。
- 33 个奖项相册（32 个已有媒体的 Awards 条目及 1 个爱好相册），含 87 份原始奖状、照片、奖杯、奖牌及纪念牌文件，另有 24 张 PDF 奖状预览。新增 ICCAD 2026 Honorable Mention 暂无媒体，仅在首页展示，不生成空相册。所有原始文件按 SHA-256 校验；除用户授权转正的 2022 ICCAD PDF 外，其余原始字节保持不变，该 PDF 内嵌扫描图像也未重压缩。
- 所有奖项均补上月份；合并条目展示时间范围，正文保留各次获奖月份。Awards 与相册的日期范围在 en dash 后固定换行；Education 和 Work Experience 的日期始终单行，电脑和平板靠右，手机（600px 及以下）放在条目上方靠左。实习经历补全起始年份。
- 奖项标题字体、字号、字重、颜色一致。资源同行排列为 Materials: […] │ Announcements: […]，窄屏自然换行；删除比赛介绍与项目介绍，仅保留 34 处对应的公告引用（29 个不同 URL）。使用完整 Department 标签；不同 CAD Contest Problem 分开，不再需要题目字母后缀。跨年份公告仍可附年份区分。
- Research 标题为 Research Interests，移除 Current Interests，导航仍为 Research；方向名称统一 Physical Design Automation，描述仍对应已有研究。最上方学科介绍全大写。
- 首页奖项资源直接打开弹窗，电脑使用左右两侧圆形箭头，手机将箭头与张数放到照片下方；支持滑动淡入淡出动效、左右键、双向触控滑动、Escape 和焦点返回；右上角用圆形 × 图标关闭，没有 Previous / Next / Close 可见文字。PDF 奖状使用预览；保留相册页作为无 JavaScript 回退。2022 ICCAD 奖状的本地源 PDF、网站 PDF 和预览都已转正，删除了额外的页面旋转配置；其他图片遵循正确 EXIF 方向。
- 所有外部链接使用新分页及 noopener/noreferrer；页面没有 download 属性或下载按钮。保留普通 CV / 论文 PDF 查看链接与 View Original。
- 删除 My name is highlighted;，本人作者名仍加粗。
- Publications 共 22 篇：18 篇有经过核对的 DOI，3 篇标记 To appear，另有 1 篇 arXiv Preprint。所有页面上的论文 PDF 链接都指向本仓库。
- 已本地托管 6 篇论文 PDF：J2 CB-EVO、J1 甲骨文论文、C1 DATE 2024、C15 HyPAS、C17 TAPCO、P1 Trinity；另有 C17 的 15 页与 C15 的 11 页 Slides PDF。TAPCO 论文只提取了最终稿，没有公开申请目录或其他申请资料。

## 最新一轮修改（2026-10-03）

- 本地 2022 ICCAD 奖状改为默认正向阅读，使用 PDF 页面方向元数据而非重新扫描或编辑图片。与原文件旋转后的渲染逐像素一致，内嵌图像流 SHA-256 完全相同。
- 本地奖状已提交并推送到 private 仓库 `wuqian-profile` 的 `main`，提交 `1337bbb`；该次提交只包含这一份奖状。网站副本和 JPEG 预览同步更新，公开 manifest 更新两个文件的 SHA-256。
- 弹窗的翻页控制在电脑位于图片左右两侧，在手机位于图片下方，采用圆形轻描边按钮和细线 chevron SVG，只有箭头；关闭按钮采用同类圆形 X 图标。三个按钮都有英文 aria-label，手机触控区域至少 44px，支持左右滑动翻页。张数留在底部，单张图隐藏翻页控制及计数。
- Hobbies 的 [Medal] 直接放在羽毛球获奖句末，不再使用单独的资源行。
- 原头像右上角新增与左下角相同颜色和线宽的角线；最新调整将右上角缩短至左下角的一半，宽高分别为 29px / 58px。
- 手机（600px 及以下）将 Hsinchu, Taiwan 放到邮箱下一行，地点图标与邮件图标、地点文字与邮箱文字分别左对齐；姓名与院校信息仍在头像右侧。
- 分组标题采用 Materials / Announcements，保留现有资源顺序、方括号和浅灰竖线。
- 甲骨文论文原有链接顺序为 DOI、PDF、Journal，新加的 BibTeX 复制按钮在最后；正式题名仍为 The Lunar-Month-Interval Algorithm for Dating Oracle Bone Inscriptions。
- 经历子标题改为 Work Experience，覆盖研究助理与企业实习。Education / Work Experience 日期在电脑和平板上靠右、手机上靠左，均单行显示。博士时间为 Sep 2023 – Expected Jul 2027，下方仅保留导师信息。
- 首页、相册页首使用经典繁方篆「唐」原始字形，浏览器 favicon 使用用户确认的小尺寸 B 版本。两者均为浅蓝色方印，无白色内框、不依赖设备字体或远程字体请求。来源信息见 `THIRD_PARTY_NOTICES.md`。

## 小尺寸图标、图片性能与分享卡片（2026-10-03）

- 用户已确认部署本地预览中推荐的 B 图标。原版页首 35px 字形另存 `site/assets/brand.svg`，字节与上一版本完全相同；浏览器改用 16px 网格优化的 `favicon.svg`，同时提供原生 16×16 / 32×32 PNG。背景继续 `#4E7DC3`，白字、无内框；首页、31 个相册与 404 同步更新版本参数 `20261003-small-tang`。
- 为全部 87 份相册媒体生成 WebP，包括普通 JPEG 与 24 张 PDF 预览。普通图片最长边 1600px、质量 86，奖状 1800px、质量 90，羽毛球 1400px；预览应用正确 EXIF 方向，不携带原 EXIF 信息。公开 manifest 新增 87 个派生文件，记录来源、来源 SHA-256、尺寸与编码参数。
- 可展示的预览资源合计从 109,521,049 bytes 降为 16,000,228 bytes，减少 85.39%。羽毛球从 4,796,730 bytes 降为 137,866 bytes（787×1400）。这些是预览资源大小；原图和 PDF 仍保留，网站文件总量会因新增预览增加，不能写成部署目录减少 85%。
- 首页三张活动照片复用相册 WebP，不重复生成文件；首页羽毛球点击后才加载原 JPEG，并继续裁掉上方窗帘。奖项弹窗和相册默认显示 WebP，View Original 查看原 JPEG / PDF。上一版本 manifest 中 116 份已有资产的 SHA-256 均保持不变。
- 新增 `site/assets/images/social-preview.png`，固定 1200×630、118,428 bytes，包含原头像、Wuqian Tang、National Tsing Hua University (NTHU) 与 Electronic Design Automation · Logic Synthesis · AI for EDA；编辑源是 `content/social-preview.html`。首页及全部相册补齐 Open Graph 图片尺寸、替代文本和 Twitter summary_large_image。
- ORCID 已通过官方公开记录核对：姓名 Wuqian Tang、CB-EVO 的 `10.1145/3779431` 与 GLSVLSI 的 `10.1145/3716368.3735193` 均匹配，出版方提交的 Crossref 作者记录也一致。链接 `https://orcid.org/0009-0008-5042-5062` 加入个人链接和 Person `sameAs`；来源为 `https://pub.orcid.org/v3.0/0009-0008-5042-5062/record`，核对日期 2026-10-03。
- Teaching 导航位于 Experience 与 Hobbies 之间，复用已有桌面导航和手机菜单。修复手机横屏的当前栏目高亮：观察区域改按屏幕高度计算像素，同时包含锚点留白，窗口尺寸改变后重新计算；百分比 rootMargin 按宽度解析的依据见 [Intersection Observer 规范](https://w3c.github.io/IntersectionObserver/#dom-intersectionobserver-rootmargin)。

## LINE 预览、分享图及手机导航修订（2026-10-03）

- 用户在 Android LINE 测试原主页地址时有标题和说明、没有图片；在本轮图片修订部署前，新发 `?share=line-20261003a` 后确认图片出现。网站静态 og:title / og:description / og:image 完整，模拟 Linespider 请求的主页、图片均返回 HTTP 200，PNG 为 RGB、1200×630、无透明通道。新地址与原地址返回同一份页面，这支持旧网址预览缓存是主要原因；不能声称已从 LINE 服务端清除原地址缓存或承诺固定刷新时间。
- 根据用户最后补充，分享图只显示英文姓名 Wuqian Tang，不显示括号中文；网页简介中的中文姓名保留。学校上方增加 Department of Computer Science。头像由 228×333 放大到 270×394；英文姓名 70px → 82px、博士身份 32px、系所 30px、学校 34px、研究方向 30px；外侧留白收紧到左右 48px、顶部 40px。研究方向移除 Logic Synthesis，统一单行为 Electronic Design Automation · AI for EDA。照片与文字的间距从预览的 38px 增为 84px；照片向右移 20px，左侧起点为 68px。左上 Homepage 从 23px 增为 32px，底部网址和地名从 23px 增为 30px；全部文字无截断。
- 分享标题为 `Wuqian Tang | Homepage`；摘要为 `CS Ph.D. Candidate at National Tsing Hua University.`。删除 Learning and optimization 及后续研究介绍；Open Graph 与 Twitter 描述一致。分享图左上角也简化为 Homepage。浏览器页面标题及搜索 description 保持原来的学术信息。
- 首页和全部 31 个相册改用版本化图片 `assets/images/social-preview-20261003-v2.png`，1200×630、158,689 bytes；原 `social-preview.png` 同步为相同内容，保留旧地址可访问。两个文件的 SHA-256 更新到 manifest，清单目前 205 份。新版 LINE 测试地址为 `https://wuqian-tang.github.io/?share=line-20261003-v2`；平台已生成的旧消息卡片不一定追随网页立即更新。
- 手机／平板菜单布局（999px 及以下）删除可见 Menu，只留三横线；按钮 46×46px，Open / Close navigation menu 的 aria-label 随状态更新。向上滑动阅读页面下方时隐藏整条页首导航，往下拖动返回上方时显示；260ms 缓动平移、不改变正文布局，12px 累积阈值避免微小滑动导致闪动。展开菜单时固定显示，关闭后恢复自动收放；靠近页面顶部、键盘焦点进入页首时也显示。减少动态效果时取消动画；桌面保持显示，相册页首采用相同手机收放行为。
- 首页和相册的 CSS / JS 地址加版本参数 `20261003-mobile-nav`，使新 HTML 请求本轮样式与脚本。

## 原网址分享兼容性补充（2026-10-03）

- 正常分享地址始终为 `https://wuqian-tang.github.io/`，不带查询参数；`?share=...` 仅用于诊断平台缓存。用户确认上一轮部署后原网址在 Android LINE 新发消息仍只有文字、没有图片，而之前新参数地址可出图。两者 HTTP 200，原始 HTML 与分享信息逐字节相同；这支持旧网址的预览缓存是主要原因，不能把参数写成网站的永久分享要求。
- 首页与全部 31 个相册改用同一份绝对 HTTPS 图片 `assets/images/social-preview-20261003-v3.jpg`，尺寸 1200×630、122,843 bytes。从用户已确认的 v2 PNG 编码为 RGB JPEG、quality 95、4:4:4、optimized，无 EXIF；画面和布局不变，体积减少 22.59%。两份 PNG 保留访问，既有 205 份 manifest 资产 SHA-256 均不变，新增 JPEG 后清单 206 份。
- Open Graph / Twitter Card 使用相同图片，增加 `og:image:secure_url`、`og:locale`、OG 命名空间和一致的 `image_src` 回退；尺寸、MIME、alt 均明确写入静态 head，不依赖 JS / cookie / 登录。分享对外地址、canonical 和 og:url 均维持干净的原网址，不能用 JS 重定向或永久查询参数制造缓存刷新假象。
- 浏览器标签页标题按用户追加要求改为 `Wuqian Tang | Homepage`，与首页 Open Graph / Twitter 标题一致。Homepage 按英文单词格式仅 H 大写；搜索 description 继续保留研究简介。
- 已核对 [LINE 官方 FAQ](https://developers.line.biz/en/faq/)：LINE 仅读 og:title、og:description、og:image；[Slack 官方文档](https://docs.slack.dev/messaging/unfurling-links-in-messages/)读取 OG / Twitter Card；[OG 规范](https://ogp.me/)定义 HTTPS 图片、类型、宽高和 alt。Meta [网站管理员文档](https://developers.facebook.com/documentation/sharing/webmasters)说明图片缓存与更新图片 URL、提供分享偵錯工具；JPEG、PNG 均为支持格式，不能称原 PNG 无法兼容。
- 以爬虫 User-Agent 请求只能核对本站响应，不等于已在各平台真实发送或显示卡片。LINE 历史 Page Poker 域名在当前环境无法 DNS 解析，未找到可用的公开刷新入口；不承诺固定更新时间。Meta Sharing Debugger 的匿名页面要求登录 Facebook，LinkedIn Post Inspector 也须用户自己的平台登录；没有执行平台缓存刷新，且刷新 Meta / LinkedIn 不能声称清除了 LINE 缓存。
- 最新静态元数据、图片格式与匿名网络响应验收保存于 `preview/social-compatibility-validation.json`。后续实际平台测试应新发原网址、记录平台与设备，明确区分网站抓取通过和用户看到卡片；不要一直推荐参数地址替代正式网址。

## BibTeX 引用复制（2026-10-03）

- 21 篇论文全部提供 BibTeX，Selected Publications 与 More Publications 均覆盖。按钮统一位于每篇资源行末尾，包括甲骨文论文 Journal 之后；不调整原有链接顺序。
- 按钮沿用蓝色细边框、小圆角，左侧 14px 细线叠纸 SVG。最新样式将图标与文字间距缩至 0.2rem，内边距与 DOI / PDF 统一为上下 0.04rem、左右 0.45rem；移除 88px 最小宽度，仅在标签内为 BibTeX / Copied 保留所需文字宽度。成功复制后显示勾号与 Copied，2 秒后恢复，宽高不变；手机端资源控件至少 44px 高。复制直接使用内嵌引用文本，不发起外部请求、不跳转、不提供下载按钮。
- 复制失败或浏览器缺少 Clipboard API 时，展示与现有弹窗配色一致的 BibTeX Citation 窗口，列出论文题名与只读引用文本，自动选中代码，提供 Copy 重试、圆形关闭按钮与 Escape；关闭后焦点返回该篇按钮。更换论文或关闭窗口时清除旧的复制反馈，防止新引用显示上一次的 Copied。
- 禁用 JavaScript 时通过原生 details 展开代码，不展示失效的复制按钮。缺少原生 dialog 支持时也回退到条目中的引用文本。
- 数据保存于 `content/citations.json`，每篇包含完整 BibTeX、核对日期和来源。15 篇根据出版方提交的 Crossref 元数据核对作者、题名、刊会名及页码；J1 的 Article 119 补查正式 PDF。TAPCO、HyPAS 与甲骨文论文使用仓库中的最终 PDF；3 篇 To appear 使用作者已核对的列表，不补造 DOI 或页码。
- 作者用 `Family, Given and ...`，删除 equal-contribution 星号，保留作者顺序与真实拼写；重音用 LaTeX 转义，标题加括号保护原大小写。甲骨文论文采用 PDF 中正式英文题名与英文作者名，注明 In Chinese；期刊第 15 期保存为 number，不虚构 volume。待刊论文统一 `note = {To appear}`。TAPCO 只确认 8 pages，不把篇幅当成全刊页码。
- 后续论文正式上线时，同步更新 `content/profile.json` 与 `content/citations.json`，重新核对 DOI、页码、文章编号及待刊说明。构建要求引用与 21 个论文 ID 完全对应、引用键唯一、必需字段完整、DOI 一致、来源与核对日期存在。

## 图标候选与弹窗动效（2026-10-03）

- 用户希望将「遷」换成更方正的小篆「唐」，并要求先提供多种字体的本地图片以供选择。已准备 A 全字庫說文解字、B 崇羲篆體、C 華康新篆體、D 文道小篆體，均从真实字体轮廓渲染，并展示 35px / 32px / 16px 大小。来源、文件摘要和使用条件保存在本地 `preview/tang-icon-options/`；该目录未推送、未部署，也没有完整字体进入公开仓库。
- 当前工作目录另存 `唐字小篆_字体对比.png` 和 A–D 四张独立预览图，供用户直接选。用户随后提供 `preview/tang-icon-options/image.png`，改选经典繁方篆；不把系统回退字体作为小篆候选。A / B 有开放许可，C / D 使用官方试看资源，正式发布时需核对相应使用许可。
- 图标背景已从 `#2458AD` 调浅为 `#4E7DC3`，只调整方印背景，不改正文链接色；同时更新 favicon 版本参数。候选对比图另列 `#3D6FB9` / `#4E7DC3` / `#638ECF` 供比较。
- 手机端（600px 及以下，以及 999px 及以下且高度不超过 500px 的横屏）将左右箭头移到照片下方，中间是张数，查看原图位于下一行，照片无遮挡。电脑和平板宽屏继续使用照片两侧箭头；单张图隐藏翻页控制。
- 两端翻页使用 100ms 淡出、180ms 淡入和 16px 方向位移，图框高度过渡 200ms。先解码下一张，再切换；加载较慢时保留当前图，连续点击只呈现最后一次请求。减少动态效果设置下关闭动画。
- 修复点击事件对目标的判断：仅点击对话框之外才关闭，不会因为键盘激活翻页按钮的点击坐标为零而误关闭。关闭或重新打开时取消未完成的图片请求及动画，避免旧照片覆盖新相册。
- 已按用户提供的参考图改用经典繁方篆「唐」。原字体来自 ibiblio 的 `jdfzhuanf.zip`，名称、版本和版权元数据均核对，提取 U+5510 / glyph 4336 的原始轮廓，统一缩放为方印，不放大旧截图。SVG 背景为 `#4E7DC3`，字形为白色；删除内框，更新缓存版本为 `20261003-tang`。字体软件只保存在本地候选目录，不进入公开仓库。来源及 SHA-256 见 `THIRD_PARTY_NOTICES.md`。当前目录保存最终预览、1024px PNG 和 SVG，候选目录另有 512px PNG；最新展示预览同步存到 `preview/brand-preview.png`。

## 论文 DOI 与 PDF 状态

| 条目 | 当前处理 | 后续动作 |
| --- | --- | --- |
| J2、C1–C14 | DOI 来自 Crossref 的完整标题与 Wuqian Tang 作者匹配 | 出版信息改变时更新卷期页码；继续找官方公开全文 |
| J1 | DOI、英文题名和作者已核对；从 Airiti 的 OpenAccess 全文下载官方 35 页 PDF | 保留 In Chinese，公开链接仍使用本仓库 PDF |
| C15 HyPAS | 最终稿印有 `10.1145/3770743.3804137`；已托管 7 页 PDF | 2026-10-03 DOI 解析返回 404，稍后复查 |
| C17 TAPCO | 最终稿印有 `10.1145/3831599.3840364`；已托管带 artifact badges 的 8 页最终稿 | 2026-10-03 DOI 解析返回 404，稍后复查 |
| C16 QUBO LBR | 2026-10-23 已核对正式 DOI `10.1145/3770743.3807713`，去掉 To appear 并同步 BibTeX；页码 1–2 | 官方 PDF 下载返回 403，取得可核对的 2 页官方文件后托管为 `2026-dac-qubo.pdf` |
| C18 ICCAD 2026 | To appear，会议 2026-11-08 至 11-12 | 会议后核对正式 DOI、页码、最终公开 PDF |
| C19 ICCD 2026 | To appear，会议 2026-11-16 至 11-18 | 会议后核对正式 DOI、页码、最终公开 PDF |

PDF 来源和 SHA-256 见 `content/public-assets.json`；DOI 核对来源和日期见 `content/profile.json`。J2 来源为 Bei Yu 老师公开论文文件，C1 来源为 DATE 官方 proceedings，J1 为期刊官方全文，HyPAS / TAPCO 为作者提供的最终稿。页面不再链接 Fangzhou 的个人网站或其他人的 PDF 地址。

其余论文的官方全文下载目前未成功，未添加空文件或失效的 PDF 按钮。IEEE 请求返回 418、ACM 请求返回 403，不能据此判定论文没有 PDF。DATE 2026 官方程序中的 C13 / C14 下载地址目前返回 404，需要以后复查。

## 后续复查清单

这些是人工维护事项，没有创建自动定时任务。

| 建议时间 | 检查内容 | 完成条件 |
| --- | --- | --- |
| 2026-10-10 至 10-17 | HyPAS、TAPCO DOI 解析及 ACM / Crossref 元数据 | DOI 正确解析，更新进度记录中的待生效状态 |
| 2026-11-08 起或官方提前公布时 | ICCAD 2026 Problem A Honorable Mention 的结果、证书及照片 | 核对团队与 Problem A，补 Materials / Announcements，移除对应 `[to appear]`，有媒体后生成相册 |
| 官方 PDF 可取得时 | QUBO LBR 正式全文 | DOI 与正式记录已于 2026-10-23 补齐；核对官方 2 页 PDF 后下载至仓库并添加入口 |
| 2026-11-13 之后 | ICCAD 2026 C18 | 取得正式出版记录，补 DOI 和可公开最终 PDF |
| 2026-11-19 之后 | ICCD 2026 C19 | 取得正式出版记录，补 DOI 和可公开最终 PDF |
| 下次更新论文时 | C2–C14 尚缺的官方公开 PDF、特别是 DATE 2026 C13 / C14 | 下载真实论文并核对标题、作者、页数，托管到本仓库 |
| 下次更新奖项时 | 2026 优良助教、2026 年 8 月杰出助教、铭传杰出系友等新公告 | 找到包含本人或团队、奖项和正确年份的直接公告 |
| 2027 年更新时 | Recent News 年份、Teaching 学期、在读与奖学金持续状态 | 与作者确认最新事实；不能只因时间过去而自动改状态 |

ISPD 2026 通用比赛页的当前获奖名单与本人证书不一致，因此暂不作为获奖证明链接；使用本人证书和清华资工系公告。清华电资学院部分旧公告已跳转首页，已改用保留对应公告的清华官方校讯 PDF（1377 期第 9 页、1379 期第 13 页）。上一轮已逐一验证原来的 33 个公告链接（31 个不同 URL）返回 HTTP 200；2026-10-03 删除 Contest 和 Program 后，保留其中 31 个公告链接（29 个不同 URL）；2026-10-04 拆分 CAD Contest Problem 后为 34 处引用、29 个不同 URL。以后还需核对内容是否迁移，不能只检查状态码。

## 格式规范

1. **语言与姓名**：页面以英文为主，中文姓名只用繁体「唐梧遷」，置于姓名括号内。英文名统一 Wuqian Tang；引用作者名和正式机构名保持准确。
2. **标题**：栏目与子标题采用 Title Case，例如 About、Recent News、Research Interests、Awards & Honors、Education & Experience、Work Experience、Hobbies。最上方 Tagline 是唯一全大写的展示文字：AI FOR EDA · OPTIMIZATION ACROSS RTL, LOGIC SYNTHESIS, AND PHYSICAL DESIGN。导航保留 Research；Research Interests 侧注 AI for EDA，总述为 `Developing AI-driven algorithms for faster, smaller, and more energy-efficient circuits.`，三个方向依次为 Machine Learning for Physical Design、Learning-Guided Logic Synthesis、LLM-Guided RTL Recovery。物理设计只链接 TAPCO、TAPCO-G 和 HyPAS；逻辑综合链接 CB-EVO、IWLS 2026 与 CAD Contest 2024 Problem A；RTL 恢复链接 RTLREX、DATE 2024 与 CAD Contest 2022 Problem A。About 采用背景／研究／荣誉三段；背景合并身份、导师与此前学历，导师保留姓名和主页链接，不另加 CUHK 括号，学历用 an M.S.／a B.S.，学校保留全名。研究段以 LLMs for EDA 为主线，既有 RTL recovery、logic synthesis、physical design 工作作为基础；荣誉段简述十余项国际 EDA 比赛奖项、CAD Contest／CADathlon 三个冠军及 Synopsys 奖学金，使用 first-place awards。荣誉段比赛与奖学金名称使用纯文字，不加链接；搜索摘要使用 logic synthesis and RTL recovery。不得用 `text-transform: uppercase` 强制转换子标题。论文题名保持出版方原文，不为统一标题样式改写正式题名。
3. **视觉**：跟随系统深浅模式；浅色为白色背景、深色正文、蓝色链接；深色为 #101827 页面、#172235 卡片、#E6EDF7 正文、#A8B6C9 辅助文字、#8DB8FF 链接。颜色集中于 CSS 变量，固定颜色不可散落到组件；180ms 颜色过渡尊重减少动态效果，打印固定浅色。系统字体，无远程字体依赖。奖项标题统一 `--ink`、`.9375rem`、550 字重，不按获奖等级改成蓝色。头像右上角线宽高均为 29px，左下角均为 58px；两处浅色为 `#B5CBEA`、深色为 `#55729B`，线宽均为 2px，形成非对称装饰。
4. **日期**：页面日期用英文三字母月份加年份，如 Sep 2026、May 2025；时间范围用 en dash（–），持续状态用 Present；Awards 和相册日期在 – 后固定换行，– 留在首行，两个日期段分别 nowrap，不将月份与年份拆开；Education / Work Experience 日期在电脑和平板靠右、手机（600px 及以下）放在条目上方靠左，始终单行，横杠两侧保留空格，不插入 br。资料保存完整的起止年份，如 Jun 2025–Sep 2025；多人次合并奖项在说明中列出实际月份。以证书、官方公告或经过核对的资料为依据。
5. **News**：当前只展示 2026 年，倒序排列，日期统一三字母月份加年份（如 Nov 2026），不显示日；生成的 time 使用 YYYY-MM，源资料可保留精确日期。保持短句，右侧为 Latest Updates。句末使用方括号链接到具体图片/奖状或对应公告；媒体在首页弹窗展示，外部网页在新分页打开。不使用 TAPCO 正文跳转。助教新闻筛选正确学期，不把旧学期图片混入新新闻。
6. **奖项**：展开控件收起为 More ＋、展开为 Less −，可访问名称与可见文字同步。右侧标注 Selected，主列表显示 9 项，其余 24 项放入 More；新竹市优秀青年保留在主列表，行健奖、ISPD Contest 及其余非主列表奖项放入 More。两组分别按时间倒序：单次按获奖年月，多次合并按最近一次获奖年月，持续奖学金按开始年月；同月保留原相对顺序。More 中含 2020 ICPC 银牌、所有 Honorable Mention、Student Scholar Program Award 和 Mainland China Student Scholarship，不限于较早年份。标题统一采用当前主题正文色 `--ink`。一般说明采用 `机构 · 描述`；会议比赛因标题已有简称，说明仅保留完整题目或比赛内容，不重复会议名称。MLCAD / IWLS 采用本页最新确认的题名；CADathlon 为 `ACM/SIGDA CADathlon Programming Contest · Olympic Games of EDA`，无引号；Student Scholar Program Award 只保留 IEEE/ACM ICCAD 会议全名。CSIE 系友／贡献奖、Synopsys 奖学金、陆生奖学金按本页例外仅保留机构。CAD Contest Problem 独立成条，用完整官方题名；每份照片、奖状、纪念牌只归属正确的 Problem，禁止重复挂载。条目末尾同行展示 `Materials: [Certificate] [Plaques] [Trophy] [Medal] [Photos] │ Announcements: [Official] [News] [University] [College] [Department]`，只列实际存在的资源，按数量用正确单复数。同类多张合为一个链接；窄屏允许自然换行。Materials / Announcements 标签必须与第一个资源同行，其余链接可独立换行；分隔符仅在两组同处一行时显示，新行前隐藏。严格小于 360px 时仅将资源链接 Department 简写为 Dept.，年份保留；360px 起用全称，悬停及可访问说明始终保留完整来源。Materials 表示可查看的奖状、奖杯、奖牌、纪念牌及活动照片；Announcements 表示与该奖项对应的官方结果、报道和公告。浅灰竖线分隔两组，不重复写 news 后缀。不同 CAD Contest Problem 已分条，使用 `[Department]` 即可；同一条目多个年份可用 `[Department (2025)]` 区分。删除 Contest Website / Program Details 类型的链接。Hobbies 只有句末的 [Medal]，不单独起一行；照片本身可点击，避免重复 [Photo]。
7. **外部来源**：对应具体奖项与年份，确认本人姓名或队伍。优先官方结果、系所、学院、学校和政府；不把通用首页、其他团队的成绩或旧年份名单当获奖公告。全部 http/https 外部链接使用 `target="_blank" rel="noopener noreferrer"`，即使禁用 JavaScript 也保留此行为。内部锚点正常定位，邮件链接保持 mailto。
8. **论文**：甲骨文论文 J1 放在 More 的 2025 年分组。 C3（SOCC 2024）放在 More 的 2024 年分组。右侧仅标注 Selected，侧栏保留 Google Scholar，不重复在栏目右侧出现。标题下说明严格为 `* denotes equal contribution.`，不加括号或 Selected work.；更多论文的原生展开按钮收起为 More ＋、展开为 Less −，不显示篇数，可访问名称应能区分论文与奖项并跟随状态。期刊按发表先后编号：J1 为 2025 年甲骨文论文，J2 为 2026 年 CB-EVO；J1 / J2 / C1–C19 在此对应关系上保持稳定，预印本独立编号为 P1、P2；P2（RTLREX）位于 Selected 首位，C1（DATE 2024）放在 More 的 2024 年分组。Trinity 放在 More 的 2026 年分组，标注 arXiv / Preprint / 2026，使用正式 arXiv ID 与官方 `@misc` 引用，不虚构会议录用或待刊状态。所有论文作者顺序完整，本人加粗，星号表示 equal contribution。Invited paper、In Chinese 与 To appear 分别按事实使用。除 To appear 和明确标注的 arXiv 预印本外，每篇必须有一个经过核对的 DOI。查不到 DOI 时按用户要求标为 To appear；不得使用相似题目的 DOI。
9. **论文 PDF**：优先正式官方全文或作者提供的可公开最终稿；下载后核对内容，存放 `site/files/papers/`。查看链接用 `files/papers/文件名.pdf`，不得链接其他人的个人网页、远程 PDF 或临时下载 token。保留 PDF 内容，在 manifest 记录来源与 SHA-256；如用户授权修改页面方向，还需记录 normalization。
10. **照片**：沿用真实照片，不生成或改写人物。原始照片字节保持不变；PDF 如需转正，必须得到用户明确授权，只调整页面方向而不改扫描内容，并更新公开清单中的 SHA-256。首页羽毛球照片使用 4:3、`object-position: 50% 53%` 半身裁切；弹窗使用 `crop_top: 0.25` 只裁上方窗帘。方向先遵循正确 EXIF；2022 ICCAD 源 PDF 设置 270° 页面方向并重新生成正向预览，页面不再叠加旋转。图片有准确英文 alt，惰性加载，不在首页提前请求所有奖项图片。媒体点击直接在当前页弹窗，支持电脑两侧 / 手机图下的图标翻页、左右键、双向触控滑动、右上角图标关闭、Escape、焦点返回；翻页先解码新图，再用 100ms 淡出与 180ms 淡入配合 16px 水平位移，图框高度过渡 200ms；系统开启减少动态效果时取消这些动画；保留原相册作为无 JS / Ctrl 或 Cmd 点击回退。只有 View Original 查看链接，不添加下载按钮或 download 属性。
11. **Teaching**：每门课程包含正式英文课程名、教师、所属系所或学院和学期；教师在前，系所在后，以 · 分隔。有已授权评量时，在同一教师/系所段落末尾放 `· [Student Evaluations]`；中点仅在前后信息同行时显示，链接另起一行时隐藏中点，本地 PDF 新分页查看、不显示分数；合并多学期报告须在链接提示和来源清单写明实际学期，保留所有续页。Hardware Security 属于 Institute of Information Security。不同学院课程不能统一写成 CS。助教奖项括号采用 `Spring 2025` / `Fall 2025` 格式，表示教学对应学期；证书学年度第 1 学期转换为该学年开始公历年的 Fall，第 2 学期转换为下一公历年的 Spring。不得把次年 2 月或暑假颁发日期当成教学学期。Awards 日期列为颁发月份，说明与相册另注明实际学期。
12. **图标**：使用经典繁方篆「唐」，字体白色、背景 `#4E7DC3`，无白色内框。页首 35px 用 `brand.svg` 原始字形；favicon 用已确认的 B 小尺寸版本，保留所有轮廓并调整至 16px 网格，同时提供 SVG 与 16×16 / 32×32 PNG。页面明确填写 sizes，修改时更新版本参数。不得放大低清截图作为正式图标；完整字体不进公开仓库，来源元数据和 SHA-256 见 `THIRD_PARTY_NOTICES.md`。
13. **响应式与可访问性**：电脑两列，手机单列，导航可展开；320px 起无横向溢出。600px 及以下的简介区先显示邮箱，再显示下一行的 Hsinchu, Taiwan；两行横跨简介宽度，图标与正文分别左对齐。手机菜单按钮只留三横线、46px 触控区域，必须有随展开状态更新的 aria-label。菜单布局下，上滑页面（scrollY 增大）隐藏页首、下拉（scrollY 减小）显示，260ms 缓动平移、12px 累积阈值；展开菜单时始终显示，关闭才恢复；键盘焦点须能唤回页首，减少动态效果时不动画，桌面页首始终可见。修改样式或脚本交互后更新模板中的资源版本参数。保留语义标题、可见键盘焦点、跳转链接、对话框标签，以及无 JavaScript 的基本阅读和图片链接。
14. **公开范围**：允许本次明确授权的奖状、奖杯、奖牌、照片和具体最终论文；不公开身份证件、成绩单、申请表、推荐信、录取通知、学生奖惩记录、未授权稿件或整个资料目录。用户已确认公开 CV 不含电话号码，保留学校邮箱，后接个人邮箱 mark.wqtang@gmail.com。
15. **引用复制**：BibTeX 控件始终位于每篇论文所有其他资源之后；字号、边框与内边距采用 DOI / PDF 的公共样式，图标间距 0.2rem，不设置造成额外留白的固定最小宽度。复制成功后仅在按钮内显示勾号与 Copied 2 秒，不弹提示框或新分页，标签预留两种状态的宽度，保持按钮尺寸。失败时提供选中代码的弹窗和手动复制；无 JS 使用原生展开文本。引用来自 `content/citations.json`，记录来源，按正式元数据保存作者、题名、刊会、年份与已核实的卷期/页码/DOI；不把共同一作星号、网页粗体或页面状态当作作者名。待刊用 To appear note，不补造字段；甲骨文论文用正式英文题名、作者和 In Chinese note。
16. **图片性能**：所有相册媒体必须有本地 WebP preview；首页活动照片复用这些预览。View Original 始终指向原 JPG / PDF，禁止把原图替换成有损预览。用 `scripts/optimize_images.py` 处理 manifest 已审核的公开图，不从私人档案批量读取；保留 `preview_source` 以便重复生成，更新 `content/image-previews.json` 与派生资产 SHA-256。新增照片后先生成预览，再 build。首页羽毛球原图只在用户点击后请求，其余奖项弹窗优先使用预览；不提前加载全部 87 张媒体。
17. **分享与导航**：导航顺序为 About / News / Research / Publications / Experience / Awards / Teaching / Hobbies；正文 Education & Experience 位于 Publications 之后、Awards & Honors 之前。首页和相册保留绝对 URL 的 og:image、图片宽高与 alt、Twitter summary_large_image。分享图固定 1200×630，只显示英文姓名，学校上方写系所，研究方向单行为 Electronic Design Automation · AI for EDA；文字与头像间距 84px，照片左侧起点 68px，左上 Homepage 32px，底部网址与地名 30px。当前浏览器与首页分享标题 Wuqian Tang、摘要 CS Ph.D. Candidate at National Tsing Hua University.，不追加 Learning 或研究描述。头像、姓名、学校或研究方向改变后，从 `content/social-preview.html` 用 Chromium 按 1200×630、设备倍率 1 重渲染 PNG，等待图片和字体加载，保留 PNG，并以 JPEG RGB quality 95、4:4:4、optimized 导出分享版；更新新版本图片文件名、全部分享标签与 manifest，旧图片地址保留可访问。正式分享直接使用原网址，参数仅用于诊断缓存；各平台真实卡片效果不能由本站爬虫 UA 检查替代。ORCID 等身份链接须由正式个人记录及论文匹配核对，不能只凭同名猜测；与 Person sameAs 同步。

Hobbies 用词参考了 [Siyuan Jiang 的学术主页](https://siyuanj.github.io/) 中同名栏目；它直接表达爱好，适合当前内容。网站不需要附上这条用词参考。

资源换行规范：Awards 的 `│` 与后面的 `Announcements:` 标题作为不可拆分的行内整体；Teaching 新增的 `·` 与 `[Student Evaluations]` 同样一起换行。保留后续链接的独立折行能力。

## 文件与更新步骤

| 文件 | 用途 |
| --- | --- |
| `content/profile.json` | 论文、奖项、月份、官方链接、课程和经历数据 |
| `content/citations.json` | 23 篇 BibTeX 引用、来源与核对日期；需与论文数据同步维护 |
| `content/homepage.html` | 首页结构和 About / Hobbies 文案 |
| `content/award-gallery.html` | 相册模板 |
| `content/public-assets.json` | 明确审核的公开文件路径、来源和 SHA-256 |
| `content/image-previews.json` | 87 张 WebP 的大小、来源 SHA-256、尺寸与编码记录 |
| `content/social-preview.html` | 1200×630 社交分享图的可编辑设计源 |
| `site/assets/css/main.css` | 响应式布局、字体、颜色、照片展示裁切 |
| `site/assets/js/main.js` | 导航、首页/相册弹窗、预览方向与裁切、触控翻页、折叠条目与返回定位 |
| `scripts/build.py` | 生成页面并检查公开目录、DOI 和本地 PDF 链接规范 |
| `scripts/optimize_images.py` | 从已审核公开 JPEG / PDF 预览生成 WebP；需要 Pillow 的 WebP 编码支持 |
| `content/Wuqian_Tang_Public_CV.tex` | 公开 CV 可编辑源文件 |
| `preview/` | 设备预览、浏览器与可访问性验证结果，未部署到网站 |

更新流程：修改数据或模板 → 只复制审核过的公开文件并更新 manifest → 生成页面 → 检查 → 预览 → 只提交本网页仓库的变更 → 推送 master → 检查 GitHub Actions 与线上版本。

照片变更时，在 build 前额外运行 `python3 scripts/optimize_images.py`；日常构建及部署直接使用提交的 WebP，无需安装 Pillow。分享图只在其内容变化时重渲染，不能在每次构建里下载字体或访问私人资料。

```sh
python3 scripts/build.py
python3 scripts/build.py --check
node --check site/assets/js/main.js
git diff --check
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

不要直接修改生成的 `site/index.html` 或 `site/awards/*.html` 来保存正文变化；它们会被下一次 build 覆盖。不要从网页仓库的父目录执行会混入个人资料的 `git add`。

## 本次验收

主页验证覆盖 1440×1000、1024×768、820×1180、768×1024、390×844、320×568、844×390；包含菜单、展开论文、图片弹窗、200% 字体和禁用 JavaScript。相册验证覆盖电脑、平板、手机和 320px 手机，包括 PDF 预览、左右键翻页、关闭、返回折叠奖项定位和无 JavaScript 原图访问。

本轮新增验证涵盖首页所有 86 份资源链接的预览（另单独检查内嵌羽毛球照片）、资源顺序、所有外部链接的新分页属性与实际打开行为、助教新闻学期筛选、Awards 时间范围固定换行、Education / Work Experience 单行日期与博士预计毕业时间、两种羽毛球裁切、手机横屏弹窗边界、键盘/触控翻页和无 JavaScript 相册回退。四种尺寸的补充检查核对头像双角线（右上 29px、左下 58px）、日期的电脑/平板右对齐与手机左对齐、篆体 SVG 图标、Materials / Announcements、Journal 链接末位、原生正向奖状与句末 [Medal]；390px 和 320px 另核对邮箱下一行的地点及左对齐。桌面与手机首页/相册及打开的桌面弹窗 WCAG 自动扫描均无报告项。33 个本地 HTML 页面的 556 处本地链接与图片引用、95 个外部锚点的新分页属性、公开文件清单及原始 SHA-256 均验证通过。

结果见 `preview/validation.json`、`preview/gallery-validation.json`、`preview/revision-validation.json`、`preview/followup-validation.json`、`preview/accessibility.json`、`preview/viewer-motion-validation.json`、`preview/layout-refinement-validation.json`；设备截图与裁切/奖状弹窗截图位于 `preview/`。上一版部署已匿名核对首页、样式、脚本、方篆 SVG、转正奖状及预览、31 个相册、5 份论文 PDF 和当时全部 116 份 manifest 资产；本轮新增 87 张 WebP 与分享图后，manifest 为 204 份资产。屏幕尺寸模拟与自动扫描不能替代真实设备或人工阅读。

最新布局补充验证覆盖 1440px、820px、390px、320px、600px 和 601px：五条教育/工作日期均为单行，600px 及以下左对齐，以上右对齐；右上角线宽高为左下角的一半，颜色和线宽一致；所有尺寸无横向溢出。已刷新电脑、平板、手机首页及 Education & Experience 截图，并人工查看手机日期与头像装饰。

本轮动效验收另覆盖电脑、平板、手机、320px 手机和手机横屏的动画帧、控件位置、连续翻页、双向滑动、键盘 Enter 激活、关闭重开、相册页、慢速加载和减少动态效果；电脑 / 手机打开的弹窗可访问性扫描通过。

BibTeX 验收结果见 `preview/bibtex-validation.json`，截图为 `preview/bibtex-*.png`。覆盖 1440×1000、820×1180、390×844、320×568 和 844×390：电脑逐篇读取实际剪贴板核对全部 21 篇，其他尺寸核对 TAPCO、甲骨文与待刊记录；全部按钮在原有链接最后、反馈后尺寸不变；复制拒绝和 API 不可用时回退正确，弹窗重试、手动选择、Escape、关闭与焦点返回正常；重新打开不会保留前一篇的 Copied；窄屏无横向溢出。无 JS 原生展开文本通过。电脑和手机首页及引用弹窗的 WCAG 自动扫描没有报告项。独立使用 BibTeX 0.99d / plain.bst 处理 21 条引用无错误；只有甲骨文期刊实际仅有期号、没有卷号，因此标准样式给出 number without volume 提示，不为消除提示伪造卷号。

图片与分享验收见 `preview/performance-sharing-validation.json`：覆盖 1440×1000、1024×768、1000×768、820×1180、390×844、320×568、844×390，无横向溢出；Teaching 导航定位及当前栏目高亮正常，另验证连续调整手机竖屏、横屏、桌面与 320px 时重新计算观察区域。首页三张活动照片只请求 WebP，除头像外不请求原 JPEG；桌面和手机羽毛球点击后才请求原图，其他奖项弹窗保持使用预览；View Original 指向原 JPEG / PDF。全部 31 个相册的 87 张 WebP 均实际解码成功，页面浏览不会请求原始文件。首页与相册的分享元数据、ORCID 和 sameAs、16/32px favicon 尺寸与原版页首图标均核对；电脑/手机首页可访问性扫描通过，并读取一次真实 BibTeX 剪贴板作回归检查。全部原有 116 份 manifest 文件的 SHA-256 保持不变，87 张 WebP 的实际格式、尺寸与无 EXIF 状态核对通过；分享 PNG 尺寸为 1200×630。

WebP 弹窗回归再次覆盖五种尺寸、实际动画帧、双向滑动、键盘、连续翻页、关闭重开、相册页、慢速加载和减少动态效果；桌面/手机弹窗可访问性扫描通过。电脑、平板、手机及 Hobbies 截图已刷新；分享图已人工查看姓名、学校、研究文字无截断。

分享图修订验收见 `preview/social-preview-validation.json`：仅显示英文名、系所在学校上方、研究方向在一行、文字与照片间距 84px、照片左侧起点 68px、Homepage 32px、底部网址与地名 30px，所有文字位于 1200×630 画布内，已人工查看。用户已确认 Android LINE 新测试地址能够显示修订前的 PNG，保留该事实与缓存推断。

最新按钮间距及分享标签验收见 `preview/bibtex-spacing-sharing-validation.json`：电脑与手机 DOI / PDF / BibTeX 的左右内边距均为 7.2px、字号 13px、圆角 4px，电脑高度 26px、手机高度 44px；BibTeX 图标间距 3.2px，按钮宽度约 74.77px，Copied 状态尺寸与实际剪贴板核对通过。首页和全部 31 个相册的版本化图片标签及 CSS / JS 地址检查通过。

手机导航验收见 `preview/mobile-header-validation.json`：覆盖 390×844、320×568、820×1180、844×390、999×768、1000×768、1440×1000。验证实际中间动画帧、上滑隐藏／下拉显示、微小滑动不闪动、正文无布局位移、展开菜单后连续双向滚动仍保持显示、关闭后恢复收放、键盘焦点显示与 Escape 关闭、顶部恢复显示、减少动态效果、相册页首、无 JS 导航回退；手机可访问性扫描通过，桌面保持导航可见。手机与平板截图、展开菜单截图已刷新。

部署结果可在 [GitHub Pages 工作流](https://github.com/wuqian-tang/wuqian-tang.github.io/actions/workflows/pages.yml) 查看；本记录随此次 master 提交发布。以后继续更新时，以最新成功工作流和线上实际文件为准。
