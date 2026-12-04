#!/usr/bin/env bash
# Execute a partir da área de trabalho do ciclo de identificação.
set -euo pipefail
label="${1:?informe um identificador para este recorte}"
[[ "$label" =~ ^[A-Za-z0-9_-]+$ ]] || exit 2
bundle="recorte_${label}"
mkdir "$bundle"
python combinar_registros_doi.py "$bundle/catalogo_doi.json" > "$bundle/resumo_catalogo_doi.json"
auditor=snapshot/04_identificacao/04_scripts/reconciliar.py
opts=(--entrada busca_formal --citacoes citacoes_contextuais_formais --doi-auditoria "$bundle/catalogo_doi.json")
python "$auditor" "${opts[@]}" --saida "$bundle/pre_adjudicacao" > "$bundle/contagem_pre_adjudicacao.json"
python revisar_pares.py "$bundle/pre_adjudicacao" "$bundle/pares" > "$bundle/resumo_pares.json"
python adjudicar_pares_conservador.py "$bundle/pre_adjudicacao" "$bundle/pares/04_pares_avaliados.csv" "$bundle/catalogo_doi.json" "$bundle/pares/04_adjudicacao.csv" > "$bundle/resumo_adjudicacao.json"
python "$auditor" "${opts[@]}" --saida "$bundle/base" --decisoes "$bundle/pares/04_adjudicacao.csv" > "$bundle/contagem_base.json"
python verificar_base_unificada.py "$bundle/base" > "$bundle/verificacao_estrutura.json"
python vincular_versoes_por_doi.py "$bundle/base" "$bundle/catalogo_doi.json" "$bundle/base/04_relacoes_doi.csv" > "$bundle/resumo_relacoes.json"
python classificar_identidade_doi.py "$bundle/base" "$bundle/catalogo_doi.json" "$bundle/base/04_identidade_doi.csv" > "$bundle/resumo_identidade_doi.json"
python consolidar_recuperacao_multifonte.py auditoria_unica_doi_lotes_0240a "$bundle/base" "$bundle/base/04_identidade_doi.csv" "$bundle/base/04_base_operacional_e_status_doi.csv" > "$bundle/resumo_recuperacao.json"
python verificar_prontidao_04.py "$bundle/base" "$bundle/catalogo_doi.json" "$bundle/base/04_base_operacional_e_status_doi.csv" > "$bundle/prontidao.json"
cat "$bundle/prontidao.json"
