# IELTS 复习资料集 · Day-by-Day Review Collection

一份以「天」为单位的雅思复习资料集，用于系统安排听、说、读、写四项技能的每日学习与打卡记录。

## 诊断与目标 Diagnosis & Target Scores

来自老师的阶段反馈（2026-07-22），已融入下方每日模板的对应板块中：

| 技能 | 当前 → 目标 | 主要问题 |
| --- | --- | --- |
| 听力 Listening | 6.5 → 7.0 | 选择题和配对题丢分多（干扰项太多） |
| 阅读 Reading | 6.0 → 7.0 | 不仔细核对原文证据（大脑下意识补充信息）；对"同义替换"反应不够快 |
| 写作 Writing | 6.0 → 6.5 | 小作文只描述数据、缺少宏观视角，容易漏掉数据比较；大作文分论点未展开细节，只解释但不够透彻 |
| 口语 Speaking | 5.5 → 6.5 | Part 3 回答缺乏层次感、不展开细节；考试状态不稳定，擅长话题答得好，不擅长话题明显偏弱 |

## 结构 Structure

```
daily/
  day01.md ~ day10.md   # 10 天为一个复习周期，每天一个 Markdown 文件
  progress.md            # 记录当前周期进行到第几天
```

## 每日循环 10-Day Rotation

以 10 天为一个周期循环安排四项技能；阅读与口语是老师反馈中差距最大的两项（均差 1.0 分），各多安排一次加练：

| Day | 重点 |
| --- | --- |
| Day 1 | 听力 Listening |
| Day 2 | 阅读 Reading |
| Day 3 | 写作 Task 1 |
| Day 4 | 口语 Speaking |
| Day 5 | 词汇 & 语法 Vocabulary & Grammar |
| Day 6 | 写作 Task 2 |
| Day 7 | 阅读 Reading 加练（弱项加练） |
| Day 8 | 口语 Speaking 加练（弱项加练） |
| Day 9 | 综合复习 Comprehensive Review |
| Day 10 | 模拟测试 Full Mock Test |

第 10 天结束后回到 Day 1，结合 Day 9、Day 10 的复盘结果调整下一轮周期的难度与重点。

## 每日文件模板 Daily Template

每个 `dayXX.md` 文件包含以下板块：

- **今日目标**：当天的核心学习任务
- **学习内容**：按时间段记录具体学习安排
- **词汇积累**：当天新学单词/短语、释义与例句
- **练习记录**：练习材料来源、正确率、用时
- **错题 & 难点**：需要重点复盘的问题
- **反思总结**：当天学习的心得与改进点
- **打卡 Checklist**：完成情况自查

## 使用方法 How to Use

1. 每天打开对应的 `daily/dayXX.md`，按模板填写当日学习记录。
2. Day 9（综合复习）时回顾整个周期的笔记，整理错题本。
3. 完成 10 天后，回顾 Day 9、Day 10 的综合复习与模拟测试结果，评估薄弱环节，据此调整下一轮复习重点。

## 自动生成练习题 Auto-Generated Daily Exercises

`daily/progress.md` 记录当前周期进行到第几天。配置为每日定时任务（routine）后，每次触发会：

1. 读取 `daily/progress.md` 的 Current Day，推进到下一天（1-10 循环）。
2. 根据当天技能重点（见上方 10-Day Rotation）和"诊断与目标"中的薄弱点，生成一套可直接练习的题目（而非空表格模板），写入对应 `daily/dayXX.md`。**统一标准：题量对齐真实考试单次强度（"大量级"），而不是象征性的几道题**：
   - **听力日**：**完整 4 个 Section**（Section 1 日常对话、Section 2 日常独白、Section 3 学术讨论、Section 4 学术讲座），每个 Section 约 10 题，共约 40 题，与真实考试单次听力题量一致。每个 Section 各生成一段可在网页播放的听力音频（见下方"听力音频自动生成"）。
   - **阅读日 / 阅读加练日**：**3 篇**不同话题的学术风短文（各 300-400 词），每篇 10-13 题（判断/段落匹配/摘要填空等题型混合），共约 35-40 题，附题目与原文的同义替换对照；阅读加练日需换一套不同的话题和题型组合，避免和常规阅读日重复。
   - **写作 Task 1 日**：**2 个**不同图表类型的数据描述任务（文字呈现数据），各附高分范文（含 Overview + 至少 2 处数据比较）。
   - **写作 Task 2 日**：**2 个**不同类型的大作文题目，各附完整范文（每段按"观点-解释-例子-结果"展开）。
   - **口语日 / 口语加练日**：Part 1（**3 组**话题）+ Part 2（1 张 cue card + 范文）+ Part 3（**8 个**追问，标注追问角度，给出完整分层作答范例）；加练日需专挑不擅长/生疏的抽象话题，与常规口语日区分开。
   - **词汇语法日**：**25 组**易混淆同义替换词组 + **4 个**语法专项训练（各配数道练习题）。
   - **综合复习日**：针对诊断的 4 个问题各安排一次限时专项训练（听力干扰项识别、阅读证据核对、写作细节展开、口语分层作答）。
   - **模拟测试日**：完整全真模拟题——听力 4-Section 40 题（含音频）+ 阅读 3 篇 40 题 + 写作 Task1&2 + 口语 Part1-3，外加对照目标分数的复盘表格。
3. 更新 `daily/progress.md` 的 Current Day 与 Last Generated，提交并推送。

### 听力音频自动生成 Listening Audio Generation

听力日（Day 1、Day 10 模拟测试）每个 Section 都会生成一份真人配音的 mp3，直接嵌入 `dayXX.md`，在 GitHub 网页上即可点击播放，无需额外工具。4 个 Section 的脚本/音频统一按 `dayXX-sectionN` 命名，例如 Day 1 用 `daily/audio/day01-section1.json` + `day01-section1.mp3` ... 一直到 `day01-section4.json` + `day01-section4.mp3`：

1. 按对话/独白内容为每个 Section 整理出 `daily/audio/dayXX-sectionN.json`（角色 → 音色映射 + 逐句台词，格式见文件内注释/示例；独白只用一个角色即可；Section 1/2 建议用日常场景如租房/图书馆/社区中心，Section 3/4 建议用学术讨论/讲座）。
2. 对每个 Section 运行 `python3 scripts/generate_listening_audio.py --script daily/audio/dayXX-sectionN.json --out daily/audio/dayXX-sectionN.mp3`：
   - 依赖 [`edge-tts`](https://pypi.org/project/edge-tts/)（`pip install edge-tts`）和系统 `ffmpeg`。
   - 每个说话人使用不同音色合成，再按顺序拼接并插入停顿，输出一个 mp3。
   - 单个 Section 台词较长时（10 题量级，通常 15-20 句对话/6-9 段独白），TTS 逐句请求耗时可能超过 2 分钟，建议单独执行、适当调大超时时间。
   - 若运行环境经由带自签名证书的出站代理（如本仓库的自动化 routine 容器），脚本会自动把代理 CA 追加进 `certifi` 的证书库，避免 TTS 请求报 SSL 校验失败。
3. 在对应 Section 的小节里插入播放器：
   ```html
   <audio controls src="https://raw.githubusercontent.com/daxingxing/IELTS/claude/awesome-knuth-94zwrc/daily/audio/dayXX-sectionN.mp3"></audio>
   ```
   注意必须使用 `raw.githubusercontent.com` 的直链（而非 `github.com/.../blob/...`），播放器才能在 GitHub 网页渲染中正常出现；下载到本地或在其他 Markdown 工具中查看则只会显示为普通链接。
4. 在 `打卡 Checklist` 对应的打卡项后面，为 4 个 Section 各加一个小的播放徽章按钮，方便打卡时直接点开音频（GitHub 不支持自定义 JS，点击后会跳转到 mp3 直链，浏览器会用自带的极简播放器打开/自动播放，效果等同于一个"小播放按钮"）：
   ```markdown
   - [ ] 完成今日学习内容 [![▶ Section 1](https://img.shields.io/badge/%E2%96%B6-Section%201-1f6feb)](https://raw.githubusercontent.com/daxingxing/IELTS/claude/awesome-knuth-94zwrc/daily/audio/dayXX-section1.mp3) [![▶ Section 2](https://img.shields.io/badge/%E2%96%B6-Section%202-1f6feb)](https://raw.githubusercontent.com/daxingxing/IELTS/claude/awesome-knuth-94zwrc/daily/audio/dayXX-section2.mp3) [![▶ Section 3](https://img.shields.io/badge/%E2%96%B6-Section%203-1f6feb)](https://raw.githubusercontent.com/daxingxing/IELTS/claude/awesome-knuth-94zwrc/daily/audio/dayXX-section3.mp3) [![▶ Section 4](https://img.shields.io/badge/%E2%96%B6-Section%204-1f6feb)](https://raw.githubusercontent.com/daxingxing/IELTS/claude/awesome-knuth-94zwrc/daily/audio/dayXX-section4.mp3)
   ```
