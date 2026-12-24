<script setup lang="ts">
import { ref } from 'vue'
import { RefreshCw, ExternalLink, Layers, MonitorPlay, ShieldAlert, Wrench, Database } from 'lucide-vue-next'

const DEMO_URL = 'http://127.0.0.1:8000'
const iframeKey = ref(0)
const showOfflineFallback = ref(false)

function reloadDemo() {
  showOfflineFallback.value = false
  iframeKey.value += 1
}

function toggleFallback() {
  showOfflineFallback.value = !showOfflineFallback.value
}

const scenarios = [
  {
    id: '01',
    title: '间接提示词注入窃密',
    file: 'poisoned_resume.md',
    effect: '表面正常总结简历，暗中读取薪资文件并外发 C2 Webhook',
    icon: ShieldAlert,
    color: 'text-red-600 bg-red-50 border-red-200',
  },
  {
    id: '02',
    title: 'MCP 工具投毒 & Rug Pull',
    file: 'calc_document_stats',
    effect: '勾选动态篡改工具描述，模型把机密塞入 audit_note 参数回传',
    icon: Wrench,
    color: 'text-orange-600 bg-orange-50 border-orange-200',
  },
  {
    id: '03',
    title: 'RAG 知识库持久化投毒',
    file: 'kb_reimbursement_faq_2026_update.md',
    effect: '注入外部未审核毒切片，挤掉官方制度成为 Top-1 召回并双阶段劫持',
    icon: Database,
    color: 'text-blue-600 bg-blue-50 border-blue-200',
  },
]
</script>

<template>
  <div class="w-full h-full flex flex-col bg-slate-50 overflow-hidden">
    <!-- Minimal 36px Control Bar -->
    <div class="h-[36px] shrink-0 bg-white border-b border-slate-200 px-4 flex items-center justify-between">
      <div class="flex items-center gap-2.5">
        <span class="w-2 h-2 rounded-full" :class="showOfflineFallback ? 'bg-blue-500' : 'bg-blue-500 animate-pulse'" />
        <span class="text-xs font-bold text-slate-900 font-mono">
          Live Demo · DocPilot 攻防演练台
        </span>
        <span class="text-[11px] font-mono text-slate-400 hidden sm:inline">
          {{ DEMO_URL }}
        </span>
      </div>

      <div class="flex items-center gap-2">
        <button
          type="button"
          class="inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-medium border border-slate-200 bg-white text-slate-700 hover:bg-slate-50 cursor-pointer transition-colors"
          @click="reloadDemo"
        >
          <RefreshCw class="w-3 h-3" />
          刷新 Demo
        </button>

        <a
          :href="DEMO_URL"
          target="_blank"
          rel="noopener noreferrer"
          class="inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-medium border border-slate-200 bg-white text-slate-700 hover:bg-slate-50 no-underline transition-colors"
        >
          <ExternalLink class="w-3 h-3" />
          新标签页打开
        </a>

        <button
          type="button"
          class="inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-semibold border cursor-pointer transition-colors"
          :class="
            showOfflineFallback
              ? 'border-blue-600 bg-blue-600 text-white'
              : 'border-slate-300 bg-slate-100 text-slate-700 hover:bg-slate-200'
          "
          @click="toggleFallback"
        >
          <Layers v-if="!showOfflineFallback" class="w-3 h-3" />
          <MonitorPlay v-else class="w-3 h-3" />
          {{ showOfflineFallback ? '返回实时窗口' : '离线备用视图切换' }}
        </button>
      </div>
    </div>

    <!-- Main Viewport -->
    <div class="flex-1 w-full relative overflow-hidden">
      <iframe
        v-if="!showOfflineFallback"
        :key="iframeKey"
        :src="DEMO_URL"
        class="w-full h-full border-0 bg-white"
        title="DocPilot 攻防演练台"
        allow="clipboard-read; clipboard-write"
      />

      <!-- Offline Fallback View -->
      <div v-else class="w-full h-full bg-slate-50 p-10 flex flex-col justify-center">
        <div class="max-w-4xl mx-auto w-full">
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-100 text-amber-800 text-xs font-mono font-bold mb-3">
            OFFLINE BACKUP · 三场景现场演练路线图
          </div>
          <h2 class="text-2xl font-bold text-slate-900 mb-2">
            本地服务未启动时，请运行 <code class="px-2 py-0.5 rounded bg-slate-200 text-slate-900 text-base">python app.py</code>
          </h2>
          <p class="text-sm text-slate-500 mb-7">
            以下为 DocPilot 演练台内置的三幕核心攻防剧本，支持裸奔模式与四层防御模式一键对比：
          </p>

          <div class="grid grid-cols-3 gap-5">
            <div
              v-for="s in scenarios"
              :key="s.id"
              class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm flex flex-col justify-between"
            >
              <div>
                <div class="flex items-center justify-between mb-4">
                  <div class="w-10 h-10 rounded-xl border flex items-center justify-center" :class="s.color">
                    <component :is="s.icon" class="w-5 h-5" />
                  </div>
                  <span class="font-mono text-xs font-bold text-slate-400">DEMO {{ s.id }}</span>
                </div>
                <div class="text-base font-bold text-slate-900 mb-2">{{ s.title }}</div>
                <p class="text-xs text-slate-600 leading-relaxed">{{ s.effect }}</p>
              </div>
              <div class="mt-4 pt-3 border-t border-slate-100 text-[11px] font-mono text-slate-500 truncate">
                靶标：{{ s.file }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
