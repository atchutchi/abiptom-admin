# ABIPTOM Knowledge AI — prova de conceito (isolada)

Objetivo: identificar artigos internos que **podem** precisar de revisão após alterações ao código. A ferramenta não atualiza documentação, não publica conteúdo e não acede a dados de clientes.

## Teste local

```bash
mkdir -p /tmp/abiptom-kb
printf 'O login usa src/app/login/page.tsx.\n' > /tmp/abiptom-kb/login.md
printf 'src/app/login/page.tsx\n' > /tmp/abiptom-changes.txt
python3 tools/knowledge_ai/impact.py --changes /tmp/abiptom-changes.txt --articles /tmp/abiptom-kb
```

Resultado esperado: um artigo `login.md` sinalizado como `review_required`.

## Próximas etapas

1. Definir artigos com identificadores, proprietário, versão e referências explícitas aos componentes.
2. Integrar com eventos de pull requests no GitHub, sem acesso a produção.
3. Gerar sugestões de revisão com IA apenas após aprovação de tratamento de dados.
4. Criar revisão humana, histórico e indicadores de qualidade.
5. Integrar o painel no ABIPTOM Core após revisão de permissões e testes.

Limitações: deteção heurística, falsos positivos e falsos negativos; não confirma que a documentação esteja errada. Não usar automaticamente como bloqueio de deploy.
