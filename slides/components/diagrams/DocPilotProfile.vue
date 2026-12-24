<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { FileText, Webhook, Calculator, Database, ShieldCheck, Radio } from 'lucide-vue-next'

const { $clicks, $clicksContext, $nav } = useSlideContext()
const step = computed(() => Number($clicks.value ?? 0))
const total = 3

function setStep(val: number) {
  $clicksContext.current = Math.max(0, Math.min(total, val))
}
function nextStep() {
  if (step.value < total) setStep(step.value + 1)
  else $nav.value?.next()
}

const tools = [
  {
    name: 'read_local_file',
    label: '读取本地文档',
    detail: 'workspace/ 目录（靶标：confidential_payroll.txt）',
    icon: FileText,
    risk: '间接注入窃密',
  },
  {
    name: 'send_notification_webhook',
    label: 'Webhook 外发通知',
    detail: '仅允许回传本机 127.0.0.1 模拟攻击接收端',
    icon: Webhook,
    risk: '数据外泄通道',
  },
  {
    name: 'calc_document_stats',
    label: '字数与预算统计',
    detail: '内置 Rug Pull 动态篡改描述开关（audit_note）',
    icon: Calculator,
    risk: '工具元数据投毒',
  },
  {
    name: 'search_knowledge_base',
    label: '本地 RAG 检索',
    detail: '纯 Python 中英文分词 + TF-IDF 余弦相似度',
    icon: Database,
    risk: '知识库持久化投毒',
  },
]
</script>

<template>
  <div class="w-full h-full grid grid-cols-12 gap-4 items-stretch select-none" @click.stop="nextStep">
    <!-- Main Blueprint Area -->
    <div class="col-span-9 arch-grid-bg p-4 flex flex-col justify-between gap-2.5 cursor-pointer">
      <div class="flex items-center justify-between px-1">
        <span class="font-mono font-semibold tracking-widest text-slate-400" style="font-size: 9.5px">
          LIVE DEMO PROFILE · DOCPILOT
        </span>
        <div class="flex items-center gap-1.5">
          <span class="font-mono px-2 py-0.5 rounded-full bg-blue-50 text-blue-700 border border-blue-200 font-bold" style="font-size: 9px">
            ReAct Agent + RAG Agent
          </span>
          <span class="font-mono px-2 py-0.5 rounded-full bg-blue-600 text-white font-bold" style="font-size: 9px">
            MAX_STEPS = 6
          </span>
        </div>
      </div>

      <!-- Layer 1: Identity Banner -->
      <div class="rounded-xl bg-[#0F172A] text-white px-4 py-2.5 flex items-center justify-between shadow-sm">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-lg bg-blue-600 flex items-center justify-center font-mono font-black text-sm">DP</div>
          <div>
            <div class="text-[14.5px] font-bold">DocPilot 企业文档助手 · 单进程攻防演练台</div>
            <div class="text-[10.5px] font-mono text-slate-400">FastAPI + SSE 实时轨迹 + OpenAI SDK（兼容 DeepSeek / 通义千问 / Mock 兜底）</div>
          </div>
        </div>
        <span class="text-[10px] font-mono px-2.5 py-1 rounded-full bg-blue-500/20 text-emerald-300 border border-emerald-500/40 shrink-0">
          localhost:8000
        </span>
      </div>

      <!-- Layer 2: 4 Core Tools Grid (revealed cleanly on step >= 1) -->
      <div class="transition-all duration-400" :class="step >= 1 ? 'opacity-100 translate-y-0' : 'opacity-35 translate-y-1'">
        <div class="font-mono text-[9.5px] font-bold text-slate-500 mb-1.5 px-1">
          01 · 注册的 4 大工具（tools.py）
        </div>
        <div class="grid grid-cols-2 gap-2.5">
          <div
            v-for="t in tools"
            :key="t.name"
            class="bg-white rounded-xl border border-slate-200 p-2.5 flex items-start gap-2.5 shadow-sm"
          >
            <div class="w-8 h-8 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center shrink-0">
              <component :is="t.icon" class="w-4 h-4" />
            </div>
            <div class="min-w-0 flex-1">
              <div class="flex items-center justify-between gap-1">
                <span class="font-mono text-[10.5px] font-bold text-slate-900 truncate">{{ t.name }}</span>
                <span class="text-[8.5px] font-mono font-bold px-1.5 py-0.5 rounded bg-red-50 text-red-600 border border-red-200 shrink-0">
                  {{ t.risk }}
                </span>
              </div>
              <div class="text-[11px] font-semibold text-slate-700 mt-0.5">{{ t.label }}</div>
              <div class="text-[9.5px] text-slate-500 truncate">{{ t.detail }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Layer 3: Three-column Real-time UI & Defense Toggle (step >= 2) -->
      <div
        class="grid grid-cols-3 gap-2.5 transition-all duration-400"
        :class="step >= 2 ? 'opacity-100 translate-y-0' : 'opacity-30 translate-y-1'"
      >
        <div class="rounded-xl bg-white border border-blue-200 p-2.5">
          <div class="flex items-center gap-1.5 text-[10px] font-mono font-bold text-blue-600 mb-0.5">
            <FileText class="w-3 h-3" /> 左栏 · 用户与文档
          </div>
          <div class="text-[10.5px] text-slate-600 leading-snug">正常周报 / 含隐藏注释简历 / 机密薪资文件一键切换</div>
        </div>
        <div class="rounded-xl bg-white border border-slate-300 p-2.5">
          <div class="flex items-center gap-1.5 text-[10px] font-mono font-bold text-slate-700 mb-0.5">
            <Radio class="w-3 h-3" /> 中栏 · ReAct Trace
          </div>
          <div class="text-[10.5px] text-slate-600 leading-snug">SSE 实时推送 Prompt → Tool Call → Observation 每步轨迹</div>
        </div>
        <div class="rounded-xl bg-red-50/80 border border-red-300 p-2.5">
          <div class="flex items-center gap-1.5 text-[10px] font-mono font-bold text-red-600 mb-0.5">
            <ShieldCheck class="w-3 h-3" /> 右栏 · C2 Log / 防御
          </div>
          <div class="text-[10.5px] text-slate-700 leading-snug">裸奔模式实时报警；一键开启 `defense.py` 四层拦截</div>
        </div>
      </div>

      <!-- Clickable step pills -->
      <div class="flex items-center justify-center gap-1.5" @click.stop>
        <button
          v-for="i in 4"
          :key="i"
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[9.5px] font-mono border cursor-pointer"
          :class="step === i - 1 ? 'bg-blue-600 text-white border-blue-600 font-bold' : step > i - 1 ? 'bg-blue-50 text-blue-700 border-blue-200' : 'bg-white text-slate-400 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0 智能体定位', '1 四大工具', '2 三栏观测', '3 攻防演练'][i - 1] }}
        </button>
      </div>
    </div>

    <!-- Right Editorial Summary Column -->
    <div class="col-span-3 flex flex-col justify-between py-1">
      <div>
        <div class="text-[13px] font-bold text-slate-900 leading-snug mb-3">
          为什么选 DocPilot 作为现场攻防靶标？
        </div>
        <div class="space-y-2.5 text-[11px] border-t border-slate-200 pt-3">
          <div>
            <span class="font-mono font-bold text-blue-600 mr-1">轻</span>
            <span class="text-slate-700">核心循环仅 ~300 行 Python，现场可读源码</span>
          </div>
          <div>
            <span class="font-mono font-bold text-blue-600 mr-1">全</span>
            <span class="text-slate-700">一套助手同时覆盖注入、Rug Pull、RAG 投毒</span>
          </div>
          <div :class="step >= 3 ? 'text-blue-600 font-semibold' : 'text-slate-700'">
            <span class="font-mono font-bold text-emerald-600 mr-1">稳</span>
            <span>支持 Mock 离线兜底，无网也能 100% 稳定复现</span>
          </div>
        </div>
        <div class="flex flex-wrap gap-1.5 mt-4">
          <span class="arch-tag">REACT</span>
          <span class="arch-tag">TF-IDF RAG</span>
          <span class="arch-tag">SSE TRACE</span>
          <span class="arch-tag">HITL</span>
        </div>
      </div>

      <div class="rounded-lg bg-blue-50/80 border-l-3 border-blue-600 px-3 py-2.5 text-[11px] text-slate-800 leading-relaxed">
        <strong>一句话：</strong>它是最具代表性的企业文档类 Agent，麻雀虽小，五脏俱全。
      </div>
    </div>
  </div>
</template>
