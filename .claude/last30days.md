# Last 30 Days (cópia fixada)

A skill `.claude/skills/last30days` vem de [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill), licença MIT (texto em `last30days.LICENSE`).

- **Versão copiada:** tag `v5.1.0`, commit `c947908e14d51f2c1b6232281ca857d97718cb2d`, só a pasta `skills/last30days`. Não é o plugin: o hook `Stop` do plugin não entra.
- **Única alteração:** `disable-model-invocation: true` no `SKILL.md`, para a skill só rodar quando o autor digitar `/last30days`.
- **Revisão (2026-12-20):** leitura dirigida do motor, sem auditoria linha a linha. Os domínios chamados são as fontes esperadas (Reddit, X, YouTube, GitHub, Hacker News, Polymarket e outros). Cookies só com consentimento; o motor tem um binário opcional em Rust, baixado do GitHub, que fica desligado por `LAST30DAYS_ENGINE=python`; o assistente de configuração instala CLIs com `npx` e `brew`, e não deve ser rodado sem o autor pedir.
- **Configuração fora do repositório,** em `~/.config/last30days/.env` (cada máquina cria o seu), sem chaves:

```
SETUP_COMPLETE=true
LAST30DAYS_ENGINE=python
LAST30DAYS_NO_STAR_PROMPT=1
LAST30DAYS_AUTO_CAPTURE=off
DO_NOT_TRACK=1
FROM_BROWSER=off
BROWSER_CONSENT=false
```

- **Relatórios** vão para `~/Documents/Last30Days` (padrão da skill).
- **Atualizar:** não há atualização automática. Ler o que mudou, baixar a nova tag, repetir a alteração e trocar a versão acima.

Regras de uso: ver "Skills do Instagram e Last 30 Days" no `CLAUDE.md`.
