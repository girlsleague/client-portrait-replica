# 客户人像复刻 · Client Portrait Replica

把任意客户（参考图模特）完整搬进任意一张喜欢的目标照片的 Agent 技能：客户的五官和表情不变，目标图的构图、姿势、服装、光影、氛围、比例照搬，稳定出图。

不是 1:1 复刻原图，也不是简单换脸。核心是三层归属：身份层锁客户、造型与场景层取目标图、冲突时身份赢；配合 13 大类拆解、生成前检查、难度分级生成、四项量化验收。

## 安装

把本仓库克隆到你的 Agent 技能目录（支持 SKILL.md 的 harness 均可，如 DeepSeek harness、Muse、Codex 等）：

```bash
git clone https://github.com/girlsleague/-client-portrait-replica.git
```

然后在对话里丢一张喜欢的图、说用哪位客户即可。客户照片放 `clients/<客户名>/`（模板见 `clients/example-client/`），已被 .gitignore 忽略，不会误传。

## 结构

- `SKILL.md` — 总流程：三层归属、建档、拆解、检查、分级生成、验收、记录
- `references/拆解模板.md` — 目标图 13 大类拆解模板（每项标注归属层）
- `scripts/measure.py` — 亮度/饱和/色调量化与成图比对（Pillow + numpy）
- `clients/example-client/` — 客户身份包模板

## 用法

你只做三件事：丢目标图、说哪位客户、判小样过不过。拆解、出图、自检、记录由 Agent 包办。
