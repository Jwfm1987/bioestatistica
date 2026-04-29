
# Bioestatística Interativa

Aplicação web em Python/Flask com menu estilizado, páginas interativas, conceitos, problemas resolvidos e simulado com correção automática.

## Conteúdo

- Menu inicial estilizado com cores, ícones e plano de fundo temático.
- Página de conceitos de Bioestatística com explicações didáticas.
- Ilustração em SVG sobre dados biológicos e estatística.
- Página de problemas resolvidos passo a passo.
- Simulado com 30 questões.
- Correção automática.
- Nota final de 0 a 10.
- Gabarito comentado.

## Como rodar no computador

1. Abra a pasta do projeto no PowerShell.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Rode a aplicação:

```bash
python app.py
```

4. Abra no navegador:

```text
http://127.0.0.1:5000
```

## Como publicar

Em Render/Railway:

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
gunicorn app:app
```
