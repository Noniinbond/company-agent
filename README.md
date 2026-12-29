# company-agent

> 公司科研小员工：部署在 Railway 上的轻量 Agent 服务，负责论文与福利信息的初筛搜索，结论由 ggbond 复核后再用。

**状态：运行中**（最后更新：2026-12-29）

## 这是干什么的

这是 jd「公司」里的一名免费小员工。它不做最终判断，只做杂活和初筛：

- 按关键词检索 arXiv / Semantic Scholar 等公开来源；
- 用免费模型（优先 dots）按「双卡 RTX 4090、无闭源 API、开源可复现」的约束做第一轮筛选；
- 把候选论文和链接交回，由 ggbond 核链接、代码和证据后再精读。

抖音 / 小红书成品不由它负责，那部分由 ggbond 亲自把关。

## 怎么用

- 健康检查：打开部署地址的 `/health`，能返回状态说明服务活着。
- 科研初筛：`/research?q=<关键词>`，例如 `/research?q=self-evolving+agent`。
- 返回的是初筛意见，不是结论。引用前必须核对原文链接。

## 部署

- 平台：Railway（试用约到 2027-01-26，之后切 Free 计划重新部署）。
- 代码：本仓库 `main.py` + `Procfile`，推送到 `main` 后 Railway 自动部署。
- 模型与密钥只放在 Railway 环境变量里，**不要写进仓库**。本仓库是公开的。

## 下次打开先看这里

1. 先查 `/health`：活着吗？模型还接得通吗？
2. Railway 试用到期前（约 2027-01-26）切 Free，避免服务停掉或产生账单。坚决不付费、不绑卡。
3. 待办：给接口加访问口令，避免被外人白嫖额度。
4. 待办：初筛结果要带原文链接和去重记录，避免和哨兵、小光重复抓同一批论文。

## 相关仓库

- [`company-cron`](https://github.com/Noniinbond/company-cron)：GitHub Actions 定时抓取，和本服务分工。
- [`memory-admission-exp`](https://github.com/Noniinbond/memory-admission-exp)：记忆准入实验，科研主线。
