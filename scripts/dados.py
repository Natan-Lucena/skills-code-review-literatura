# Enquadramento das 13 skills: categorias de defeito (13) e práticas de comentário (P1-P10).
# Cada entrada guarda o trecho que justifica o enquadramento.
import csv, json, os, statistics

CATS = ['Recurso', 'Verificação', 'Interface', 'Lógica', 'Temporização', 'Suporte', 'Defeitos amplos',
        'Documentação', 'Representação visual', 'Estrutura', 'Segurança', 'Desempenho', 'Testes']
CLASSE = {c: 'Funcional' for c in CATS[:7]}
CLASSE.update({c: 'Evolutibilidade' for c in CATS[7:10]})
CLASSE.update({c: 'Complementar' for c in CATS[10:]})
PRAT = {
    'P1': 'Pedir uma ação concreta',
    'P2': 'Explicar o motivo do comentário',
    'P3': 'Propor a solução',
    'P4': 'Evitar perguntas de esclarecimento e elogios',
    'P5': 'Indicar a severidade e priorizar',
    'P6': 'Citar a boa prática que motiva o comentário',
    'P7': 'Evitar falsos positivos e comentários supérfluos',
    'P8': 'Compreender o propósito da alteração',
    'P9': 'Restringir os comentários à alteração',
    'P10': 'Sinalizar alterações extensas e sugerir divisão',
}

S = [
 dict(id='S01', repo='obra/superpowers', skill='requesting-code-review (+ code-reviewer.md)', palavras=1339, fonte='comunidade',
  cat={'Verificação': 'Proper error handling? / Edge cases handled?',
       'Interface': 'Integrates cleanly with surrounding code? / Backward compatibility considered?',
       'Suporte': 'Migration strategy if schema changed?',
       'Defeitos amplos': 'Is all planned functionality present?',
       'Documentação': 'Documentation complete?',
       'Estrutura': 'Clean separation of concerns? / DRY without premature abstraction?',
       'Segurança': 'Security concerns?',
       'Desempenho': 'Reasonable scalability and performance?',
       'Testes': 'Tests verify real behavior, not mocks?'},
  prat={'P1': 'Be specific (file:line, not vague)', 'P2': 'Explain WHY each issue matters', 'P3': 'How to fix (if not obvious)',
        'P5': 'Categorize by actual severity', 'P7': "Give feedback on code you didn't actually read (DON'T)",
        'P8': 'Review completed work against its plan or requirements'},
  sem=['Acknowledge strengths before listing issues (contraria P4)', 'Never spawn subagents for a second opinion']),
 dict(id='S02', repo='anthropics/claude-code', skill='comando /code-review', palavras=1177, fonte='fornecedor',
  cat={'Interface': 'type errors, missing imports, unresolved references',
       'Lógica': 'clear logic errors / incorrect logic',
       'Segurança': 'This could be security issues'},
  prat={'P3': 'include a committable suggestion block', 'P5': 'We only want HIGH SIGNAL issues',
        'P6': 'cite and link each issue (e.g., CLAUDE.md)', 'P7': 'If you are not certain an issue is real, do not flag it',
        'P8': 'PR title and description ... author\'s intent', 'P9': 'Only look for issues that fall within the changed code'},
  sem=['Exclui explicitamente estilo, cobertura de testes e segurança geral, salvo regra em CLAUDE.md']),
 dict(id='S03', repo='addyosmani/agent-skills', skill='code-review-and-quality', palavras=3334, fonte='comunidade',
  cat={'Verificação': 'Are edge cases handled (null, empty, boundary values)?', 'Lógica': 'off-by-one errors',
       'Temporização': 'race conditions', 'Suporte': 'Before adding any dependency ... known vulnerabilities?',
       'Defeitos amplos': 'Does it match the spec or task requirements?',
       'Documentação': 'Are names descriptive and consistent?', 'Estrutura': 'Is the control flow straightforward?',
       'Segurança': 'Is user input validated and sanitized?', 'Desempenho': 'Any N+1 query patterns?',
       'Testes': 'Review the Tests First'},
  prat={'P1': 'Label every comment ... Author Action', 'P3': 'propose the move - not just the problem',
        'P5': 'Label every comment with its severity', 'P7': 'a few high-conviction comments beat a long list',
        'P8': 'Understand the Context - before looking at code', 'P10': '~1000 lines changed -> Too large. Split it.'},
  sem=['Respond within one business day', 'Multi-Model Review Pattern', 'Handling Disagreements']),
 dict(id='S04', repo='wshobson/agents', skill='code-review-excellence', palavras=1949, fonte='comunidade',
  cat={'Recurso': 'Memory leaks?', 'Verificação': 'Null/undefined checks? / Error handling',
       'Interface': 'API design and naming', 'Lógica': 'Logic correctness / Off-by-one errors?',
       'Temporização': 'Race conditions?', 'Documentação': 'Clear variable names? / Complex code commented?',
       'Estrutura': 'Functions doing one thing? / Architectural fit', 'Segurança': 'SQL injection risks?',
       'Desempenho': 'N+1 queries?', 'Testes': 'Do tests cover edge cases?'},
  prat={'P1': 'Specific and actionable', 'P2': 'could cause a race condition when ...', 'P3': 'Consider using a mutex here',
        'P5': 'Prioritized (critical vs nice-to-have) / [blocking] [nit]', 'P7': 'Bike Shedding / Nitpick formatting (use linters)',
        'P8': 'Read PR description and linked issue', 'P9': "Scope Creep: 'While you're at it...'",
        'P10': 'Check PR size (>400 lines? Ask to split)'},
  sem=['Review within 24 hours', 'Question approach (contraria P4)', 'Balanced (praise good work too)']),
 dict(id='S05', repo='wshobson/agents', skill='agente code-reviewer (comprehensive-review)', palavras=1100, fonte='comunidade',
  cat={'Recurso': 'Memory leak and resource management analysis', 'Verificação': 'Error handling and resilience pattern',
       'Interface': 'Contract testing and API compatibility verification', 'Lógica': 'manual review for logic',
       'Temporização': 'Asynchronous programming pattern verification / race conditions',
       'Suporte': 'Dependency vulnerability scanning / configuration review',
       'Defeitos amplos': 'manual review for ... business requirements',
       'Documentação': 'Documentation and API specification completeness / Naming convention',
       'Representação visual': 'code style compliance / PEP 8 compliance', 'Estrutura': 'SOLID / code duplication',
       'Segurança': 'OWASP Top 10', 'Desempenho': 'N+1 problem detection', 'Testes': 'test coverage analysis'},
  prat={'P1': 'specific, actionable feedback', 'P2': 'Document decisions and rationale', 'P3': 'Suggest improvements with specific code examples',
        'P5': 'organized by severity and priority', 'P8': 'Analyze code context ... business requirements'},
  sem=['Lista de ferramentas e plataformas (SonarQube, Snyk, Kubernetes...) sem instrução de verificação']),
 dict(id='S06', repo='wshobson/agents', skill='comando ai-review', palavras=1574, fonte='comunidade',
  cat={'Verificação': 'Edge cases and error handling gaps', 'Interface': 'API contract compatibility',
       'Suporte': 'Snyk/Dependabot: Supply chain security', 'Estrutura': 'SOLID Principles / Anti-patterns',
       'Segurança': 'Security vulnerabilities missed by static tools', 'Desempenho': 'Performance implications at scale',
       'Testes': 'Testability and missing coverage'},
  prat={'P1': 'actionable recommendations', 'P2': 'Explain problem (1-2 sentences)', 'P3': 'Provide concrete fix example',
        'P5': 'Classify severity: CRITICAL/HIGH/MEDIUM/LOW', 'P6': 'Link relevant documentation',
        'P8': 'Change Summary / Classify change type'},
  sem=['Seleção de modelos e roteamento por tamanho do PR', 'Quality gate em CI']),
 dict(id='S07', repo='wshobson/agents', skill='agente review (ship-mate)', palavras=964, fonte='comunidade',
  cat={'Verificação': 'Missing input validation / Missing error handling', 'Interface': 'Breaking changes to public APIs',
       'Lógica': 'Logic errors that violate acceptance criteria', 'Suporte': 'No vulnerable dependency additions',
       'Defeitos amplos': 'verify acceptance criteria are met', 'Documentação': 'Naming ... / Missing JSDoc',
       'Representação visual': 'Check adherence to AGENTS.md code style', 'Estrutura': 'Architecture violations / unnecessarily complex',
       'Segurança': 'Security Review (Mandatory)', 'Desempenho': 'N+1 queries, missing memoisation', 'Testes': 'Test Coverage Review'},
  prat={'P1': 'Required fix: [Specific change needed]', 'P2': 'explain the *why* behind every finding',
        'P3': 'Suggested fix', 'P5': '3-Tier Finding Taxonomy', 'P8': 'Understand what was *supposed* to be built'},
  sem=['Controle de estado do pipeline (state.json)', 'Limite de iterações de revisão']),
 dict(id='S08', repo='wshobson/agents', skill='agente code-review-preshipment', palavras=475, fonte='comunidade',
  cat={'Recurso': 'TTLs set where unbounded growth is possible', 'Verificação': 'Null/undefined / Every await ... caught',
       'Interface': 'After an API change, every consumer is checked', 'Lógica': 'Off-by-one / Condition polarity',
       'Temporização': 'Atomicity and race conditions', 'Suporte': 'Migrations: additive and reversible',
       'Segurança': 'No injection; parameterized queries', 'Desempenho': 'No N+1 queries; no accidental O(n^2)',
       'Testes': 'New logic has tests'},
  prat={'P1': 'and the fix', 'P2': "why it's wrong", 'P3': 'and the fix', 'P5': 'severity (blocker / should-fix / nit)',
        'P7': "Don't assume - check the actual code"},
  sem=['Observability: failures logged with IDs']),
 dict(id='S09', repo='qodo-ai/pr-agent', skill='prompts de revisão do PR-Agent', palavras=2128, fonte='fornecedor',
  cat={'Lógica': 'major logic risk', 'Defeitos amplos': 'ticket_compliance_check / not_compliant_requirements',
       'Segurança': 'security_concerns', 'Desempenho': 'significant performance concerns', 'Testes': 'relevant_tests'},
  prat={'P1': 'Each issue must be discrete and actionable', 'P2': 'Be direct about why something is a problem',
        'P4': "Avoid ... excessive praise, or filler phrases", 'P5': 'Communicate severity accurately',
        'P7': 'If you cannot confidently explain why ... do not flag it', 'P8': 'PR Description / questions to better understand the PR',
        'P9': 'only on issues introduced by this PR', 'P10': 'can_be_split ... smaller sub-PRs'},
  sem=['Estimativa de esforço e de tempo de contribuição', 'Nota de 0 a 100 para o PR']),
 dict(id='S10', repo='awesome-skills/code-review-skill', skill='code-review-skill', palavras=1535, fonte='comunidade',
  cat={'Recurso': 'memory leaks / memory usage', 'Verificação': 'Edge cases, null checks / Error handling',
       'Interface': 'API design and naming', 'Lógica': 'Logic & Correctness - off-by-one', 'Temporização': 'race conditions',
       'Documentação': 'Clear names ... comments', 'Estrutura': 'SOLID principles, coupling/cohesion / Reuse',
       'Segurança': 'Input validation, injection risks, XSS', 'Desempenho': 'Algorithm complexity, N+1 queries',
       'Testes': 'Are there tests covering edge cases?'},
  prat={'P1': 'Specific and actionable', 'P2': 'could cause a race condition when ...', 'P3': 'Consider using a mutex here',
        'P5': 'Differentiate Severity [blocking] [important] [nit]', 'P7': 'Nitpick formatting (use linters)',
        'P8': 'Read PR description and linked issue', 'P10': 'Check PR size (>400 lines? Ask to split)'},
  sem=['Question approach (contraria P4)', 'Balanced (praise good work too)', 'Offer to pair']),
 dict(id='S11', repo='hyhmrright/brooks-lint', skill='brooks-review (+ pr-review-guide.md)', palavras=1435, fonte='comunidade',
  cat={'Documentação': 'Do new variable or function names require reading the implementation?',
       'Estrutura': 'Change Propagation / Knowledge Duplication / Accidental Complexity',
       'Testes': 'Do tests exist for the changed behavior?'},
  prat={'P1': 'Remedy', 'P2': 'Consequence', 'P3': 'Remedy', 'P5': 'Severity Calibration', 'P6': 'Source (livro de referência)',
        'P7': 'If ... no cross-module changes -> skip, no finding', 'P8': 'What is the stated purpose of this change?',
        'P9': 'directly visible in the changed code', 'P10': 'For PRs > 500 lines: flag ... cannot be reviewed in one pass'},
  sem=['Limiares fixos: funções com mais de 20 linhas, mais de 4 parâmetros']),
 dict(id='S12', repo='getsentry/skills', skill='code-review', palavras=372, fonte='comunidade',
  cat={'Verificação': 'Runtime errors: Potential exceptions, null pointer issues', 'Interface': 'Backwards compatibility: Breaking API changes',
       'Suporte': 'New framework or library adoption', 'Defeitos amplos': 'conflicts with current requirements or goals',
       'Estrutura': 'align with existing project architecture', 'Segurança': 'Security vulnerabilities: Injection, XSS',
       'Desempenho': 'Unbounded O(n²) operations, N+1 queries', 'Testes': 'Every PR should have appropriate test coverage'},
  prat={'P1': 'Provide actionable suggestions, not vague criticism', 'P3': 'actionable suggestions',
        'P7': "Don't block PRs for stylistic preferences"},
  sem=['Phrase as questions when uncertain (contraria P4)', 'Flag for senior engineer review']),
 dict(id='S13', repo='getsentry/skills', skill='find-bugs', palavras=430, fonte='comunidade',
  cat={'Recurso': 'Unbounded operations ... resource exhaustion', 'Verificação': 'Business logic: Edge cases',
       'Lógica': 'state machine violations, numeric overflow', 'Temporização': 'Race conditions: TOCTOU',
       'Segurança': 'Security Checklist (check EVERY item)'},
  prat={'P1': 'Fix: Concrete suggestion', 'P2': 'Problem: What\'s wrong / Evidence', 'P3': 'Fix: Concrete suggestion',
        'P5': 'Severity: Critical/High/Medium/Low / Prioritize', 'P6': 'References: OWASP, RFCs, or other standards',
        'P7': "If you find nothing significant, say so - don't invent issues"},
  sem=['Pre-Conclusion Audit: listar cada arquivo lido']),
]

out = os.path.dirname(os.path.abspath(__file__))
rows = []
for s in S:
    covered = set(s['cat'])
    f = sum(1 for c in CATS[:7] if c in covered); e = sum(1 for c in CATS[7:10] if c in covered); cc = sum(1 for c in CATS[10:] if c in covered)
    s.update(cob=len(covered), F=f, E=e, C=cc, pr=len(s['prat']))
    rows.append(s)

with open(os.path.join(out, 'matriz_skill_categoria.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'repositorio', 'skill', 'palavras', 'fonte'] + CATS + ['cobertura_n', 'cobertura_pct'])
    for s in rows:
        w.writerow([s['id'], s['repo'], s['skill'], s['palavras'], s['fonte']] + [1 if c in s['cat'] else 0 for c in CATS] + [s['cob'], round(100 * s['cob'] / 13, 1)])
with open(os.path.join(out, 'matriz_skill_pratica.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'skill'] + list(PRAT) + ['aderencia_n', 'aderencia_pct'])
    for s in rows:
        w.writerow([s['id'], s['skill']] + [1 if p in s['prat'] else 0 for p in PRAT] + [s['pr'], round(10 * s['pr'], 1)])
with open(os.path.join(out, 'evidencias.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'tipo', 'categoria_ou_pratica', 'classe', 'trecho'])
    for s in rows:
        for c, t in s['cat'].items(): w.writerow([s['id'], 'defeito', c, CLASSE[c], t])
        for p, t in s['prat'].items(): w.writerow([s['id'], 'pratica', p + ' ' + PRAT[p], '', t])
        for t in s['sem']: w.writerow([s['id'], 'sem_respaldo', '', '', t])

def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def spearman(a, b):
    ra, rb = rank(a), rank(b); return statistics.correlation(ra, rb)

cob = [s['cob'] for s in rows]; pr = [s['pr'] for s in rows]; pal = [s['palavras'] for s in rows]
res = {
 'cobertura_por_skill': {s['id']: [s['cob'], round(100 * s['cob'] / 13, 1), s['F'], s['E'], s['C'], s['pr']] for s in rows},
 'cobertura_media_pct': round(100 * statistics.mean(cob) / 13, 1), 'cobertura_mediana_n': statistics.median(cob),
 'cobertura_min_max': [min(cob), max(cob)], 'aderencia_media_pct': round(10 * statistics.mean(pr), 1),
 'aderencia_mediana_n': statistics.median(pr), 'aderencia_min_max': [min(pr), max(pr)],
 'freq_categoria': {c: sum(1 for s in rows if c in s['cat']) for c in CATS},
 'freq_pratica': {p: sum(1 for s in rows if p in s['prat']) for p in PRAT},
 'classe_media_pct': {
   'Funcional': round(100 * statistics.mean([s['F'] for s in rows]) / 7, 1),
   'Evolutibilidade': round(100 * statistics.mean([s['E'] for s in rows]) / 3, 1),
   'Complementar': round(100 * statistics.mean([s['C'] for s in rows]) / 3, 1)},
 'spearman_palavras_cobertura': round(spearman(pal, cob), 2),
 'spearman_palavras_aderencia': round(spearman(pal, pr), 2),
 'spearman_cobertura_aderencia': round(spearman(cob, pr), 2),
 'sem_respaldo_total': sum(len(s['sem']) for s in rows),
 'contrariam_P4': [s['id'] for s in rows if any('P4' in t for t in s['sem'])],
}
json.dump(res, open(os.path.join(out, 'resumo.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
