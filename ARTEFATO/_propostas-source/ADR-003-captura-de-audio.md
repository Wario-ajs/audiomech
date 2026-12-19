# Proposta: ADR-003 — Captura do áudio sem filtro e formato de entrada do motor

**Status:** proposta (TSK-001, 2026-12-19). Testado em 1 aparelho, dentro da cabine com janelas fechadas.
**Destino, se aprovada:** `SOURCE/06-decisoes/ADR-003-captura-de-audio.md`. Complementa o ADR-002.

## Contexto
Redução de ruído e ganho automático podem apagar o som que interessa. O RF-02 aceita WAV ou M4A.

## Decisão proposta
- Android: `expo-audio` com `audioSource: 'unprocessed'`, M4A (AAC), mono, 48 kHz, 192 kbps.
- Se o aparelho não suportar `unprocessed`, o Android trata como fonte padrão, sem avisar. O teste compara com `voice_recognition` e `mic`.
- WAV não sai do gravador do `expo-audio` no Android. Fica M4A.
- O motor (ADR-002) recebe esse arquivo. Se o provedor escolhido na TSK-008 não aceitar M4A, a API converte.

## Verificado no código do `expo-audio` 56.0.13 (não em aparelho)
- Android repassa `unprocessed` ao `MediaRecorder`.
- No iOS o gravador usa o modo de sessão `default`; só o fluxo PCM (`AudioStream`) usa `measurement`. **Antes de publicar no iOS, trocar para o fluxo PCM.**

## Como provar (celular Android)
1. Na pasta `ARTEFATO/codigo/app`: `npm run android` (ou `npm run dev` e abrir no Expo Go).
2. Abrir a rota `/captura-teste`.
3. Fonte de som constante (ventilador ou marcha lenta), celular parado, mesma distância.
4. Gravar 20 s com cada fonte; anotar a variação em dB e ouvir.
5. Passa se `unprocessed` variar no máximo 3 dB do começo ao fim e o som não "sumir" ao ouvir. O limite de 3 dB é provisório.

| Aparelho / Android | Fonte | Variação (dB) | Som ao ouvir |
|---|---|---|---|
| Samsung Galaxy S25 FE, Android 16, One UI 8.0, Uno, dentro da cabine | unprocessed | -0,6 | motor constante; abafado pela cabine |
| | voice_recognition | -0,4 | motor constante; abafado pela cabine |
| | mic | +0,2 | motor constante; abafado pela cabine |

## Limite da prova
A variação de nível mostra redução de ruído ou ganho automático, mas não mostra corte de frequências. Isso fica para os áudios reais da TSK-008.

## Validação pendente
Repetir com o capô aberto, em local ventilado (prevista para 2026-12-20). Vale confirmar antes de gravar os áudios da TSK-008.
