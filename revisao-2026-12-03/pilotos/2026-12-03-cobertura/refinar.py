import sys,json
from testar_cobertura import ask_oa,expanded,controls,BASE
proxy='(RAG OR "retrieval-augmented generation" OR "retrieval augmented generation" OR "large language model" OR "large language models" OR "generative AI" OR GenAI OR LLM OR LLMs OR ChatGPT OR GPT)'
q={
"openalex_financas_governanca":expanded["openalex_financas_governanca"].rsplit(" AND ",1)[0]+' AND ("model risk management" OR "AI governance" OR "regulatory compliance" OR "human oversight" OR "governance framework" OR "internal audit")',
"openalex_seguros_avaliacao":expanded["openalex_seguros_avaliacao"]+" AND "+proxy,
"openalex_servicos_publicos":expanded["openalex_servicos_publicos"]+" AND "+proxy,
}
with open(BASE/"expressao_refinada.json","w") as out:json.dump(q,out,ensure_ascii=False,indent=2)
ds=[v[0] for v in controls.values() if v[1]!="saúde"]
for k,v in q.items():
 ask_oa(k+"_refinada_controles",v,ds,lim=12)
 ask_oa(k+"_refinada_amostra",v,lim=10)
