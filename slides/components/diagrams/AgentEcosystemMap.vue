<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const { $clicks, $clicksContext, $nav } = useSlideContext()
const step = computed(() => Number($clicks.value ?? 0))
const total = 6

function setStep(val: number) {
  $clicksContext.current = Math.max(0, Math.min(total, val))
}
function nextStep() {
  if (step.value < total) setStep(step.value + 1)
  else $nav.value?.next()
}

// Left: 6 classic architectural paradigms (aligned 100% with the right 24-type taxonomy)
const featured = [
  { id: 1, name: 'ReAct Agent', desc: '推理 → 行动 → 观察循环', tools: 'LangChain · OpenAI Agents', tag: '推理' },
  { id: 2, name: 'RAG Agent', desc: '向量检索增强私有知识回答', tools: 'LlamaIndex · Dify', tag: '知识' },
  { id: 3, name: 'DAG Workflow', desc: '有向无环图确定性流程编排', tools: 'n8n · Coze · LangFlow', tag: '编排' },
  { id: 4, name: 'Plan-and-Execute', desc: '先拆解全局计划再分步执行', tools: 'LangGraph · Google ADK', tag: '推理' },
  { id: 5, name: 'Multi-Agent', desc: '多角色分工、监督与协作', tools: 'CrewAI · AutoGen', tag: '协作' },
  { id: 6, name: 'GUI / Computer-Use', desc: '屏幕感知与键鼠/浏览器接管', tools: 'Operator · OpenManus', tag: '执行' },
]

// Right: Full 24 architectural paradigms (4 crisp groups × 6 items)
const groups = [
  {
    title: '推理范式 · 6',
    dot: 'bg-blue-600',
    items: ['ReAct', 'Plan-and-Execute', 'Reflection', 'ReWOO', 'LLMCompiler', 'LATS'],
  },
  {
    title: '编排范式 · 6',
    dot: 'bg-slate-800',
    items: ['DAG Workflow', 'Router', 'State Graph', 'Sequential', 'Parallel', 'Event-Driven'],
  },
  {
    title: '知识与工具 · 6',
    dot: 'bg-emerald-600',
    items: ['RAG', 'Agentic RAG', 'GraphRAG', 'Corrective RAG', 'Memory', 'Tool-Use'],
  },
  {
    title: '协作与执行 · 6',
    dot: 'bg-red-600',
    items: ['Multi-Agent', 'Supervisor', 'Debate', 'CodeAct', 'GUI / Browser', 'HITL'],
  },
]
</script>

<template>
  <div
    class="w-full grid grid-cols-12 gap-4 items-stretch select-none overflow-hidden"
    style="height: 364px;"
    @click.stop="nextStep"
  >
    <!-- Left Column: 6 Core Architecture Paradigms -->
    <div class="col-span-6 arch-grid-bg p-3 flex flex-col justify-between overflow-hidden cursor-pointer">
      <div class="flex items-center justify-between px-1 mb-1 shrink-0">
        <span class="font-mono font-semibold tracking-wider text-slate-400" style="font-size: 9px">
          CORE PARADIGMS · 精选重点
        </span>
        <span class="font-mono text-blue-600 font-semibold" style="font-size: 9px">
          Step {{ Math.min(step, 6) }}/6
        </span>
      </div>

      <div class="flex-1 flex flex-col justify-between gap-1.5 min-h-0">
        <div
          v-for="(item, idx) in featured"
          :key="item.id"
          class="flex items-center justify-between gap-2.5 px-3 rounded-lg border transition-all duration-300"
          style="height: 46px;"
          :class="
            step === idx + 1
              ? 'bg-blue-50 border-blue-500 shadow-sm opacity-100'
              : step > idx + 1
                ? 'bg-white border-slate-200 opacity-100'
                : 'bg-white/60 border-slate-200/70 opacity-50'
          "
          @click.stop="setStep(idx + 1)"
        >
          <div class="flex items-center gap-2.5 min-w-0">
            <span
              class="w-5 h-5 rounded font-mono font-bold flex items-center justify-center shrink-0"
              style="font-size: 10px"
              :class="step >= idx + 1 ? 'bg-blue-600 text-white' : 'bg-slate-200 text-slate-500'"
            >
              {{ item.id }}
            </span>
            <div class="min-w-0">
              <div class="flex items-center gap-1.5 leading-none truncate">
                <span class="font-bold text-slate-900" style="font-size: 11.5px">{{ item.name }}</span>
                <span class="text-slate-400 truncate" style="font-size: 9.5px">· {{ item.desc }}</span>
              </div>
              <div class="font-mono text-slate-500 leading-none mt-1 truncate" style="font-size: 9px">
                {{ item.tools }}
              </div>
            </div>
          </div>

          <span
            class="px-1.5 py-0.5 rounded bg-slate-100 text-slate-600 border border-slate-200 font-mono shrink-0"
            style="font-size: 8.5px"
          >
            {{ item.tag }}
          </span>
        </div>
      </div>
    </div>

    <!-- Right Column: Complete 24 Architecture Paradigms Grid (Zero overflow) -->
    <div class="col-span-6 bg-white rounded-xl border border-slate-200 p-3 flex flex-col justify-between shadow-sm overflow-hidden">
      <div class="flex items-center justify-between border-b border-slate-100 pb-1.5 shrink-0">
        <span class="font-bold text-slate-900" style="font-size: 12.5px">Agent 架构范式全景</span>
        <span class="px-2 py-0.5 rounded bg-slate-900 text-white font-mono font-bold" style="font-size: 8.5px">
          共 24 种
        </span>
      </div>

      <div class="flex-1 flex flex-col justify-evenly py-1 min-h-0">
        <div v-for="g in groups" :key="g.title">
          <div class="flex items-center gap-1.5 mb-1">
            <span class="w-1.5 h-1.5 rounded-full shrink-0" :class="g.dot"></span>
            <span class="font-mono font-bold text-slate-600 leading-none" style="font-size: 9px">{{ g.title }}</span>
          </div>
          <div class="grid grid-cols-3 gap-1">
            <div
              v-for="name in g.items"
              :key="name"
              class="px-1.5 py-[3px] rounded border border-slate-200 bg-slate-50 text-slate-800 font-mono text-center truncate leading-tight"
              style="font-size: 9px"
            >
              {{ name }}
            </div>
          </div>
        </div>
      </div>

      <div class="pt-1.5 border-t border-slate-100 font-mono text-slate-400 text-center shrink-0 leading-none" style="font-size: 8.5px">
        实际生产系统通常是多种范式组合（如 ReAct + RAG + HITL）
      </div>
    </div>
  </div>
</template>
