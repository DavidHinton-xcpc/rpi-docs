<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import resourcesArt from './art/resources.svg'
import packageArt from './art/package.svg'
import desktopArt from './art/desktop.svg'
import agentArt from './art/agent.svg'

const { lang } = useData()
const zh = computed(() => !lang.value.startsWith('en'))
const libraries = [
  ['rpi-ai', '模型接入', 'Model access'],
  ['rpi-agent', '执行循环', 'Agent loop'],
  ['rpi-tools', '内置工具', 'Built-in tools'],
  ['rpi-harness', '会话管理', 'Sessions'],
  ['rpi-plugin-sdk', '扩展接口', 'Extension API'],
]
const steps = computed(() => [
  {
    art: resourcesArt,
    name: zh.value ? '基础组件' : 'Building Blocks',
    inputs: zh.value ? 'Skills + Extensions + Prompts' : 'Use alone or combine',
    parts: zh.value ? [
      ['技能', '用 SKILL.md 说明操作步骤'],
      ['扩展', '提供工具、命令或模型接口'],
      ['提示词', '设定常驻指令和命令模板'],
    ] : [
      ['Skills', 'Steps in SKILL.md'],
      ['Extensions', 'Tools, commands, providers'],
      ['Prompts', 'Instructions and templates'],
    ],
    detail: 'SKILL.md · cdylib · SYSTEM.md',
    next: zh.value ? '组合打包' : 'Bundle',
  },
  {
    art: packageArt,
    name: 'Agent Package',
    inputs: zh.value ? '技能 + 扩展 + 提示词' : 'Skills + extensions + prompts',
    parts: zh.value ? [
      ['清单', '声明包名、版本与所需工具'],
      ['资源', '区分默认技能和按需技能'],
      ['分发', '按名称或发行清单安装'],
    ] : [
      ['Manifest', 'Name, version, tools'],
      ['Skills', 'Default or on demand'],
      ['Install', 'By name or manifest'],
    ],
    detail: 'ZIP · rpi-package.json',
    next: zh.value ? '加入桌面 UI' : 'Add desktop UI',
  },
  {
    art: desktopArt,
    name: zh.value ? 'WorkrPi 桌面插件' : 'WorkrPi Desktop Plugin',
    inputs: zh.value ? 'Agent Package + 桌面 UI' : 'Agent Package + desktop UI',
    parts: zh.value ? [
      ['入口', '从侧栏或斜杠菜单打开'],
      ['面板', '填写参数、预览并插入草稿'],
      ['权限', '按需授权文件读取等操作'],
    ] : [
      ['Entry', 'Sidebar or slash menu'],
      ['Panel', 'Preview and insert drafts'],
      ['Access', 'Allow file reads'],
    ],
    detail: 'TAR · plugin.json',
    next: zh.value ? '启动会话' : 'Start a session',
  },
  {
    art: agentArt,
    name: zh.value ? '完整 Agent' : 'Complete Agent',
    inputs: zh.value ? '以上组件 + 核心运行时' : 'All components + core runtime',
    parts: zh.value ? [
      ['模型', '根据上下文决定下一步'],
      ['工具', '执行操作并返回结果'],
      ['会话', '保留对话历史，支持续接'],
    ] : [
      ['Model', 'Chooses the next action'],
      ['Tools', 'Act and return results'],
      ['Session', 'Keeps chat history'],
    ],
    detail: zh.value ? '终端 · 桌面 · 移动端 · Web · IDE' : 'Terminal · Desktop · Mobile · Web · IDE',
  },
])
</script>

<template>
  <figure class="composition-figure">
    <div class="pipeline">
      <div v-for="(step, i) in steps" :key="step.art" class="stage">
        <img :src="step.art" width="200" height="156" :alt="step.name">
        <div v-if="step.next" class="connector" aria-hidden="true">
          <span>{{ step.next }}</span>
          <svg fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round">
            <line x1="4" y1="9" x2="98%" y2="9" stroke-dasharray="2 6" />
            <circle cx="4" cy="9" r="2.5" fill="currentColor" />
            <path class="tip" d="m-10 3 7 6-7 6" stroke-linejoin="round" />
          </svg>
        </div>
        <div class="description">
          <strong><span>0{{ i + 1 }}</span>{{ step.name }}</strong>
          <div>{{ step.inputs }}</div>
        </div>
        <dl>
          <div v-for="[part, role] in step.parts" :key="part">
            <dt>{{ part }}</dt>
            <dd>{{ role }}</dd>
          </div>
        </dl>
        <small>{{ step.detail.replaceAll(' · ', '\u00a0· ') }}</small>
      </div>
    </div>
    <details class="example">
      <summary>{{ zh ? '实例 · 四步看懂评审工作台' : 'Example · Inside Review Workbench' }}</summary>
      <div class="walkthrough" v-if="zh">
        <div><b>01 · 准备组件</b>评审技能指导 Agent 记录复现条件，扩展提供检查清单，提示词明确评审目标。</div>
        <div><b>02 · 定义主包</b>主包 <code>review-workbench-kit</code> 用常驻指令要求说明预期行为、可复现的问题和回归测试。</div>
        <div><b>03 · 桌面入口</b>插件随附主包、技能和扩展。选择 <code>/review-plan</code> 填入草稿，补充改动后由你发送。</div>
        <div><b>04 · 会话执行</b>在本机项目中启用评审资源后新建会话。运行 <code>/review-checklist</code> 查看扩展提供的清单。<a href="/plugins/catalog.html#review-workbench">使用说明 →</a></div>
      </div>
      <div class="walkthrough" v-else>
        <div><b>01 · Prepare resources</b>The skill guides reproduction steps, the extension supplies a checklist and the prompt sets the review goal.</div>
        <div><b>02 · Define the package</b>The <code>review-workbench-kit</code> instructions ask for expected behavior, reproducible issues and regression tests.</div>
        <div><b>03 · Desktop entry</b>The plugin bundles a package, skill and extension. Choose <code>/review-plan</code> to fill the draft, add your changes and send it.</div>
        <div><b>04 · In a session</b>Enable the review resources in a local project and start a session. Run <code>/review-checklist</code> for the extension’s checklist. <a href="/en/plugins/catalog.html#review-workbench">Usage guide →</a></div>
      </div>
    </details>
    <figcaption>
      <div class="foundation">
        <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">
          <path d="m2 7 10-5 10 5-10 5z" fill="currentColor" fill-opacity=".14" />
          <path d="m2 12 10 5 10-5M2 17l10 5 10-5" />
        </svg>
        <div>
          <strong>{{ zh ? '共享核心库 · Library-first' : 'Shared core libraries · Library-first' }}</strong>
          <small>{{ zh ? '可嵌入多个宿主，支持离线测试' : 'Embed in multiple hosts and test offline' }}</small>
        </div>
      </div>
      <div class="libraries">
        <div v-for="[lib, cn, en] in libraries" :key="lib">
          <code>{{ lib }}</code>
          <small>{{ zh ? cn : en }}</small>
        </div>
      </div>
    </figcaption>
  </figure>
</template>

<style scoped>
.composition-figure {
  container-type: inline-size;
  margin: 24px auto 28px;
  border-radius: 18px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  overflow: hidden;
  font-size: 14px;
  line-height: 1.5;
  color: var(--vp-c-text-1);
}
.pipeline {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  padding: 26px 2% 20px;
  text-align: center;
}
.stage {
  --accent: var(--vp-c-brand-1);
  --art-size: clamp(126px, 13cqw, 184px);
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
}
.stage:first-child { --accent: #98600e; }
.dark .stage:first-child { --accent: #f5c278; }
.stage:nth-child(3) { --accent: #604bc6; }
.stage:nth-child(4) { --accent: #2167bd; }
.dark .stage:nth-child(3) { --accent: #b5a9ff; }
.dark .stage:nth-child(4) { --accent: #86c4ff; }
.stage img {
  width: var(--art-size);
  height: auto;
  margin: 0 auto 16px;
  background: radial-gradient(ellipse, color-mix(in srgb, var(--accent) 10%, transparent), transparent 70%);
}
.connector {
  position: absolute;
  top: calc(var(--art-size) * .39 - 9px);
  left: calc(50% + var(--art-size) / 2);
  width: calc(100% - var(--art-size));
  font-size: 13px;
  font-weight: 550;
  color: var(--vp-c-text-2);
}
.connector span {
  position: absolute;
  inset: auto 0 100%;
  white-space: nowrap;
}
.connector svg {
  width: 100%;
  height: 18px;
  color: color-mix(in srgb, var(--vp-c-text-2) 64%, transparent);
}
.tip { transform: translateX(100%); }
.composition-figure strong {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 9px;
  font-size: clamp(16px, 1.54cqw, 21px);
  line-height: 1.35;
  font-weight: 700;
  letter-spacing: -.02em;
  margin-bottom: 8px;
}
.description span {
  background: color-mix(in srgb, var(--accent) 10%, transparent);
  color: var(--accent);
  border-radius: 7px;
  padding: 4px 6px;
  font: 650 12px/1.2 var(--vp-font-family-mono);
  letter-spacing: 0;
}
.composition-figure small {
  display: block;
  color: var(--vp-c-text-2);
  font-size: 13px;
  margin-top: 4px;
}
.stage:not(:last-child) small { font-family: var(--vp-font-family-mono); }
.stage dl {
  display: grid;
  grid-template-columns: max-content minmax(0, 1fr);
  width: min(92%, 20em);
  gap: 7px 10px;
  margin: 15px 0 10px;
  padding: 14px 0 0;
  border-top: 1px solid var(--vp-c-divider);
  text-align: left;
  font-size: clamp(13px, 1.15cqw, 14px);
}
.stage dl:lang(zh) { max-width: 17em; }
.stage dl > div { display: contents; }
.stage dt { font-weight: 600; color: var(--accent); }
.stage dd { margin: 0; color: var(--vp-c-text-2); }
.stage > small { margin-top: auto; text-wrap: balance; word-break: keep-all; }
.example { border-top: 1px solid var(--vp-c-divider); }
.example summary {
  text-align: center;
  margin: 0;
  padding: 12px 0;
  color: var(--vp-c-brand-1);
  font-weight: 550;
  cursor: pointer;
}
.example summary:hover { background: var(--vp-c-bg-soft); }
.walkthrough {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  padding: 10px 2% 22px;
  overflow-wrap: anywhere;
  line-height: 1.75;
}
.walkthrough > div { padding-inline: 7%; }
.walkthrough b { display: block; margin-bottom: 4px; }
.walkthrough :is(code, a) { white-space: nowrap; }
.libraries > div { text-align: center; }
.libraries small { font-size: 12px; }

figcaption, .foundation, .libraries {
  display: flex;
  align-items: center;
  gap: 12px;
}
figcaption {
  padding: 19px 4%;
  justify-content: space-between;
  border-top: 1px solid var(--vp-c-divider);
  background: linear-gradient(110deg, var(--vp-c-brand-soft), var(--vp-c-bg-soft));
}
.foundation svg { color: var(--vp-c-brand-1); }
.foundation strong { justify-content: flex-start; font-size: 16px; margin: 0; }
.foundation small { margin-top: 2px; }
.libraries { flex-wrap: wrap; gap: 12px; justify-content: center; }
.libraries code {
  color: var(--vp-c-text-1);
  background: var(--vp-c-bg);
  padding: 4px 8px;
  font-size: 12px;
}
@container (max-width: 990px) {
  figcaption { flex-direction: column; }
  .foundation { text-align: center; text-wrap: balance; }
  .foundation strong { justify-content: center; }
  .foundation svg { display: none; }
}
@container (min-width: 880px) and (max-width: 1179px) {
  .stage dl { font-size: 12px; gap: 6px 8px; width: calc(100% - 18px); }
  .stage > small { font-size: 12px; margin-inline: 8px; }
  .connector { font-size: 11px; }
}
@container (min-width: 880px) and (max-width: 1000px) {
  .stage { --art-size: 124px; font-size: 13px; }
  .description strong { font-size: 15px; gap: 5px; }
}
@container (max-width: 879px) {
  .pipeline { grid-template-columns: 1fr; padding: 12px 5%; text-align: left; }
  .stage {
    display: grid;
    grid-template-columns: var(--art-size) minmax(0, 1fr);
    column-gap: 4cqw;
    padding: 18px 0;
    --art-size: clamp(72px, 25cqw, 138px);
  }
  .stage img { margin: 0; grid-row: 1 / 3; }
  .stage dl { grid-column: 1 / -1; grid-row: 3; margin: 10px auto 0; width: min(100%, 20em); padding: 0; border: none; gap: 4px 12px; }
  .description { align-self: end; text-wrap: balance; font-size: 13px; }
  .stage > small { align-self: start; margin-top: 3px; font-size: 12px; }
  .walkthrough { grid-template-columns: 1fr; gap: 14px; padding: 6px 5% 20px; }
  .walkthrough > div { padding: 0; }
  .example summary { padding-inline: 10px; font-size: 13px; }
  .stage:not(:last-child) { border-bottom: 1px solid var(--vp-c-divider); }
  .connector { display: none; }
  .description strong { justify-content: flex-start; gap: 6px; margin-bottom: 5px; }
}
@container (min-width: 560px) and (max-width: 879px) {
  .stage { grid-template-columns: 16cqw minmax(0, 1fr) 40cqw; column-gap: 2cqw; --art-size: 16cqw; }
  .stage dl { grid-column: 3; grid-row: 1 / 3; margin: 0; font-size: 12px; }
  .stage > small { grid-column: 2; grid-row: 2; }
  .walkthrough { grid-template-columns: 1fr 1fr; gap: 18px; }
}
@container (max-width: 420px) {
  .description strong { font-size: 15px; }
  .description span { padding: 3px 4px; font-size: 11px; }
  .libraries { column-gap: 6px; max-width: 260px; }
  .libraries code { font-size: 11px; padding: 3px 5px; }
}
</style>
