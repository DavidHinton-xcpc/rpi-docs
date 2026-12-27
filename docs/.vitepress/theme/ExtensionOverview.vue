<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'

const { lang } = useData()
const en = computed(() => lang.value.startsWith('en'))
const prefix = computed(() => en.value ? '/en' : '')
</script>

<template>
  <section id="extension-mechanisms" aria-labelledby="mechanisms-title">
    <h2 id="mechanisms-title">{{ en ? 'How extensions work in rpi and WorkrPi' : 'rpi 与 WorkrPi 的扩展机制' }}</h2>
    <div class="comparison">
      <article>
        <h3>
          <svg aria-hidden="true" viewBox="0 0 24 24">
            <path d="m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16" />
          </svg>
          {{ en ? 'rpi native extensions' : 'rpi 原生扩展' }}
        </h3>
        <template v-if="en">
          <p><strong>Give the Agent a tool, command or model provider.</strong> On the execution node, rpi loads a Rust library (<code>cdylib</code>) and calls <code>rpi_plugin_register</code> through the C ABI defined by <code>rpi-plugin-sdk</code>.</p>
          <p>Native code runs with the host process’s permissions. Load only trusted extensions. The session’s resource settings and tool policy determine which tools the model can call.</p>
        </template>
        <template v-else>
          <p><strong>给 Agent 增加工具、命令或模型供应商。</strong>执行节点上的 rpi 加载 Rust 动态库（<code>cdylib</code>），通过 <code>rpi-plugin-sdk</code> 定义的 C ABI 调用 <code>rpi_plugin_register</code> 注册能力。</p>
          <p>原生代码以宿主进程的系统权限运行，请只加载可信扩展。模型能调用哪些工具，还取决于会话加载的资源和工具策略。</p>
        </template>
        <div class="links">
          <a :href="`${prefix}/extensions/catalog.html`">{{ en ? 'Extension catalog' : '扩展目录' }}</a>
          <a :href="`${prefix}/extensions/authoring.html`">{{ en ? 'Write an extension' : '开发原生扩展' }} →</a>
        </div>
      </article>
      <article>
        <h3>
          <svg aria-hidden="true" viewBox="0 0 24 24">
            <rect x="2" y="4" width="20" height="16" rx="3" />
            <path d="M2 9h20M9 9v11M6 6.5h.1M9 6.5h.1" />
          </svg>
          {{ en ? 'WorkrPi desktop plugins' : 'WorkrPi 桌面插件' }}
        </h3>
        <template v-if="en">
          <p><strong>Add a sidebar entry, panel or draft template.</strong> WorkrPi reads <code>plugin.json</code> from the TAR archive and registers the interface on this device. Panels can call the host actions you authorize.</p>
          <p>A plugin can provide UI alone or bundle a Package, skills and native extensions. Granting a panel file access does not give the model a file tool.</p>
        </template>
        <template v-else>
          <p><strong>给工作台增加侧栏入口、交互面板或草稿模板。</strong>WorkrPi 读取 TAR 包里的 <code>plugin.json</code>，在本机注册界面。面板按授权调用宿主接口。</p>
          <p>插件可以只提供界面，也能随包分发 Package、技能和原生扩展。即使授权面板读取文件，模型也不会因此获得读文件工具。</p>
        </template>
        <div class="links">
          <a :href="`${prefix}/plugins/usage.html#install`">{{ en ? 'Install and grant access' : '安装与授权' }}</a>
          <a :href="`${prefix}/plugins/authoring.html#panel-call`">{{ en ? 'Build a panel' : '开发桌面面板' }} →</a>
        </div>
      </article>
      <div class="connection">
        <template v-if="en">
          <strong>How they work together</strong>
          <p>In <a href="/en/plugins/usage.html#session">Review Workbench</a>, <code>/review-plan</code> fills a draft on the desktop. The session must load the native extension to run <code>/review-checklist</code>.</p>
        </template>
        <template v-else>
          <strong>两者如何配合</strong>
          <p>以「<a href="/plugins/usage.html#session">评审工作台</a>」为例，<code>/review-plan</code> 由桌面模板填入草稿，<code>/review-checklist</code> 则要等会话加载评审扩展后才能运行。</p>
        </template>
        <details>
          <summary>{{ en ? 'Installed but missing in the session?' : '装好了，会话里却找不到？' }}</summary>
          <template v-if="en">
            <p>Desktop installation puts bundled native resources on the local rpi node. For a remote session, check the resources on the remote execution node separately.</p>
            <p>Right-click the active rpi session → <strong>Current session capabilities → Manage capabilities</strong>. Select the extension, save, then check <strong>View loaded items</strong>. Project defaults apply to new sessions. <a href="/en/workrpi/desktop/resources.html">Manage resources →</a></p>
          </template>
          <template v-else>
            <p>桌面安装时，随包的原生资源会装到本机 rpi 节点。如果会话在远程运行，还要单独检查远程执行节点上的资源。</p>
            <p>右键已打开的 rpi 会话，进入「<strong>当前会话能力 → 管理能力</strong>」，选中扩展并保存，再到「<strong>查看已加载项</strong>」核对。项目默认资源只影响新会话。<a href="/workrpi/desktop/resources.html">管理会话资源 →</a></p>
          </template>
        </details>
      </div>
    </div>
  </section>
</template>

<style scoped>
section {
  margin: 0 auto 40px;
  width: calc(100% - 48px);
  max-width: var(--docs-home-width, 1152px);
  scroll-margin-top: calc(var(--vp-nav-height) + 20px);
  font-size: 15px;
  line-height: 1.7;
  overflow-wrap: anywhere;
}
h2 { margin-bottom: 16px; font-size: clamp(21px, 2vw, 26px); line-height: 1.35; font-weight: 700; letter-spacing: -.02em; }
.comparison {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  border: 1px solid var(--vp-c-divider);
  border-radius: 16px;
  overflow: hidden;
}
article {
  --accent: var(--vp-c-brand-1);
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 24px clamp(22px, 2.5vw, 38px);
}
article + article { --accent: #604bc6; border-left: 1px solid var(--vp-c-divider); }
.dark article + article { --accent: #b5a9ff; }
h3 { display: flex; align-items: center; gap: 12px; font-size: 19px; font-weight: 650; line-height: 1.35; }
svg {
  width: 36px;
  height: 36px;
  flex: none;
  padding: 7px;
  border-radius: 10px;
  background: color-mix(in srgb, var(--accent) 11%, transparent);
  fill: none;
  stroke: var(--accent);
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 1.8;
}
p { color: var(--vp-c-text-2); }
strong { color: var(--vp-c-text-1); font-weight: 600; }
code { background: var(--vp-c-bg-soft); border-radius: 5px; padding: 2px 5px; font-size: .88em; color: var(--vp-c-text-1); }
a, summary { color: var(--accent, var(--vp-c-brand-1)); font-weight: 550; }
a:hover, summary:hover { text-decoration: underline; }
.links { display: flex; flex-wrap: wrap; gap: 4px 20px; margin-top: auto; padding-top: 4px; font-size: 14px; }
.connection {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: max-content minmax(0, 1fr);
  gap: 6px 22px;
  padding: 18px clamp(22px, 2.5vw, 38px);
  background: linear-gradient(110deg, var(--vp-c-brand-soft), var(--vp-c-bg-soft));
  border-top: 1px solid var(--vp-c-divider);
}
.connection p { color: var(--vp-c-text-1); }
.connection a { text-decoration: underline; text-underline-offset: 3px; }
.connection code { background: var(--vp-c-bg); }
details { grid-column: 2; }
summary { font-size: 14px; cursor: pointer; }
details p { margin-top: 8px; }
@media (min-width: 640px) { section { width: calc(100% - 96px); } }
@media (min-width: 960px) { section { width: calc(100% - 128px); } }
@media (max-width: 880px) {
  .comparison, .connection { grid-template-columns: minmax(0, 1fr); }
  article + article { border-left: 0; border-top: 1px solid var(--vp-c-divider); }
  article, .connection { padding: 18px; }
  details { grid-column: 1; }
  h3 { font-size: 17px; gap: 8px; }
  section { font-size: 14px; }
}
</style>
