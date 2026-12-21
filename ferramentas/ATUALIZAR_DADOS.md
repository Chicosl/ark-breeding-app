# Atualizar os dados das espécies (ARK Smart Breeding)

Os dados vêm do **Obelisk** (`arkutils/Obelisk`, pasta `data/asb/`: `values.json` e `ASA-values.json`). É de lá que o ARK Smart Breeding
baixa as atualizações; o repositório do próprio ASB (`ARKBreedingStats/json/values/`) costuma ficar para trás.

1. Baixe os dois arquivos novos e o `ASA-values.json` da versão anterior (histórico do repositório do ASB).
2. `python3 -I ferramentas/gerar_especies.py values.json ASA-values.json novo.json` gera todas as espécies no formato do app
   (`n, v, bp, st, ds, sk, im, tb, ng, br, cr`). Com a versão anterior, o gerador reproduz exatamente o `SPECIES` atual.
3. No `www/app.js`: atualize as espécies que já existem (mesmo `bp`) e acrescente as que são novas em relação à versão anterior,
   deixando de fora variantes de missão, chefes, invocados e minions (Mission, Boss, Summoned, Minion, Gauntlet, Escort, Hunt, Race,
   Retrieve, VR, Outpost, Overworld, Revenant, Rockwell, Gamma, Beta). Atualize também `DATA_INFO`.
4. Ilustração: `arkutils/species-images` → `images/<Nome>_ASA.png` + `_m.png` (máscara), lado a lado em 512×256, WebP sem perda,
   salvo em `www/sp/<Nome>_ASA.webp`, e a entrada correspondente em `IMGMAP`.
