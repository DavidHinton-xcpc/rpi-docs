<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import WorkrPiGallery from './WorkrPiGallery.vue'

const { lang } = useData()
const en = computed(() => lang.value.startsWith('en'))
const base = computed(() => en.value ? '/en/workrpi' : '/workrpi')
</script>

<template>
  <section id="workrpi-desktop" aria-labelledby="workrpi-title">
    <h2 id="workrpi-title">{{ en ? 'WorkrPi desktop and connected devices' : 'WorkrPi 桌面工作台与多设备联机' }}</h2>
    <div class="showcase">
      <WorkrPiGallery />
      <div class="guide">
        <div class="platforms">macOS · Windows · Linux</div>
        <template v-if="en">
          <h3>Keep working in the same session</h3>
          <p>Open a project on your computer, talk to the Agent and review file changes. The node that owns the project runs the tasks and saves the history. Keep that node online to continue from another device.</p>
          <p><strong>On the host</strong> open Settings → Collaboration. Enable local collaboration, set up <code>rpi-node</code> and restart as prompted. Turn on “Allow WorkrPi Connections”.</p>
          <p><strong>On another computer</strong> choose “Connect to Another Computer”. Enter the address or enable LAN discovery on the host to find it nearby. Across networks, use a <a :href="`${base}/desktop/collaboration.html#invite`">device invitation</a>.</p>
          <p><strong>On your phone</strong> scan the host’s one-time QR code with WorkrPi. Verify the computer and open the same session. The code expires in two minutes.</p>
        </template>
        <template v-else>
          <h3>换台设备，继续同一段对话</h3>
          <p>在桌面添加项目、与 Agent 对话、查看 Git 改动。任务和会话都由项目所在的节点管理，联机时请保持它在线。</p>
          <p><strong>项目所在电脑</strong>　打开「设置 → 工作协同」，启用本机协同，按提示准备 <code>rpi-node</code> 并重启，再开启「允许 WorkrPi 连接」。</p>
          <p><strong>另一台电脑</strong>　选择「连接另一台电脑」，输入地址，或在目标电脑开启「局域网发现」后查找附近节点。跨网可用<a :href="`${base}/desktop/collaboration.html#invite`">设备邀请</a>。</p>
          <p><strong>手机</strong>　在电脑上点「显示本机二维码」，用 WorkrPi 扫码，核对电脑信息并登录，再打开原会话。二维码两分钟内有效，只能用一次。</p>
        </template>
        <div class="links">
          <a :href="`${base}/getting-started.html`">{{ en ? 'Install WorkrPi' : '安装 WorkrPi' }}</a>
          <a :href="`${base}/desktop/collaboration.html`">{{ en ? 'Connection guide' : '联机指南' }} →</a>
          <a :href="`${base}/mobile.html`">{{ en ? 'Mobile' : '移动端' }} →</a>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
section {
  container-type: inline-size;
  scroll-margin-top: calc(var(--vp-nav-height) + 20px);
  margin: 32px auto 40px;
  font-size: 15px;
  line-height: 1.65;
  overflow-wrap: anywhere;
}
:global(.VPHome > #workrpi-desktop) {
  width: calc(100% - 48px);
  max-width: var(--docs-home-width, 1152px);
}
@media (min-width: 640px) { :global(.VPHome > #workrpi-desktop) { width: calc(100% - 96px); } }
@media (min-width: 960px) { :global(.VPHome > #workrpi-desktop) { width: calc(100% - 128px); } }
section h2 { font-size: clamp(21px, 2vw, 26px); line-height: 1.35; font-weight: 700; letter-spacing: -.02em; margin: 0 0 18px; padding: 0; border: none; }
.showcase { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); align-items: center; gap: 4%; }
.platforms { color: var(--vp-c-brand-1); font-size: 13px; font-weight: 650; }
.guide h3 { margin: 6px 0 0; font-size: clamp(19px, 1.9cqw, 23px); line-height: 1.35; font-weight: 650; letter-spacing: -.02em; }
.guide p { color: var(--vp-c-text-2); margin: 12px 0; line-height: inherit; font-size: inherit; }
.guide strong { color: var(--vp-c-text-1); }
.guide code { font-size: .9em; color: var(--vp-c-text-1); }
.guide a { color: var(--vp-c-brand-1); font-weight: 550; text-decoration: none; }
.guide a:hover, .guide p a { text-decoration: underline; text-underline-offset: 3px; }
.links { display: flex; align-items: center; flex-wrap: wrap; gap: 12px 20px; font-size: 14px; margin-top: 20px; }
.links a:first-child { background: var(--vp-c-brand-1); color: var(--vp-c-bg); border-radius: 8px; padding: 7px 14px; }
@container (max-width: 960px) {
  .showcase { grid-template-columns: minmax(0, 1fr); gap: 22px; }
}
@container (max-width: 520px) {
  .links { gap: 10px 14px; }
  .links a:first-child { padding: 6px 10px; }
}
</style>
