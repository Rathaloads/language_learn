# ts 项目

Node.js + TypeScript 开发环境（ESM，pnpm 管理依赖）。

## 环境要求

- Node.js >= 20
- pnpm

## 常用命令

| 命令 | 说明 |
| --- | --- |
| `pnpm install` | 安装依赖 |
| `pnpm dev` | 以 watch 模式运行 `code/main.ts`（tsx） |
| `pnpm typecheck` | 类型检查（不生成文件） |
| `pnpm build` | 编译到 `dist/` |
| `pnpm start` | 运行编译产物 `dist/main.js` |

## 目录结构

```text
ts/
├── code/             # TypeScript 源码（rootDir）
│   ├── main.ts       # 入口
│   └── basice/
│       └── User.ts
├── dist/             # 编译输出（已 gitignore）
├── doc/              # 笔记
├── tsconfig.json
└── package.json
```

## 说明

- `package.json` 中 `"type": "module"`，配合 `module`/`moduleResolution` 为 `NodeNext`，
  相对导入需带 `.js` 后缀，例如 `import { User } from './basice/User.js'`。
