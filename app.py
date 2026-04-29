
from flask import Flask, render_template_string, request, url_for

app = Flask(__name__)

MENU = [
    {"titulo": "Conceitos de Bioestatística", "subtitulo": "Explicação didática, detalhada e ilustrada", "icone": "🧬", "cor": "#14b8a6", "endpoint": "conceitos"},
    {"titulo": "Problemas Resolvidos", "subtitulo": "Cálculos explicados passo a passo", "icone": "🧮", "cor": "#f97316", "endpoint": "problemas"},
    {"titulo": "Simulado com 30 Questões", "subtitulo": "Questões conceituais, multidisciplinares e de cálculo", "icone": "🎓", "cor": "#8b5cf6", "endpoint": "simulado"},
]

CONCEITOS = [
    {
        "titulo": "O que é Bioestatística?",
        "icone": "🧬",
        "cor": "#14b8a6",
        "texto": "Bioestatística é a aplicação da estatística às ciências da vida, da saúde e do movimento humano. Ela ajuda a coletar, organizar, analisar e interpretar dados de pesquisas, avaliações físicas, indicadores de saúde, desempenho esportivo e intervenções. Em vez de depender apenas de impressão subjetiva, a Bioestatística permite responder perguntas como: houve melhora? essa diferença é relevante? os dados são confiáveis? existe relação entre duas variáveis?",
        "exemplo": "Em Educação Física, podemos avaliar se um programa de treinamento de 8 semanas reduziu a frequência cardíaca de repouso, melhorou o tempo de corrida ou aumentou a força média dos participantes."
    },
    {
        "titulo": "Aplicações na Educação Física",
        "icone": "🏃",
        "cor": "#0ea5e9",
        "texto": "Na Educação Física, a Bioestatística aparece na avaliação física, na prescrição de exercícios, no treinamento esportivo, na saúde coletiva, na escola, na academia, na reabilitação e na pesquisa científica. Ela permite comparar grupos, acompanhar evolução, medir risco, estimar médias, interpretar variações e avaliar se uma intervenção gerou efeito real.",
        "exemplo": "Um professor pode comparar a flexibilidade antes e depois de um programa de alongamento para verificar se a melhora foi consistente."
    },
    {
        "titulo": "População e Amostra",
        "icone": "👥",
        "cor": "#22c55e",
        "texto": "População é o conjunto completo que se deseja estudar. Amostra é uma parte dessa população selecionada para análise. Como muitas vezes não é possível avaliar todos os indivíduos, usamos uma amostra. Quanto mais representativa for a amostra, mais confiável será a conclusão.",
        "exemplo": "População: todos os alunos de uma escola. Amostra: 80 alunos avaliados em testes de aptidão física."
    },
    {
        "titulo": "Variáveis qualitativas e quantitativas",
        "icone": "📋",
        "cor": "#8b5cf6",
        "texto": "Variáveis são características medidas ou observadas. Variáveis qualitativas representam categorias, como sexo, modalidade esportiva, nível de atividade física ou tipo de deficiência. Variáveis quantitativas são numéricas, como idade, peso, altura, IMC, frequência cardíaca, tempo de corrida, força máxima e percentual de gordura.",
        "exemplo": "Modalidade esportiva é qualitativa. Frequência cardíaca em bpm é quantitativa."
    },
    {
        "titulo": "Média, Mediana e Moda",
        "icone": "🎯",
        "cor": "#f97316",
        "texto": "Média, mediana e moda são medidas de tendência central. A média é a soma dos valores dividida pela quantidade de observações. A mediana é o valor central quando os dados estão ordenados. A moda é o valor que mais aparece. A média é útil, mas pode ser afetada por valores extremos; a mediana é mais resistente; a moda mostra o valor mais frequente.",
        "exemplo": "Notas 6, 7, 7, 8 e 10: média = 7,6; mediana = 7; moda = 7."
    },
    {
        "titulo": "Dispersão: amplitude e desvio padrão",
        "icone": "📏",
        "cor": "#dc2626",
        "texto": "Dispersão mostra o quanto os dados variam. A amplitude é a diferença entre o maior e o menor valor. O desvio padrão indica o quanto os valores se afastam da média. Duas turmas podem ter a mesma média, mas níveis de variação muito diferentes.",
        "exemplo": "Se todos os alunos correm 50 m em tempos próximos, o desvio padrão é baixo. Se há tempos muito diferentes, o desvio padrão é alto."
    },
    {
        "titulo": "Porcentagem, proporção e risco",
        "icone": "🎲",
        "cor": "#eab308",
        "texto": "Porcentagem e proporção ajudam a interpretar frequências em relação ao total. Em saúde e Educação Física, são usadas para calcular prevalência de sedentarismo, percentual de alunos ativos, risco de lesão, adesão a programas e distribuição de categorias.",
        "exemplo": "Se 12 de 100 atletas sofreram lesão, a frequência observada de lesão foi de 12%."
    },
    {
        "titulo": "Distribuição normal",
        "icone": "🔔",
        "cor": "#6366f1",
        "texto": "A distribuição normal tem formato de sino. Nela, a maioria dos valores fica próxima da média e poucos valores aparecem muito distantes. Muitas variáveis biológicas podem se aproximar desse comportamento, como altura e algumas medidas fisiológicas.",
        "exemplo": "Em uma turma, a maioria dos alunos pode ter altura próxima da média, enquanto poucos são muito mais baixos ou muito mais altos."
    },
    {
        "titulo": "Hipótese, p-valor e significância",
        "icone": "🧪",
        "cor": "#ec4899",
        "texto": "Testes de hipótese avaliam se uma diferença observada provavelmente representa um efeito real ou se pode ter ocorrido por acaso. A hipótese nula geralmente afirma que não há diferença. O p-valor indica a probabilidade de observar um resultado semelhante se a hipótese nula fosse verdadeira. Em muitos estudos, p < 0,05 é usado como referência de significância estatística.",
        "exemplo": "Um treino pode gerar p < 0,05 na melhora da flexibilidade, mas ainda é necessário avaliar se a melhora foi importante na prática."
    },
    {
        "titulo": "Correlação e regressão",
        "icone": "📉",
        "cor": "#06b6d4",
        "texto": "Correlação mede a força e a direção da relação entre duas variáveis. Pode ser positiva, negativa ou próxima de zero. Regressão permite estimar uma variável a partir de outra. Esses recursos ajudam a estudar relações entre IMC, percentual de gordura, desempenho, frequência de treino e indicadores de saúde.",
        "exemplo": "Pode existir correlação negativa entre percentual de gordura e desempenho em corrida: quanto maior o percentual, pior tende a ser o tempo."
    },
    {
        "titulo": "Intervalo de confiança",
        "icone": "📌",
        "cor": "#84cc16",
        "texto": "O intervalo de confiança apresenta uma faixa provável para o valor real de uma medida na população. Ele mostra incerteza. Uma média isolada pode esconder imprecisão, enquanto o intervalo ajuda a visualizar a margem de erro.",
        "exemplo": "Média de frequência cardíaca = 78 bpm, IC95% de 74 a 82 bpm. Isso sugere que a média populacional provavelmente está nessa faixa."
    },
    {
        "titulo": "Leitura crítica dos dados",
        "icone": "🔍",
        "cor": "#64748b",
        "texto": "Bioestatística não é apenas fazer contas. É interpretar dados com cuidado. É necessário observar tamanho da amostra, qualidade da coleta, viés, variabilidade, contexto, significância estatística e relevância prática.",
        "exemplo": "Uma melhora de 0,1 segundo em um teste pode ser estatisticamente significativa, mas talvez não seja relevante para uma decisão pedagógica."
    }
]

PROBLEMAS = [
    {"titulo":"1. Média de frequência cardíaca","enunciado":"Cinco alunos apresentaram frequência cardíaca de repouso de 72, 76, 80, 74 e 78 bpm. Calcule a média.","passos":["Some os valores: 72 + 76 + 80 + 74 + 78 = 380.","Divida pela quantidade de alunos: 380 ÷ 5 = 76.","A média representa o valor central aproximado do grupo."],"resposta":"A média da frequência cardíaca é 76 bpm."},
    {"titulo":"2. Mediana de tempos de corrida","enunciado":"Os tempos em segundos no teste de 50 m foram: 9,2; 8,8; 10,1; 9,5; 8,9. Calcule a mediana.","passos":["Ordene os valores: 8,8; 8,9; 9,2; 9,5; 10,1.","Como há 5 valores, a mediana é o valor central.","O valor central é 9,2."],"resposta":"A mediana é 9,2 segundos."},
    {"titulo":"3. Moda em número de treinos semanais","enunciado":"Um grupo informou treinar 2, 3, 3, 4, 5, 3 e 2 vezes por semana. Qual é a moda?","passos":["Conte as frequências.","2 aparece 2 vezes; 3 aparece 3 vezes; 4 e 5 aparecem 1 vez.","A moda é o valor mais frequente."],"resposta":"A moda é 3 treinos por semana."},
    {"titulo":"4. Amplitude de salto horizontal","enunciado":"Os saltos horizontais foram: 1,40 m; 1,55 m; 1,62 m; 1,38 m; 1,70 m; 1,50 m. Calcule a amplitude.","passos":["Maior valor = 1,70 m.","Menor valor = 1,38 m.","Amplitude = 1,70 - 1,38 = 0,32 m."],"resposta":"A amplitude é 0,32 m."},
    {"titulo":"5. Porcentagem de alunos ativos","enunciado":"Em uma turma de 40 alunos, 28 praticam atividade física fora da escola. Qual é o percentual de alunos ativos?","passos":["Use: percentual = parte ÷ total × 100.","28 ÷ 40 × 100 = 70.","Interprete como proporção do total."],"resposta":"70% dos alunos são ativos fora da escola."},
    {"titulo":"6. IMC de um aluno","enunciado":"Um aluno pesa 72 kg e mede 1,80 m. Calcule o IMC.","passos":["Fórmula: IMC = peso ÷ altura².","Altura² = 1,80 × 1,80 = 3,24.","IMC = 72 ÷ 3,24 = 22,22."],"resposta":"O IMC é aproximadamente 22,2 kg/m²."},
    {"titulo":"7. Frequência relativa","enunciado":"Em um grupo de 50 praticantes, 15 preferem natação. Qual é a frequência relativa em porcentagem?","passos":["Frequência relativa = frequência da categoria ÷ total.","15 ÷ 50 = 0,30.","0,30 × 100 = 30%."],"resposta":"A frequência relativa é 30%."},
    {"titulo":"8. Probabilidade de sorteio","enunciado":"Em uma turma com 18 meninas e 12 meninos, qual é a probabilidade de sortear uma menina?","passos":["Total = 18 + 12 = 30.","Probabilidade = casos favoráveis ÷ total.","18 ÷ 30 = 0,60 = 60%."],"resposta":"A probabilidade é 60%."},
    {"titulo":"9. Variação percentual no teste de corrida","enunciado":"Um aluno reduziu seu tempo de corrida de 12 s para 10,8 s. Qual foi a redução percentual?","passos":["Diferença = 12 - 10,8 = 1,2 s.","Variação percentual = 1,2 ÷ 12 × 100.","Resultado = 10%."],"resposta":"O tempo reduziu 10%."},
    {"titulo":"10. Interpretação de correlação","enunciado":"Um estudo encontrou correlação r = -0,72 entre percentual de gordura e desempenho em corrida. Interprete.","passos":["O sinal negativo indica relação inversa.","A intensidade 0,72 sugere associação forte.","Quando o percentual de gordura aumenta, o desempenho tende a piorar, dependendo de como o desempenho foi medido."],"resposta":"Há uma correlação negativa forte entre percentual de gordura e desempenho em corrida."},
    {"titulo":"11. Prevalência de sobrepeso","enunciado":"Em 120 alunos, 30 foram classificados com sobrepeso. Calcule a prevalência.","passos":["Prevalência = casos existentes ÷ total × 100.","30 ÷ 120 = 0,25.","0,25 × 100 = 25%."],"resposta":"A prevalência de sobrepeso é 25%."},
    {"titulo":"12. Diferença entre médias","enunciado":"A média de flexibilidade antes do programa foi 24 cm e depois foi 29 cm. Qual foi a diferença absoluta?","passos":["Diferença = valor depois - valor antes.","29 - 24 = 5.","A diferença indica ganho médio absoluto."],"resposta":"A melhora média foi de 5 cm."}
]

QUESTOES = [
    {"q":"1. Bioestatística pode ser definida como:","a":["Uso da matemática apenas em laboratórios de química.","Aplicação da estatística às ciências da vida e saúde.","Estudo exclusivo de anatomia humana.","Método de treinamento esportivo."],"c":1,"exp":"Bioestatística aplica métodos estatísticos em saúde, biologia, movimento humano e áreas relacionadas."},
    {"q":"2. Em uma turma com notas 6, 7, 8, 9 e 10, qual é a média?","a":["7","8","9","40"],"c":1,"exp":"Soma = 40. Média = 40 ÷ 5 = 8."},
    {"q":"3. População é:","a":["Parte selecionada para o estudo.","O conjunto completo que se deseja estudar.","Uma tabela de frequência.","Um gráfico estatístico."],"c":1,"exp":"População é o conjunto total de interesse."},
    {"q":"4. Amostra é:","a":["Todo o universo estudado.","Uma parte da população selecionada para análise.","A média de todos os dados.","Um erro de pesquisa."],"c":1,"exp":"Amostra é uma parte da população."},
    {"q":"5. A variável “modalidade esportiva praticada” é:","a":["Quantitativa contínua.","Quantitativa discreta.","Qualitativa.","Variância."],"c":2,"exp":"Modalidade esportiva é uma categoria, portanto variável qualitativa."},
    {"q":"6. A variável “frequência cardíaca em bpm” é:","a":["Qualitativa nominal.","Quantitativa.","Texto livre.","Amostral apenas."],"c":1,"exp":"Frequência cardíaca é numérica, logo quantitativa."},
    {"q":"7. Qual é a mediana dos valores 3, 7, 9, 10 e 12?","a":["7","9","10","12"],"c":1,"exp":"Com 5 valores ordenados, a mediana é o valor central: 9."},
    {"q":"8. A moda dos valores 2, 2, 3, 4, 4, 4 e 5 é:","a":["2","3","4","5"],"c":2,"exp":"O valor 4 aparece mais vezes."},
    {"q":"9. Em 100 alunos, 25 são sedentários. Qual é o percentual de sedentários?","a":["10%","20%","25%","40%"],"c":2,"exp":"25 ÷ 100 × 100 = 25%."},
    {"q":"10. O desvio padrão mede:","a":["A tendência central.","A variação dos dados em torno da média.","A categoria mais frequente.","A quantidade de pessoas na população."],"c":1,"exp":"Desvio padrão é uma medida de dispersão."},
    {"q":"11. Se a média de idade é 20 anos e o desvio padrão é baixo, isso indica:","a":["Idades muito espalhadas.","Idades próximas da média.","Erro na coleta.","Amostra inexistente."],"c":1,"exp":"Baixo desvio padrão indica pouca variabilidade."},
    {"q":"12. Qual é a amplitude dos valores 10, 15, 20, 25?","a":["10","15","20","25"],"c":1,"exp":"Amplitude = maior - menor = 25 - 10 = 15."},
    {"q":"13. O IMC é calculado por:","a":["Peso × altura.","Peso ÷ altura².","Altura ÷ peso.","Peso + altura."],"c":1,"exp":"IMC = peso em kg dividido pela altura ao quadrado."},
    {"q":"14. Um indivíduo de 80 kg e 2,0 m tem IMC:","a":["10","20","30","40"],"c":1,"exp":"IMC = 80 ÷ 4 = 20."},
    {"q":"15. Correlação positiva significa que:","a":["Quando uma variável aumenta, a outra tende a aumentar.","Quando uma aumenta, a outra sempre desaparece.","Não existe relação.","As variáveis são qualitativas."],"c":0,"exp":"Correlação positiva indica movimento na mesma direção."},
    {"q":"16. Correlação negativa significa que:","a":["As duas variáveis aumentam juntas.","Uma variável tende a aumentar quando a outra diminui.","A amostra é inválida.","A média é zero."],"c":1,"exp":"Correlação negativa indica relação inversa."},
    {"q":"17. Um p-valor menor que 0,05 geralmente indica:","a":["Ausência total de diferença.","Evidência estatística contra a hipótese nula.","Erro matemático.","Que o estudo não tem amostra."],"c":1,"exp":"p < 0,05 costuma ser usado como evidência estatística de diferença."},
    {"q":"18. Significância estatística é sempre igual a relevância prática?","a":["Sim, sempre.","Não, uma diferença pode ser estatisticamente significativa e pequena na prática.","Sim, se a média for alta.","Não existe significância."],"c":1,"exp":"É necessário avaliar também o tamanho e a importância prática do efeito."},
    {"q":"19. Em uma turma de 30 alunos, 18 passaram no teste. Qual foi a proporção de aprovação?","a":["40%","50%","60%","80%"],"c":2,"exp":"18 ÷ 30 × 100 = 60%."},
    {"q":"20. Se um treino aumentou a força média de 50 kg para 60 kg, o aumento percentual foi:","a":["10%","15%","20%","25%"],"c":2,"exp":"Aumento = 10 kg. 10 ÷ 50 × 100 = 20%."},
    {"q":"21. Distribuição normal tem formato aproximado de:","a":["Linha reta.","Sino.","Quadrado.","Triângulo fixo."],"c":1,"exp":"A curva normal é conhecida pelo formato de sino."},
    {"q":"22. Frequência absoluta é:","a":["Percentual de cada categoria.","Número de vezes que um valor ou categoria aparece.","Média dos valores.","Mediana dos dados."],"c":1,"exp":"Frequência absoluta é a contagem."},
    {"q":"23. Frequência relativa é:","a":["A contagem bruta.","A proporção em relação ao total.","O maior valor.","O menor valor."],"c":1,"exp":"Frequência relativa mostra a participação no total."},
    {"q":"24. Em 50 atletas, 5 tiveram lesão. A incidência observada foi:","a":["5%","10%","20%","25%"],"c":1,"exp":"5 ÷ 50 × 100 = 10%."},
    {"q":"25. O intervalo de confiança serve para:","a":["Mostrar uma faixa provável para um parâmetro.","Excluir a amostra.","Calcular apenas moda.","Substituir todos os gráficos."],"c":0,"exp":"Intervalo de confiança expressa incerteza em torno de uma estimativa."},
    {"q":"26. Um gráfico de barras é útil para:","a":["Comparar categorias.","Medir apenas p-valor.","Substituir o cálculo de média.","Mostrar apenas DNA."],"c":0,"exp":"Gráficos de barras comparam categorias ou grupos."},
    {"q":"27. Em pesquisa, viés significa:","a":["Tendência que pode distorcer os resultados.","A média exata.","A soma dos valores.","Um tipo de mediana."],"c":0,"exp":"Viés é uma distorção sistemática no estudo."},
    {"q":"28. Se uma amostra não representa bem a população, o principal problema é:","a":["Melhorar a moda.","Conclusões podem ser inadequadas.","Aumentar automaticamente a média.","Eliminar todos os dados."],"c":1,"exp":"A representatividade da amostra é essencial para generalizar conclusões."},
    {"q":"29. Em dados 4, 6, 8, 10, a média é:","a":["6","7","8","10"],"c":1,"exp":"Soma = 28. Média = 28 ÷ 4 = 7."},
    {"q":"30. A Bioestatística ajuda o profissional de Educação Física a:","a":["Tomar decisões com base em evidências.","Evitar qualquer medição.","Substituir totalmente a prática profissional.","Ignorar variações individuais."],"c":0,"exp":"Ela apoia decisões com análise de dados e evidências."}
]

BASE_TEMPLATE = """
<!doctype html>
<html lang="pt-br">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }} | Bioestatística Interativa</title>
    <style>
        :root { --text:#0f172a; --muted:#64748b; --line:#e2e8f0; }
        * { box-sizing: border-box; }
        body {
            margin:0; font-family: Inter, Arial, Helvetica, sans-serif; color:var(--text);
            background:
                radial-gradient(circle at 15% 10%, rgba(20,184,166,.42), transparent 28%),
                radial-gradient(circle at 80% 20%, rgba(139,92,246,.35), transparent 30%),
                radial-gradient(circle at 60% 85%, rgba(249,115,22,.28), transparent 24%),
                linear-gradient(135deg, #020617 0%, #111827 48%, #0f172a 100%);
        }
        a { color: inherit; text-decoration: none; }
        .topbar { position: sticky; top:0; z-index:20; backdrop-filter: blur(14px); background: rgba(2,6,23,.82); border-bottom:1px solid rgba(255,255,255,.10); }
        .nav { max-width:1220px; margin:0 auto; padding:14px 22px; display:flex; align-items:center; justify-content:space-between; gap:16px; }
        .brand { display:flex; align-items:center; gap:10px; color:white; font-weight:900; letter-spacing:-.02em; white-space:nowrap; }
        .brand-mark { width:40px; height:40px; border-radius:14px; background:linear-gradient(135deg,#14b8a6,#8b5cf6); display:grid; place-items:center; box-shadow:0 12px 35px rgba(20,184,166,.35); }
        .nav-links { display:flex; gap:8px; flex-wrap:wrap; justify-content:flex-end; }
        .nav-links a { color:#e5e7eb; font-size:13px; padding:8px 11px; border-radius:999px; border:1px solid rgba(255,255,255,.09); }
        .nav-links a:hover { background:rgba(20,184,166,.16); border-color:rgba(20,184,166,.6); }
        .hero { max-width:1220px; margin:0 auto; padding:60px 22px 30px; color:white; }
        .eyebrow { display:inline-flex; padding:8px 12px; border:1px solid rgba(255,255,255,.14); border-radius:999px; background:rgba(255,255,255,.06); font-size:13px; color:#ccfbf1; margin-bottom:18px; }
        h1 { font-size:clamp(34px,6vw,72px); line-height:.98; margin:0 0 20px; letter-spacing:-.055em; }
        .hero p { max-width:900px; color:#cbd5e1; font-size:18px; line-height:1.65; margin:0; }
        .container { max-width:1220px; margin:0 auto; padding:22px; }
        .panel { background:rgba(255,255,255,.97); border-radius:28px; padding:26px; box-shadow:0 28px 90px rgba(2,6,23,.35); border:1px solid rgba(255,255,255,.7); margin-bottom:22px; }
        .section-title { display:flex; align-items:flex-end; justify-content:space-between; gap:14px; margin:0 0 18px; }
        .section-title h2 { margin:0; font-size:28px; letter-spacing:-.04em; }
        .hint { color:var(--muted); font-size:14px; }
        .menu-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px; }
        .menu-card, .box, .concept-card, .problem-card, .question-card, .gabarito-item { background:white; border:1px solid var(--line); border-radius:24px; padding:22px; position:relative; overflow:hidden; }
        .menu-card { min-height:260px; transition:.2s ease; }
        .menu-card:hover { transform:translateY(-6px); box-shadow:0 20px 42px rgba(15,23,42,.14); border-color:var(--accent); }
        .menu-card::before, .concept-card::before, .problem-card::before { content:""; position:absolute; inset:0 0 auto 0; height:6px; background:var(--accent); }
        .menu-icon { font-size:48px; margin:20px 0 16px; }
        .menu-title { font-weight:950; font-size:24px; letter-spacing:-.04em; margin-bottom:8px; }
        .menu-subtitle { color:#64748b; line-height:1.5; }
        .btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; margin-top:18px; padding:12px 16px; border-radius:999px; font-weight:900; background:var(--accent); color:white; border:0; cursor:pointer; }
        .illustration { background:#f8fafc; border:1px solid var(--line); border-radius:28px; padding:18px; min-height:330px; display:grid; place-items:center; }
        .svg-wrap { width:100%; max-width:520px; }
        .detail-grid { display:grid; grid-template-columns:1fr .9fr; gap:22px; }
        .detail-hero { background:linear-gradient(135deg,var(--accent),#111827); color:white; border-radius:28px; padding:30px; min-height:330px; position:relative; overflow:hidden; }
        .detail-hero h1 { font-size:clamp(34px,5vw,60px); }
        .detail-hero p { color:rgba(255,255,255,.88); line-height:1.65; max-width:760px; }
        .big-icon { position:absolute; right:20px; bottom:10px; font-size:165px; opacity:.18; }
        .concept-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px; }
        .concept-card h3, .problem-card h3, .box h3, .question-card h3 { margin:0 0 12px; letter-spacing:-.03em; }
        .concept-card p, .box p, .problem-card p { color:#334155; line-height:1.7; margin:0; }
        .example { background:#f0fdfa; border-left:5px solid var(--accent); padding:14px 16px; border-radius:16px; margin-top:14px; color:#334155; line-height:1.55; }
        .problems-grid { display:grid; gap:16px; }
        ol, ul { color:#334155; line-height:1.6; } li { margin:7px 0; }
        .answer { margin-top:14px; background:#fff7ed; border-left:5px solid #f97316; padding:14px 16px; border-radius:16px; color:#334155; font-weight:800; }
        .question-card { margin-bottom:16px; }
        .alternatives { display:grid; gap:9px; margin-top:12px; }
        .alt { display:flex; gap:10px; align-items:flex-start; background:#f8fafc; border:1px solid var(--line); border-radius:16px; padding:12px; color:#334155; }
        .submit { border:0; border-radius:999px; padding:14px 20px; font-weight:950; cursor:pointer; background:linear-gradient(135deg,#14b8a6,#8b5cf6); color:white; box-shadow:0 15px 35px rgba(20,184,166,.25); font-size:16px; }
        .result { background:#0f172a; color:white; border-radius:28px; padding:26px; margin-bottom:22px; }
        .score { font-size:64px; line-height:.95; font-weight:950; letter-spacing:-.06em; margin:10px 0; }
        .gabarito-item { margin-bottom:10px; }
        .ok { color:#166534; font-weight:900; }
        .bad { color:#991b1b; font-weight:900; }
        .footer { color:#94a3b8; text-align:center; padding:30px 22px 44px; font-size:13px; }
        @media (max-width:980px) { .menu-grid, .concept-grid, .detail-grid { grid-template-columns:1fr; } }
        @media (max-width:620px) { .nav { align-items:flex-start; flex-direction:column; } .nav-links { justify-content:flex-start; } .panel { padding:18px; border-radius:22px; } .score { font-size:46px; } }
    </style>
</head>
<body>
<header class="topbar">
    <nav class="nav">
        <a class="brand" href="{{ url_for('index') }}"><span class="brand-mark">🧬</span><span>Bioestatística Interativa</span></a>
        <div class="nav-links">
            <a href="{{ url_for('index') }}">Menu</a>
            <a href="{{ url_for('conceitos') }}">Conceitos</a>
            <a href="{{ url_for('problemas') }}">Problemas</a>
            <a href="{{ url_for('simulado') }}">Simulado</a>
        </div>
    </nav>
</header>
{{ body|safe }}
<footer class="footer">Aplicação educacional em Python/Flask para estudo de Bioestatística.</footer>
</body>
</html>
"""

def render_page(title, body):
    return render_template_string(BASE_TEMPLATE, title=title, body=body)

def bio_svg():
    return """
    <div class="svg-wrap">
    <svg viewBox="0 0 660 430" width="100%" role="img" aria-label="Ilustração de Bioestatística">
        <defs>
            <linearGradient id="g" x1="0" x2="1">
                <stop offset="0%" stop-color="#14b8a6"/>
                <stop offset="55%" stop-color="#8b5cf6"/>
                <stop offset="100%" stop-color="#f97316"/>
            </linearGradient>
            <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
                <feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#0f172a" flood-opacity=".18"/>
            </filter>
        </defs>
        <rect x="26" y="26" width="608" height="372" rx="34" fill="#ffffff" filter="url(#shadow)"/>
        <path d="M140 310 C220 210, 250 210, 330 120 C410 210, 440 210, 520 310" fill="none" stroke="url(#g)" stroke-width="14" stroke-linecap="round"/>
        <path d="M140 120 C220 220, 250 220, 330 310 C410 220, 440 220, 520 120" fill="none" stroke="url(#g)" stroke-width="14" stroke-linecap="round" opacity=".45"/>
        <line x1="190" y1="166" x2="470" y2="166" stroke="#e2e8f0" stroke-width="7" stroke-linecap="round"/>
        <line x1="190" y1="264" x2="470" y2="264" stroke="#e2e8f0" stroke-width="7" stroke-linecap="round"/>
        <rect x="104" y="328" width="452" height="44" rx="22" fill="#0f172a"/>
        <text x="330" y="357" text-anchor="middle" font-size="18" font-family="Arial" font-weight="700" fill="#ffffff">Dados biológicos → análise → decisão</text>
        <text x="330" y="82" text-anchor="middle" font-size="28" font-family="Arial" font-weight="800" fill="#0f172a">🧬 + 📊 + 🏃</text>
    </svg>
    </div>
    """

@app.route("/")
def index():
    body = render_template_string("""
    <section class="hero">
        <div class="eyebrow">Menu interativo • Bioestatística para Educação Física</div>
        <h1>Bioestatística Interativa</h1>
        <p>Aprenda Bioestatística com explicações didáticas, ilustrações, problemas resolvidos e um simulado de 30 questões com correção automática, nota final e gabarito comentado.</p>
    </section>
    <main class="container">
        <section class="panel">
            <div class="section-title"><div><h2>Escolha uma área de estudo</h2><span class="hint">Clique nos botões para navegar.</span></div></div>
            <div class="menu-grid">
                {% for item in menu %}
                <a class="menu-card" style="--accent: {{ item.cor }};" href="{{ url_for(item.endpoint) }}">
                    <div class="menu-icon">{{ item.icone }}</div>
                    <div class="menu-title">{{ item.titulo }}</div>
                    <div class="menu-subtitle">{{ item.subtitulo }}</div>
                    <span class="btn" style="--accent: {{ item.cor }};">Acessar página →</span>
                </a>
                {% endfor %}
            </div>
        </section>
        <section class="panel"><div class="illustration">{{ svg|safe }}</div></section>
    </main>
    """, menu=MENU, svg=bio_svg())
    return render_page("Menu", body)

@app.route("/conceitos")
def conceitos():
    body = render_template_string("""
    <section class="hero">
        <div class="eyebrow">Conceitos fundamentais</div>
        <h1>O que é Bioestatística?</h1>
        <p>Uma explicação didática e detalhada sobre os principais conceitos usados para interpretar dados nas ciências da saúde, Educação Física, treinamento, pesquisa e avaliação física.</p>
    </section>
    <main class="container">
        <section class="detail-grid">
            <div class="detail-hero" style="--accent:#14b8a6;">
                <div class="eyebrow">Bioestatística na prática</div>
                <h1>Dados que ajudam a entender pessoas, saúde e movimento</h1>
                <p>A Bioestatística ajuda a responder: houve melhora? a diferença é relevante? o grupo mudou? existe relação entre variáveis? qual é o risco? os dados são confiáveis?</p>
                <div class="big-icon">🧬</div>
            </div>
            <div class="illustration">{{ svg|safe }}</div>
        </section>
        <section class="panel">
            <div class="section-title"><div><h2>Conteúdo conceitual</h2><span class="hint">Leia os cards em sequência.</span></div></div>
            <div class="concept-grid">
                {% for c in conceitos %}
                <div class="concept-card" style="--accent: {{ c.cor }};">
                    <h3>{{ c.icone }} {{ c.titulo }}</h3>
                    <p>{{ c.texto }}</p>
                    <div class="example"><strong>Exemplo:</strong> {{ c.exemplo }}</div>
                </div>
                {% endfor %}
            </div>
        </section>
    </main>
    """, conceitos=CONCEITOS, svg=bio_svg())
    return render_page("Conceitos", body)

@app.route("/problemas")
def problemas():
    body = render_template_string("""
    <section class="hero">
        <div class="eyebrow">Cálculos explicados</div>
        <h1>Problemas Resolvidos e Explicados</h1>
        <p>Veja exemplos práticos com passo a passo para entender média, mediana, moda, amplitude, porcentagem, probabilidade, IMC, variação percentual, prevalência e interpretação estatística.</p>
    </section>
    <main class="container">
        <section class="panel">
            <div class="problems-grid">
                {% for p in problemas %}
                <div class="problem-card" style="--accent:#f97316;">
                    <h3>{{ p.titulo }}</h3>
                    <p><strong>Enunciado:</strong> {{ p.enunciado }}</p>
                    <ol>{% for passo in p.passos %}<li>{{ passo }}</li>{% endfor %}</ol>
                    <div class="answer">{{ p.resposta }}</div>
                </div>
                {% endfor %}
            </div>
        </section>
    </main>
    """, problemas=PROBLEMAS)
    return render_page("Problemas Resolvidos", body)

@app.route("/simulado", methods=["GET", "POST"])
def simulado():
    resultado = None
    respostas_usuario = {}
    letters = ["A", "B", "C", "D"]
    if request.method == "POST":
        acertos = 0
        detalhes = []
        for i, q in enumerate(QUESTOES):
            resp = request.form.get(f"q{i}")
            respostas_usuario[i] = resp
            correta = q["c"]
            usuario = int(resp) if resp is not None else None
            acertou = usuario == correta
            if acertou:
                acertos += 1
            detalhes.append({"numero": i+1, "questao": q["q"], "usuario": usuario, "correta": correta, "acertou": acertou, "exp": q["exp"], "alts": q["a"]})
        nota = round((acertos / len(QUESTOES)) * 10, 2)
        resultado = {"acertos": acertos, "total": len(QUESTOES), "nota": nota, "detalhes": detalhes}

    body = render_template_string("""
    <section class="hero">
        <div class="eyebrow">Simulado avaliativo</div>
        <h1>Simulado de Bioestatística — 30 Questões</h1>
        <p>Questões intercaladas entre conceitos, cálculos, interpretação e aplicações multidisciplinares. Ao final, clique em corrigir para ver sua nota e o gabarito comentado.</p>
    </section>
    <main class="container">
        {% if resultado %}
        <section class="result">
            <div class="eyebrow">Resultado final</div>
            <h2 style="margin:0;color:white;">Você acertou {{ resultado.acertos }} de {{ resultado.total }} questões</h2>
            <div class="score">{{ resultado.nota }}/10</div>
            <p style="color:#cbd5e1;line-height:1.6;">Use o gabarito comentado abaixo para revisar os pontos de maior dificuldade.</p>
        </section>
        {% endif %}
        <section class="panel">
            <form method="post">
                {% for q in questoes %}
                {% set qi = loop.index0 %}
                <div class="question-card">
                    <h3>{{ q.q }}</h3>
                    <div class="alternatives">
                        {% for alt in q.a %}
                        {% set ai = loop.index0 %}
                        <label class="alt">
                            <input type="radio" name="q{{ qi }}" value="{{ ai }}" {% if respostas.get(qi) == ai|string %}checked{% endif %}>
                            <span>{{ letters[ai] }}) {{ alt }}</span>
                        </label>
                        {% endfor %}
                    </div>
                </div>
                {% endfor %}
                <button class="submit" type="submit">Corrigir simulado e ver nota</button>
            </form>
        </section>
        {% if resultado %}
        <section class="panel">
            <div class="section-title"><div><h2>Gabarito comentado</h2><span class="hint">Confira a alternativa correta e a explicação.</span></div></div>
            {% for d in resultado.detalhes %}
            <div class="gabarito-item">
                <h3>{{ d.numero }}. {{ d.questao }}</h3>
                {% if d.acertou %}<div class="ok">Você acertou.</div>{% else %}<div class="bad">Você errou ou deixou em branco.</div>{% endif %}
                <p><strong>Resposta correta:</strong> {{ letters[d.correta] }}) {{ d.alts[d.correta] }}</p>
                {% if d.usuario is not none %}<p><strong>Sua resposta:</strong> {{ letters[d.usuario] }}) {{ d.alts[d.usuario] }}</p>{% else %}<p><strong>Sua resposta:</strong> em branco.</p>{% endif %}
                <p><strong>Comentário:</strong> {{ d.exp }}</p>
            </div>
            {% endfor %}
        </section>
        {% endif %}
    </main>
    """, questoes=QUESTOES, resultado=resultado, respostas=respostas_usuario, letters=letters)
    return render_page("Simulado", body)

if __name__ == "__main__":
    app.run(debug=True)
