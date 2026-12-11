# 专题五 · 验证测试、线上指标与一手规范出处

> 适用场景：评审重要落地页或核心交互文案的改版效果、制定上线前后验证方案、沉淀团队产品词汇表，以及溯源一手规范出处。

---

## 一、上线前 4 种低成本快检方法（NN/g）

好文案不是「写完即发布」，在写代码或上线前花 10–30 分钟即可发现绝大多数问题：

| 测试方法 | 操作步骤 | 发现什么问题 |
| :--- | :--- | :--- |
| **1. 朗读测试** | 把页面文案从头到尾出声读一遍 | 立刻暴露拗口长定语、翻译腔、喘不过气的长句、像机器人说话的套话 |
| **2. 5 秒首屏测试** | 把落地页首屏给 3–5 位目标用户看 **5 秒** 后收起，立刻问两句：「这个网站是做什么的？」「接下来你会点哪里？」 | 验证首屏价值主张是否一目了然、主行动按钮是否抢眼无歧义 |
| **3. 荧光笔测试（Highlighter Test）** | 打印文案或用文档批注，让用户用**绿色**标出「清晰且增强信任」的句子，用**红色**标出「困惑、怀疑或觉得多余」的句子 | 精准定位「营销腔」和信息黑洞，定向删改高红区 |
| **4. 完形填空测试（Cloze Test）** | 在重要说明页每隔固定词数（如每 5–7 词）挖空，请目标用户补全，计算还原率 | 定量评估专业术语是否超纲、逻辑衔接是否自然 |

---

## 二、真实任务可用性测试

围绕产品最值钱的 3–5 条核心路径（如**注册建首个项目、完成关键配置、触发报错后自行恢复、执行删除/付费确认**），找真实用户边操作边说出心里想法，记录四项指标：
1. **任务完成率**：能否在无人工提示下走通全程。
2. **单步耗时与停顿点**：用户在哪个标题、表单字段或弹窗前犹豫超过 5 秒。
3. **报错频次与恢复率**：触发校验报错后，看一遍提示能否一次性改对。
4. **回退与误触次数**：有没有点反「确定 / 取消」、点进错误链接或找不到入口。

---

## 三、上线后数据观测与 A/B 测试指标

| 文案类型 | 核心观测指标 | 异常信号与文案诊断方向 |
| :--- | :--- | :--- |
| **落地页 / 首屏 / 定价页** | 首屏滚动深度、主按钮点击率（CTR）、注册/试用转化率、跳出率 | 跳出率高但停留极短 → 首屏 5 秒看不懂做什么；滚动深但点击低 → 按钮预期不明或缺少信任证据（量化结果/无风险提示） |
| **表单与注册流程** | 单字段放弃率、校验报错率、提交成功率 | 某字段反复报错 → 规则藏在占位符或格式举例缺失；某字段集中流失 → 没解释「为什么需要收集这项信息」 |
| **报错与空状态** | 报错后一次修复成功率、空状态 CTA 点击率、同类问题客服工单量 | 报错后直接退出 → 文案太技术化或没给退路；空状态无转化 → 只写了「暂无数据」缺少价值引导与一键操作 |
| **二次确认弹窗** | 弹窗取消率、误操作申诉工单量 | 误删工单多 → 弹窗泛滥引发疲劳，或按钮仍用「确定 / 取消」导致闭眼误点 |

---

## 四、团队文案资产沉淀（产品词汇表模板）

把已验证的称呼、高频术语与组件模板沉淀成团队共享的《产品词汇表》，纳入设计走查与代码 PR 评审：

```markdown
## 产品词汇表（示例模板）
- 全站人称口径：统一用「你」，简短操作标签省略人称。
- 引号风格：统一用直角引号「」。

| 标准术语 | 禁用/勿混用词 | 英文对应 | 使用说明 |
| :--- | :--- | :--- | :--- |
| 工作区 | 空间、团队、组织 | Workspace | 最高层级协作容器 |
| 移出工作区 | 删除成员、踢出 | Remove from workspace | 仅解除协作权限，不注销对方账号 |
| 永久删除 | 彻底清除、销毁 | Permanently delete | 不可逆操作，必须配二次确认弹窗 |
```

---

## 五、一手规范出处索引

### 1. GitHub 开源中文规范与工具
- 中文文案排版指北：`sparanoid/chinese-copywriting-guidelines` — https://github.com/sparanoid/chinese-copywriting-guidelines
- 中文技术文档的写作规范：`ruanyf/document-style-guide` — https://github.com/ruanyf/document-style-guide
- W3C 中文排版需求（clreq）：`w3c/clreq` — https://github.com/w3c/clreq （阅读版：https://w3c.github.io/clreq/ ）
- Ant Design 开源仓库：`ant-design/ant-design` — https://github.com/ant-design/ant-design
- Mailchimp Content Style Guide 开源仓库：`mailchimp/content-style-guide` — https://github.com/mailchimp/content-style-guide
- AutoCorrect（CI/CD 中文排版门禁）：`huacnlee/autocorrect` — https://github.com/huacnlee/autocorrect
- Pangu.js（网页盘古之白兜底库）：`vinta/pangu.js` — https://github.com/vinta/pangu.js

### 2. 国内大厂官方网页 / 产品设计系统文案规范
- Ant Design 文案规范（蚂蚁集团）：https://ant.design/docs/spec/copywriting-cn
- Semi Design 文案规范（字节跳动）：https://semi.design/zh-CN/other/content
- Arco Design 反馈组件文案指南（字节跳动）：https://arco.design/docs/feedback/message 、https://arco.design/docs/feedback/modal 、https://arco.design/docs/feedback/notification
- TDesign 组件设计指南（腾讯）：https://tdesign.tencent.com/vue/components/dialog 、https://tdesign.tencent.com/vue/components/tooltip
- 华为 HarmonyOS Design《界面用语》：https://developer.huawei.com/consumer/cn/doc/design-guides-V5/basic-concept-0000001795698493-V5
- 微信 / WeUI 设计规范：https://weui.io/ 、https://developers.weixin.qq.com/

### 3. 全球标杆网页端 UX 文案与可用性实证研究
- Nielsen Norman Group（NN/g）：
  - *How Users Read on the Web*：https://www.nngroup.com/articles/how-users-read-on-the-web/
  - *Concise, SCANNABLE, and Objective*：https://www.nngroup.com/articles/concise-scannable-and-objective/
  - *F-Shaped Pattern of Reading on the Web*：https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
  - *Inverted Pyramid: Writing for Comprehension*：https://www.nngroup.com/articles/inverted-pyramid/
  - *Error-Message Guidelines*：https://www.nngroup.com/articles/error-message-guidelines/
  - *Confirmation Dialogs Can Prevent User Errors*：https://www.nngroup.com/articles/confirmation-dialogs/
  - *Writing Hyperlinks*：https://www.nngroup.com/articles/writing-links/
  - *Top 10 Guidelines for Homepage Usability*：https://www.nngroup.com/articles/top-10-guidelines-for-homepage-usability/
  - *“Powered By AI” Is Not a Value Proposition*：https://www.nngroup.com/articles/ai-value-proposition/
  - *How to Test Content with Users*：https://www.nngroup.com/articles/testing-content-websites/
- Google Material Design 3 Content Design：https://m3.material.io/foundations/content-design/overview 、https://m3.material.io/foundations/content-design/style-guide
- Google Developer Documentation Style Guide：https://developers.google.com/style/tone 、https://developers.google.com/style/voice 、https://developers.google.com/style/link-text 、https://developers.google.com/style/ui-elements
- Apple Human Interface Guidelines（Writing）：https://developer.apple.com/design/human-interface-guidelines/writing
- Shopify Polaris Content Guidelines：https://polaris.shopify.com/content 、https://polaris.shopify.com/content/voice-and-tone 、https://polaris.shopify.com/content/actionable-language 、https://polaris.shopify.com/content/error-messages
- Mailchimp Content Style Guide：https://styleguide.mailchimp.com/ 、https://styleguide.mailchimp.com/voice-and-tone
