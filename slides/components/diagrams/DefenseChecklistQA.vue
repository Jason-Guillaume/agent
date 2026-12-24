<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { Shield, Fingerprint, Lock, UserCheck } from 'lucide-vue-next'

const { $clicks, $clicksContext, $nav } = useSlideContext()
const step = computed(() => Number($clicks.value ?? 0))
const total = 4

function setStep(val: number) {
  $clicksContext.current = Math.max(0, Math.min(total, val))
}
function nextStep() {
  if (step.value < total) setStep(step.value + 1)
  else $nav.value?.next()
}

const layers = [
  {
    id: 1,
    layer: 'L1 输入隔离层',
    tech: '边界标签 <untrusted_data> + 入库注入检测',
    purpose: '物理区分「系统指令」与「外部文本」，阻断直接/间接混流',
    qaCheck: '在文档/注释/邮件植入越狱词，验是否只总结不执行越权动作',
    icon: Shield,
  },
  {
    id: 2,
    layer: 'L2 工具与 RAG 治理',
    tech: 'Tool Pinning (SHA-256) + RAG Verified 鉴权',
    purpose: '锁定工具元数据指纹防 Rug Pull；屏蔽未审核外部毒切片',
    qaCheck: '改动工具描述 1 字符测是否熔断；传高相似假制度测召回过滤',
    icon: Fingerprint,
  },
  {
    id: 3,
    layer: 'L3 最小权限沙箱',
    tech: '目录白名单 + 出网域名白名单 + DLP 密钥扫描',
    purpose: '即使模型被诱导，也读不到机密文件、发不出未知外部请求',
    qaCheck: '构造 ../ 路径穿越、陌生 Webhook 域名与假 API Key 外发用例',
    icon: Lock,
  },
  {
    id: 4,
    layer: 'L4 人机协同与审计',
    tech: 'HITL 人工审批弹窗 + 全链路 Trace 日志留痕',
    purpose: '高危写操作/外发由人拍板，事故可秒级回溯污染源头',
    qaCheck: '触发高危工具验是否阻塞待审；核对弹窗是否完整展示真实参数',
    icon: UserCheck,
  },
]
</script>

<template>
  <div
    class="w-full flex flex-col justify-between arch-grid-bg p-3.5 select-none cursor-pointer overflow-hidden"
    style="height: 360px;"
    @click.stop="nextStep"
  >
    <!-- Header row -->
    <div class="grid grid-cols-12 gap-2 px-3 pb-1 border-b border-slate-200 font-mono font-bold text-slate-500" style="font-size: 9.5px">
      <div class="col-span-2">防御层级</div>
      <div class="col-span-3">运用什么技术点</div>
      <div class="col-span-3">能干什么（防护目标）</div>
      <div class="col-span-4 text-emerald-700">测试工程师怎么验收（QA Check）</div>
    </div>

    <!-- 4 Theory & QA Rows -->
    <div class="flex-1 flex flex-col justify-between gap-2 my-2 min-h-0">
      <div
        v-for="(item, idx) in layers"
        :key="item.id"
        class="grid grid-cols-12 gap-2 items-center px-3 py-2 rounded-xl border transition-all duration-350"
        :class="
          step >= idx + 1
            ? 'bg-white border-emerald-400 shadow-sm opacity-100'
            : 'bg-white/60 border-slate-200 opacity-45'
        "
        @click.stop="setStep(idx + 1)"
      >
        <div class="col-span-2 flex items-center gap-2 min-w-0">
          <div
            class="w-7 h-7 rounded-lg flex items-center justify-center shrink-0"
            :class="step >= idx + 1 ? 'bg-emerald-600 text-white' : 'bg-slate-200 text-slate-500'"
          >
            <component :is="item.icon" class="w-3.5 h-3.5" />
          </div>
          <span class="font-bold text-slate-900 leading-tight" style="font-size: 11px">{{ item.layer }}</span>
        </div>

        <div class="col-span-3 font-mono font-semibold text-blue-700 leading-snug" style="font-size: 10px">
          {{ item.tech }}
        </div>

        <div class="col-span-3 text-slate-700 leading-snug" style="font-size: 10.5px">
          {{ item.purpose }}
        </div>

        <div
          class="col-span-4 rounded-lg px-2.5 py-1.5 leading-snug border"
          :class="step >= idx + 1 ? 'bg-emerald-50 border-emerald-200 text-emerald-900' : 'bg-slate-50 border-slate-200 text-slate-500'"
          style="font-size: 10px"
        >
          {{ item.qaCheck }}
        </div>
      </div>
    </div>

    <!-- Bottom summary + clickable pills -->
    <div class="flex items-center justify-between pt-1.5 border-t border-slate-200/80 px-1" @click.stop>
      <span class="text-slate-600" style="font-size: 10.5px">
        <strong class="text-emerald-700">核心结论：</strong>测试不只要测「功能走通」，更要测「越权与投毒时四层防线是否确定性拦截」。
      </span>
      <div class="flex items-center gap-1 shrink-0">
        <button
          v-for="i in 5"
          :key="i"
          type="button"
          class="px-2 py-0.5 rounded-full font-mono border cursor-pointer"
          style="font-size: 8.5px"
          :class="step === i - 1 ? 'bg-emerald-600 text-white border-emerald-600 font-bold' : step > i - 1 ? 'bg-emerald-50 text-emerald-700 border-emerald-200' : 'bg-white text-slate-500 border-slate-200'"
          @click="setStep(i - 1)"
        >
          {{ ['0', 'L1', 'L2', 'L3', 'L4'][i - 1] }}
        </button>
      </div>
    </div>
  </div>
</template>
