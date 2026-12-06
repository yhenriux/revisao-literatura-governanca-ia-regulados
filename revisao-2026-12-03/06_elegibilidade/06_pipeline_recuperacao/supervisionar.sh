#!/usr/bin/env bash
# Waits for the previous acquisition writer; after acquiring it never relies on a chat turn for the next job.
set -u
cd -- "$(dirname -- "$0")/.." || exit 2
mkdir -p privado
exec 8>privado/06_supervisor.lock
flock -n 8 || exit 0
echo "$$" > privado/06_supervisor.pid
stop=0
kid=
report=
trap 'stop=1; [[ -z "${kid:-}" ]] || kill -TERM "$kid" 2>/dev/null || true; [[ -z "${report:-}" ]] || kill -TERM "$report" 2>/dev/null || true' TERM INT
printf 'supervisor_iniciado UTC=%s PID=%s\n' "$(date -u +%FT%TZ)" "$$"
# Serialized handoff at end of the already-running window; no synchronous report here.
while [[ "$stop" == 0 ]] && ! flock -w 5 privado/06_operacao.lock true; do :; done
n=0
while [[ "$stop" == 0 ]]; do
 if [[ -f 06_pipeline_recuperacao/snapshot.py ]] && { [[ -z "${report:-}" ]] || ! kill -0 "$report" 2>/dev/null; }; then
    python 06_pipeline_recuperacao/snapshot.py --observe >> privado/06_relatorios_continuos.log 2>&1 &
    report=$!
 fi
 python -u 06_pipeline_recuperacao/continuo.py --workers 8 --timeout 14 &
 kid=$!
 wait "$kid"; status=$?; kid=
 if [[ "$stop" != 0 || "$status" == 0 ]]; then break; fi
 n=$((n+1))
 printf 'reinicio_processo UTC=%s status=%s tentativa=%s\n' "$(date -u +%FT%TZ)" "$status" "$n"
 if [[ "$n" -ge 5 ]];then printf 'supervisor_bloqueado_falhas_consecutivas\n';break;fi
 sleep "$((2**n))"
done
[[ -z "${report:-}" ]] || kill -TERM "$report" 2>/dev/null || true
printf 'supervisor_encerrado UTC=%s\n' "$(date -u +%FT%TZ)"
