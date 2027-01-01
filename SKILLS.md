# 技能分享

[← 回仓库首页](README.md) | [空间指令](SPACES.md)

每个 `skills/<name>/SKILL.md` 是一个独立技能。安装：把技能文件夹复制到自定义技能目录（如 `~/workspace/custom-skills/<name>/`），在 AGENTS.md 路由表按触发场景加一行。不要改技能内容，不要自动更新。

## space-self-run · 空间自运行
建空间/网页默认功能内嵌空间服务端自己运行（抓数据、查价、计算、定时刷新、调外部 API 用用户自己的 Key），脱离 Muse 不耗额度；非得调用 Muse 时先说明情况和方案、等确认。
**触发**：建空间、建网页、设定时任务时默认调用。文件 `skills/space-self-run/SKILL.md`

## welfare-check · 福利巡检
查免费试用/限免/优惠：过滤已订阅、官方源核实、免绑卡靠前、S/A/B/C 分级、五项标注（绑卡/实名/自动续费/地区/新用户）；未经授权不登录不下单。含可选羊毛情报空间指令。
**触发**：问免费/限免/优惠/羊毛，或核实福利帖。文件 `skills/welfare-check/SKILL.md`

## x-post-review · X 帖子审查
分辨引流贴与刷量、核实 GitHub/产品宣称、对照现有技能查重复、给值得装/观望/拦下结论，未经确认不擅自安装。
**触发**：贴 X 链接问装不装，或每日 X 推荐筛选。文件 `skills/x-post-review/SKILL.md`

## memory-governance · 记忆治理
最新要求为准当场改删、主记忆压约 10KB 只留一句话加指针、清理前备份、写前检查、只记结果、每周自动清理只汇报改了什么。
**触发**：记忆清理、冲突、超限。文件 `skills/memory-governance/SKILL.md`

## china-shopping-assistant · 中国电商比价
配合什么值得买海纳 MCP（ai.zhidemai.com 申请 Key）查淘宝/京东/拼多多真实价、历史低价、参数口碑，只呈现核实结果不编价。源自 uuuuuuu33/muse-china-shopping（MIT）。
**触发**：比价、查价、凑券、等大促。文件 `skills/china-shopping-assistant/SKILL.md`

## bento-grid · 便当格前端预设
浅灰底、大小不一白格拼 4 列、每格只讲一件事、强调蓝克制、动效多档，拒绝 AI 模板风，交付附桌面+移动截图。
**触发**：做网站、做空间、改版 UI 默认调用。文件 `skills/bento-grid/SKILL.md`

## 安装
```bash
git clone https://github.com/weipaopao02/muse-cn-tuozhan.git
cp -r muse-cn-tuozhan/skills/* ~/workspace/custom-skills/
```
或把仓库链接发给你的 Muse 说「装这个仓库里的技能」。

## color-trace · 照片追色
把一张照片的色调追到参考图上，本地脚本运行，强度可调，人像上限 0.75 防肤色跑偏。
**触发**：照片追色、仿色调、把这张调成那张的感觉。文件 `skills/color-trace/SKILL.md`
