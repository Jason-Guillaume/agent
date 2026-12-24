import { defineConfig } from 'unocss'

export default defineConfig({
  theme: {
    colors: {
      canvas: '#F8FAFC',
      ink: '#0F172A',
      tech: '#2563EB',
      alert: '#DC2626',
      safe: '#16A34A',
      border: '#E2E8F0',
    },
    fontFamily: {
      sans: "'Noto Sans SC', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif",
      mono: "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, monospace",
    },
  },
})
