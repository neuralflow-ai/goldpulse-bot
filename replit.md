# Workspace

## Overview

pnpm workspace monorepo using TypeScript. Each package manages its own dependencies.
Also includes a standalone Python Telegram bot (GoldPulse AI) in `goldpulse_bot/`.

## Stack

- **Monorepo tool**: pnpm workspaces
- **Node.js version**: 24
- **Package manager**: pnpm
- **TypeScript version**: 5.9
- **API framework**: Express 5
- **Database**: PostgreSQL + Drizzle ORM
- **Validation**: Zod (`zod/v4`), `drizzle-zod`
- **API codegen**: Orval (from OpenAPI spec)
- **Build**: esbuild (CJS bundle)
- **Bot**: Python 3.11, requests, pytz, anthropic

## GoldPulse AI Telegram Bot

A pure Telegram bot (no web UI) that sends gold trading signals using Smart Money Concepts (SMC).

**Location:** `goldpulse_bot/bot.py`

**Workflow:** `GoldPulse AI Bot` — runs 24/7 as a background console process

### Features
- **Morning Brief** — daily at 7:00 AM PKT: daily bias, Asia range, session plan
- **Sweep Alerts** — every 5 min during London (2–6 PM PKT) and NY (7–11 PM PKT) sessions
- **SMC Analysis**: Daily Bias → Asia Range → Liquidity Sweep → FVG detection
- **Claude AI**: Generates a 3-line analysis for each trade setup
- **Trade Setup**: Entry, SL, TP1 (1:2 RR), TP2 (1:3 RR)
- **Auto Chat ID detection** — reads from Telegram getUpdates on startup

### Required Secrets
- `TELEGRAM_BOT_TOKEN` — bot token from @BotFather
- `ALPHA_VANTAGE_KEY` — gold price data (XAUUSD)
- `ANTHROPIC_API_KEY` — Claude AI for trade analysis

### Strategy Logic
1. Daily candles → detect Higher Highs/Lows (bullish) or Lower Highs/Lows (bearish)
2. Hourly candles → identify Asia session range (High + Low)
3. Check if current price sweeps the Asia range level (within $2 buffer)
4. Detect Fair Value Gap (FVG) in recent hourly candles
5. Calculate entry (FVG mid or current price), SL ($8 away), TP1/TP2
6. Call Claude API for 3-line setup explanation

## Structure

```text
artifacts-monorepo/
├── artifacts/              # Deployable applications
│   └── api-server/         # Express API server
├── goldpulse_bot/          # Python Telegram bot
│   └── bot.py              # Main bot script
├── lib/                    # Shared libraries
│   ├── api-spec/           # OpenAPI spec + Orval codegen config
│   ├── api-client-react/   # Generated React Query hooks
│   ├── api-zod/            # Generated Zod schemas from OpenAPI
│   └── db/                 # Drizzle ORM schema + DB connection
├── scripts/                # Utility scripts (single workspace package)
│   └── src/                # Individual .ts scripts
├── pnpm-workspace.yaml
├── tsconfig.base.json
├── tsconfig.json
└── package.json
```

## TypeScript & Composite Projects

Every package extends `tsconfig.base.json` which sets `composite: true`. The root `tsconfig.json` lists all packages as project references.

- **Always typecheck from the root** — run `pnpm run typecheck`
- **`emitDeclarationOnly`** — we only emit `.d.ts` files during typecheck
- **Project references** — when package A depends on package B, A's `tsconfig.json` must list B in its `references` array.

## Root Scripts

- `pnpm run build` — runs `typecheck` first, then recursively runs `build` in all packages
- `pnpm run typecheck` — runs `tsc --build --emitDeclarationOnly` using project references

## Packages

### `artifacts/api-server` (`@workspace/api-server`)

Express 5 API server. Routes live in `src/routes/`.

### `lib/db` (`@workspace/db`)

Database layer using Drizzle ORM with PostgreSQL.

### `lib/api-spec` (`@workspace/api-spec`)

OpenAPI 3.1 spec and Orval codegen config.

### `lib/api-zod` (`@workspace/api-zod`)

Generated Zod schemas from the OpenAPI spec.

### `lib/api-client-react` (`@workspace/api-client-react`)

Generated React Query hooks and fetch client.

### `scripts` (`@workspace/scripts`)

Utility scripts package.
