name: Atualizar Lista IPTV
on:
  schedule:
    - cron: '0 4 * * *'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Gerar Lista
        run: python atualizar.py
      - name: Guardar no GitHub
        run: |
          git config --global user.name "GitHub Action"
          git config --global user.email "action@github.com"
          git add ListaCompletaFinal.m3u
          git commit -m "Atualizacao automatica" || exit 0
          git push
