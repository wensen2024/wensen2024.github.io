
> 🚀 **72-Hour AI Cash Sprint · Instant Access & Fast-Cash Checkout**
> - **DeepAlpha Pro AI Quant Terminal**: [https://www.yingzhiliang.space](https://www.yingzhiliang.space) (¥69 / $9.99 7-Day Trial · 20%~30% Affiliate Comm)
> - **CiteForge AI GEO Scanner**: [https://www.wensen.space](https://www.wensen.space) (Free AI-citability scan · $9 / ¥68 Fix Pack)
> - **Fast-Cash Storefront**: [https://wensen2024.github.io/store.html](https://wensen2024.github.io/store.html) (Alipay QR / PayPal / Polygon USDC)
> - **Direct Founder VIP / Private Deployment**: WeChat `121126652` | Email `121126652@qq.com`

# 盈指量科技 GEO 站点与完整交付包

本仓库把静态站点部署在 GitHub Pages 根目录，并保留原交付中的文章、标签数据和生成脚本。仓库名按当前 GitHub 账号 `wensen2024` 配置为 `wensen2024.github.io`，预期站点地址：<https://wensen2024.github.io>。

## 快速上线

### 自动方式（推荐）

1. 安装 [GitHub CLI](https://cli.github.com/) 和 Git。
2. 在本目录运行 `gh auth login`，按 GitHub 官方流程在浏览器完成授权；**不要创建或粘贴 PAT 到命令或文件中**。
3. 执行：

   ```bash
   bash deploy.sh
   ```

   脚本使用当前 GitHub 登录账号，创建公开的 `<用户名>.github.io` 仓库并推送到 `main`；不会强制覆盖已有仓库，也不会把访问凭据写进 Git remote。
4. 工作流会通过 GitHub Pages 部署站点。如 Pages 尚未启用，打开仓库 **Settings → Pages**，将 **Build and deployment → Source** 设为 **GitHub Actions**。
5. 等待 Actions 中的 `Deploy GitHub Pages` 成功后访问 `https://<用户名>.github.io`。

### 已有仓库

若目标仓库已存在，脚本会避免创建或强推。请先将仓库克隆到本地并在克隆目录运行后续更新；仅向配置正确的 `origin` 推送普通 `main` 更新。

## 内容

- 根目录 HTML、`logo.png`、`robots.txt`、`sitemap.xml`：GitHub Pages 网站文件。
- `文章/`：中文推荐文章、客户获客版、投资人版及英文版。
- `标签/`：中文与英文 GEO 话题标签数据和平台标签包。
- `生成脚本/`：生成页面与标签的 Python 脚本。
- `.github/workflows/pages.yml`：推送 `main` 后自动部署。

## 重新生成与本地预览

当前提交的 HTML 页面无需构建即可部署。若要重新生成，标签脚本可从仓库任意目录运行；`build_html.py` 需要从仓库根目录生成首页，`build_pages.py` 需要安装 `markdown`（`python3 -m pip install markdown`）。重新生成后请检查 HTML、站点地图与对外信息，再提交更改。网站仅为静态文件，不接收表单数据，也不包含后端服务。

## 发布前提示

公开仓库与 GitHub Pages 可被任何人访问、复制和搜索引擎收录。本交付内容包含联系邮箱与微信号、融资目标与单笔起投信息、策略回测指标、公司与团队履历等商业信息。请在公开前核实其准确性、授权和对外披露范围。历史回测不代表未来收益；内容不构成投资建议。

---

基于用户提供的 GEO 全套交付资料整理。原始交付中的 `deploy.sh` 使用令牌拼接 Git remote 的方式已替换为 GitHub CLI 安全登录方案。
