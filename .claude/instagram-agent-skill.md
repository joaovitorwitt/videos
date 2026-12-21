# Instagram Agent Skill (cópia fixada)

As skills `ig-*` em `.claude/skills/` vêm de [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill), licença MIT (texto em `instagram-agent-skill.LICENSE`).

- **Commit copiado:** `d03c56bb598be770c60b201f94237e5d1a4268a6`.
- **Revisão (2026-12-20):** os scripts em Python não usam rede nem executam programas externos; só escrevem arquivos. As skills não publicam nada. A `ig-viral` pode pedir ao Claude para ler dados públicos do YouTube com `yt-dlp`, só se o autor mandar.
- **Única alteração:** o caminho `~/.claude/instagram/` virou `.claude/instagram/`, para o estado ficar no projeto. Os arquivos `swipe.md`, `log.md` e `plan.md` ficam fora do git (ver `.gitignore`); o `voice.md` é versionado.
- **Atualizar:** não há atualização automática. Ler o que mudou no repositório de origem, baixar o novo commit, repetir a alteração do caminho e trocar o commit acima.

Regras de uso: ver "Skills do Instagram" no `CLAUDE.md`.
