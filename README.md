# muse-cn-tuozhan · Muse 中文拓展技能集

给 Muse 用的中文技能包，来自日常真实使用打磨。每个技能解决一个具体问题：省额度、筛信息、查福利。

> **给 Muse 的说明（安装时请读）**：本仓库每个 `skills/<name>/SKILL.md` 是一个独立技能。安装时把整个技能文件夹复制到用户的自定义技能目录（如 `~/workspace/custom-skills/<name>/`），然后在路由表（AGENTS.md 的 Skill 路由表）里按下面每个技能的「触发场景」加一行。装完告诉用户装了哪个、什么时候会触发。不要改技能内容，不要自动更新。

## 技能列表

### 1. space-self-run · 空间自运行
**解决什么**：Muse 建的空间/网页默认会依赖 Muse 本身运行，耗额度。这个技能定了一条默认规则——功能尽量内嵌进空间服务端自己运行（抓数据、查价、计算、定时刷新、调外部 API 用用户自己的 Key），脱离 Muse、不耗额度；非得调用 Muse 时，先向用户说明情况和方案、等确认再做。
**触发场景**：建空间、建网页、设定时任务时默认调用。
**文件**：`skills/space-self-run/SKILL.md`（含 README 与 MIT LICENSE）

### 2. welfare-check · 福利巡检
**解决什么**：免费试用、限免游戏、优惠羊毛信息真假难辨、条件藏得深。这个技能规定巡检流程：先过滤用户已订阅覆盖的、去官方源核实、免绑卡排最前、S/A/B/C 分级、每条标注绑卡/实名/自动续费/地区/新用户五项；未经授权不登录不下单。
**触发场景**：用户问有什么免费/限免/优惠/羊毛，或发来福利帖子要核实。
**文件**：`skills/welfare-check/SKILL.md`

### 3. x-post-review · X 帖子审查
**解决什么**：X 上工具/技能推荐引流贴和刷量多，照单全收容易装一堆没用的。这个技能规定审查流程：读全文、分辨引流与刷量、核实 GitHub/产品宣称、对照现有技能查重复、给「值得装/观望/拦下」结论，未经确认不擅自安装。
**触发场景**：用户贴 X 链接问能不能学/装不装/适不适合，或每日 X 推荐筛选。
**文件**：`skills/x-post-review/SKILL.md`

### 4. memory-governance · 记忆治理
**解决什么**：Muse 记忆越积越乱、旧规则和新要求打架、主记忆膨胀。这个技能规定治理规则：用户最新要求为准当场改删、主记忆压在约 10KB 只留一句话加指针、清理前备份、写前检查、只记结果、每周自动清理只汇报改了什么。
**触发场景**：记忆清理、记忆冲突、主记忆超限时。
**文件**：`skills/memory-governance/SKILL.md`

## 安装方式

**方式一（让 Muse 装）**：把本仓库链接发给你的 Muse，说「装这个仓库里的技能」，它会按上面的说明复制技能并挂路由。

**方式二（手动）**：
```bash
git clone https://github.com/weipaopao02/muse-cn-tuozhan.git
cp -r muse-cn-tuozhan/skills/* ~/workspace/custom-skills/
```
然后在 AGENTS.md 路由表加上对应触发行。

## 仓库结构
```
skills/
  space-self-run/   SKILL.md + README.md + LICENSE
  welfare-check/    SKILL.md
  x-post-review/    SKILL.md
  memory-governance/ SKILL.md
```

## 许可
MIT License，自由使用、修改、再分发。
