# Roteiro de Testes — API SINIR MTR Nacional (via Swagger "Try it out")

**Swagger:** https://admin.sinir.gov.br/api/swagger-ui.html
**Base da API:** https://admin.sinir.gov.br/api

> **Atenção — ambiente de produção.** Este Swagger aponta para produção. A descrição da API menciona que existe ambiente de homologação, mas a URL específica não está publicada; se você tiver acesso a um Swagger de homologação, use-o para os testes que criam dados (emissão, recebimento, CDF). Caso só tenha produção, siga as marcações **[CRIA DADO REAL]** com cuidado e use a etapa de cancelamento para reverter o MTR de teste.

---

## Preparação (antes de começar)

Tenha em mãos:
- **CPF/CNPJ** do empreendimento e **código da unidade** (perfil Gerador) — para autenticar.
- **CNPJ + unidade** de um **transportador** e de um **destinador** já cadastrados no sistema (a emissão falha se não existirem).
- Um bloco de notas aberto para anotar os códigos que as listas retornam e o número do MTR gerado.

Regras de ouro que evitam a maioria dos erros:
- CPF/CNPJ sempre **só números** (sem ponto, traço ou barra).
- `dataExpedicao` é **timestamp Unix em milissegundos** (ex.: `1640995200000`), nunca uma data por extenso. Não pode ser anterior a hoje.
- `seuCodigo`/código interno, se usar, no máximo 30 caracteres e sem repetir.
- Densidade obrigatória quando a unidade de medida for litro ou m³.

---

## Etapa 0 — Autorizar a sessão no Swagger

1. Abra o Swagger. Localize o endpoint **POST /autenticar** (grupo "web-service-rest").
2. Clique em **Try it out**.
3. No corpo, preencha:
   ```json
   {
     "cpfCnpj": "SEU_CNPJ_SO_NUMEROS",
     "senha": "SUA_SENHA",
     "unidade": "CODIGO_DA_UNIDADE"
   }
   ```
4. Clique em **Execute**.
5. **Resultado esperado:** HTTP 200 com corpo
   ```json
   { "erro": false, "objeto": { "token": "eyJ...", "tipo": "Bearer", "expiraEm": 3600 }, "mensagem": "Autenticado com sucesso" }
   ```
6. **Copie o valor de `token`.**
7. Suba ao topo da página e clique no botão **Authorize**. No campo de valor, cole o token **com o prefixo Bearer**:
   ```
   Bearer eyJ...
   ```
   Confirme (Authorize → Close). A partir daqui, todas as chamadas "Try it out" enviam o token automaticamente.

**Se falhar:** 401 = usuário/senha incorretos; 403 = usuário sem permissão ou inativo; 404 = usuário não encontrado. Anote `expiraEm` (em segundos): quando expirar, repita esta etapa para renovar.

---

## Etapa 1 — Carregar os códigos de apoio (GET, não criam nada)

Estes endpoints são seguros: apenas leem. Execute cada um (**Try it out → Execute**) e anote os códigos correspondentes aos seus resíduos. Eles alimentam a emissão.

| Endpoint | O que anotar | Onde usa na emissão |
|---|---|---|
| GET /retornaListaUnidade | `uniCodigo` da unidade de medida (kg, t, L, m³, un) | campo `uniCodigo` |
| GET /retornaListaEstadoFisico | `tieCodigo` do estado físico | campo `tieCodigo` |
| GET /retornaListaClasse | `claCodigo` da classe | campo `claCodigo` |
| GET /retornaListaAcondicionamento | `tiaCodigo` do acondicionamento | campo `tiaCodigo` |
| GET /retornaListaTratamento | `traCodigo` do tratamento | campo `traCodigo` |
| GET /retornaListaResiduo | `resCodigoIbama` do resíduo | campo `resCodigoIbama` |

Dois endpoints dependentes (rode depois de ter os códigos acima):
- **GET /retornaListaClassePorResiduo/{resCodigoIbama}** — informe o código IBAMA do resíduo no parâmetro de path; confirma quais classes são válidas para aquele resíduo.
- **GET /retornaListaAcondicionamentoPorEstadoFisico/{tieCodigo}** — informe o `tieCodigo`; confirma os acondicionamentos válidos para aquele estado físico.

**Resultado esperado em todos:** HTTP 200 com a lista. Se vier 401, seu token expirou — refaça a Etapa 0.

> Ao terminar esta etapa você terá uma "tabela de-para": para cada resíduo seu, o conjunto (`resCodigoIbama`, `uniCodigo`, `tieCodigo`, `claCodigo`, `tiaCodigo`, `traCodigo`). Guarde — é o coração da integração.

---

## Etapa 2 — Emitir um MTR de teste  **[CRIA DADO REAL]**

1. Localize **POST /salvarManifestoLote** → **Try it out**.
2. Monte o corpo (array com 1 manifesto) usando os códigos anotados. Modelo:
   ```json
   [
     {
       "possuiArmazenamentoTemporario": false,
       "nomeResponsavel": "Nome do Responsavel",
       "gerador":       { "cpfCnpj": "SEU_CNPJ", "unidade": SUA_UNIDADE },
       "transportador": { "cpfCnpj": "CNPJ_TRANSPORTADOR", "unidade": UNIDADE_TRANSP },
       "destinador":    { "cpfCnpj": "CNPJ_DESTINADOR", "unidade": UNIDADE_DEST },
       "nomeMotorista": "Motorista Teste",
       "placaVeiculo": "ABC1D23",
       "dataExpedicao": 1640995200000,
       "observacoes": "Emissao de teste de integracao",
       "tipoManifesto": 0,
       "listaManifestoResiduos": [
         {
           "resCodigoIbama": "SEU_RES",
           "marQuantidade": 100.0,
           "uniCodigo": SEU_UNICODIGO,
           "tieCodigo": SEU_TIECODIGO,
           "claCodigo": SEU_CLACODIGO,
           "tiaCodigo": SEU_TIACODIGO,
           "traCodigo": SEU_TRACODIGO,
           "marDescricaoInterna": "",
           "marCodigoInterno": ""
         }
       ]
     }
   ]
   ```
   - Ajuste `dataExpedicao` para hoje ou futuro (em milissegundos). Um valor antigo gera erro de "data anterior à atual".
   - Se o resíduo for perigoso, acrescente ao item: `marNumeroONU`, `marClasseRisco`, `marNomeEmbarque`, `marGrupoEmbalagem` (e `marDensidade` se a unidade for litro/m³).
3. **Execute.**
4. **Resultado esperado:** HTTP 200 com
   ```json
   {
     "erroNacional": false,
     "mensagemErroNacional": null,
     "respostaApiwsManifestoDTO": [
       { "codigoGerado": 12345, "manifestoNumeroNacional": "00001", "restResponseValido": true, "restResponseMensagem": "Manifesto criado com sucesso" }
     ]
   }
   ```
5. **Anote `manifestoNumeroNacional`** — você vai usá-lo nas próximas etapas.

**Erros comuns e o que significam:**
- `restResponseValido: false` com mensagem por manifesto → algum código (unidade, classe, resíduo...) não existe no sistema ou parceiro não cadastrado.
- "Token de acesso não é de um Gerador" → você autenticou com unidade que não tem perfil Gerador.
- "JSON em desacordo com o modelo" → algum campo com nome/tipo errado.

---

## Etapa 3 — Consultar o MTR emitido (GET, seguro)

1. **GET /retornaManifesto/{manNumero}** → **Try it out**.
2. No parâmetro `manNumero`, informe o número anotado (ex.: `00001`).
3. **Execute.**
4. **Resultado esperado:** HTTP 200 com `{ "erro": false, "objeto": { "manNumero": "...", ... } }` trazendo os dados completos do MTR.

Opcional — **POST /listaManifesto** (listagem paginada):
- Query: `page=0`, `size=10`.
- Corpo: `{ "dataInicial": "01-01-2026", "dataFinal": "31-01-2026", "tipoParceiro": 1 }` (datas em **dd-MM-yyyy**; ajuste para o mês corrente).

---

## Etapa 4 — Baixar o PDF do MTR (seguro)

1. **POST /downloadManifesto/{manNumero}** → **Try it out**.
2. Informe o `manNumero` → **Execute**.
3. **Resultado esperado:** HTTP 200 com retorno binário PDF. No Swagger, use o link **Download file** que aparece na resposta para salvar o arquivo e confirmar que abre corretamente.

---

## Etapa 5 — Cancelar o MTR de teste  **[REVERTE O DADO]**

Use esta etapa para "limpar" o MTR criado em produção no teste.

1. **POST /cancelarManifesto** → **Try it out**.
2. Corpo:
   ```json
   { "manNumero": "00001", "justificativa": "Cancelamento de MTR emitido para teste de integracao." }
   ```
3. **Execute.**
4. **Resultado esperado:** HTTP 200 confirmando o cancelamento.
5. Reexecute a Etapa 3 (consulta) e confira que a situação do MTR mudou para cancelado.

---

## Etapas opcionais (perfis Destinador/Gerador)

Só fazem sentido se você estiver testando os fluxos de recebimento/certificação e tiver os perfis adequados. Todas **[CRIAM DADO REAL]**.

**Receber MTR — POST /receberManifestoLote** (perfil Destinador). Corpo é um array; cada item tem `manNumero`, `dataRecebimento` (ms), `nomeResponsavelRecebimento`, e `listaManifestoResiduos` com `marQuantidadeRecebida` (e `marJustificativa` se houver divergência ou quantidade zero). Confira o Model completo no Swagger antes.

**Emitir CDF — POST /emiteCDF** (perfil Destinador, só para MTRs já recebidos):
```json
{ "listaManifestos": ["00001"], "dataEmissao": 1640995200000, "nomeResponsavel": "Responsavel Tecnico", "observacoes": "Residuos tratados conforme licenca" }
```
Anote o `cdfCodigo` retornado.

**Baixar CDF — POST /downloadCertificado/{cdfCodigo}** — param opcional `formato` = `pdf` (padrão) ou `xml`.

**Solicitar alteração de recebimento — POST /alteraRecebimento** (Destinador) e **aceitar/rejeitar — POST /aceiteAlteracaoRecebimento** (Gerador, campo `aceite` boolean). A alteração de recebimento é permitida uma única vez e o aceite é definitivo.

---

## Checklist de validação

- [ ] Etapa 0: token obtido e Authorize aplicado (200).
- [ ] Etapa 1: as 8 listas retornam 200 e a tabela de-para está anotada.
- [ ] Etapa 2: MTR emitido, `manifestoNumeroNacional` anotado.
- [ ] Etapa 3: consulta retorna os dados corretos do MTR.
- [ ] Etapa 4: PDF baixa e abre.
- [ ] Etapa 5: MTR de teste cancelado e situação confirmada.
- [ ] (Opcional) Recebimento, CDF e alteração testados nos perfis aplicáveis.

## Mapa rápido de respostas

| Código | Significado | Ação |
|---|---|---|
| 200 | Sucesso | Seguir |
| 401 | Não autenticado / token expirado | Refazer Etapa 0 |
| 403 | Sem permissão / usuário inativo | Verificar perfil/unidade |
| 404 | Recurso não encontrado | Conferir número/código informado |
| 500 | Erro interno | Revisar corpo; se persistir, contatar SINIR (sinir@mma.gov.br) |
