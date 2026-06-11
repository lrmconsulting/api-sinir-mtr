# SINIR MTR Nacional — Integração

Especificação consolidada, coleção de testes e dados de referência para integrar com a **API Web Service do SINIR MTR Nacional** (emissão e consulta de Manifesto de Transporte de Resíduos — MTR).

Este repositório reúne, em um só lugar, tudo o que foi levantado sobre a API: a especificação OpenAPI, uma coleção Postman pronta, um roteiro de testes manuais via Swagger e os códigos de referência (classes, tratamentos, resíduos, etc.) coletados diretamente do ambiente de produção.

## Escopo

Cobre os estados atendidos **diretamente pelo SINIR Nacional**. Os estados com sistema próprio (SP, RJ, SC, MG, RS, ES e GO) não são alvo desta integração — exigem APIs estaduais distintas.

## Conteúdo

| Caminho | Descrição |
|---|---|
| `openapi.yaml` / `openapi.json` | Especificação OpenAPI 3.0 consolidada (fonte da verdade da API). |
| `postman/` | Coleção e environment do Postman para testar os endpoints. |
| `docs/Roteiro_Testes_Swagger_SINIR.md` | Roteiro passo a passo de testes via "Try it out" do Swagger. |
| `docs/TABELAS_REFERENCIA.md` | Tabelas legíveis com os códigos reais (unidade, classe, tratamento, etc.). |
| `data/*.json` | Dados brutos das listas de apoio coletados em produção. |
| `scripts/` | Utilitários (ex.: coleta do mapeamento classe-por-resíduo, ainda pendente). |

## Ambientes

- **Produção:** `https://admin.sinir.gov.br/api` — Swagger em `https://admin.sinir.gov.br/api/swagger-ui.html`
- **Homologação:** a URL pós-migração gov.br precisa ser confirmada com o SINIR (sinir@mma.gov.br). A API declara suportar homologação, mas o endereço não está publicado.

## Autenticação (resumo)

`POST /autenticar` (ou `/gettoken`) com `{ cpfCnpj, senha, unidade }`. A resposta traz `objeto.token` e `objeto.expiraEm` (segundos). Envie o token em todas as demais chamadas no header `Authorization: Bearer <token>` e renove antes de expirar.

## Por onde começar

1. Importe `postman/` no Postman, ou abra o Swagger de produção.
2. Siga `docs/Roteiro_Testes_Swagger_SINIR.md` na ordem (autenticar → listas → emitir → consultar → baixar → cancelar).
3. Use `docs/TABELAS_REFERENCIA.md` para preencher os códigos do corpo de emissão.

## Convenções importantes da API

- CPF/CNPJ sempre **apenas números**.
- `dataExpedicao` e `dataRecebimento`: **timestamp Unix em milissegundos**.
- Datas de filtro em `/listaManifesto`: formato `dd-MM-yyyy`.
- `marDensidade` obrigatório quando a unidade for Litro (`uniCodigo` 21) ou M³ (`uniCodigo` 20).
- Resíduos perigosos (código IBAMA com `(*)`) exigem `marNumeroONU`, `marClasseRisco`, `marNomeEmbarque` e `marGrupoEmbalagem`.
- Envelope de resposta padrão das listas: `{ erro, mensagem, objetoResposta, totalRecords }`.

## Pendências conhecidas

- **`/retornaListaClassePorResiduo/{resCodigoIbama}`**: não coletado. Depende de cada um dos 895 códigos de resíduo. Ver `scripts/coletar_classes_por_residuo.py`.
- **Homologação**: confirmar URL e processo de cadastro de unidade de teste com o SINIR.

## Aviso

Dados de referência coletados em produção em junho de 2026; as listas do SINIR podem mudar. Recoletar periodicamente. Este repositório não contém credenciais — veja `.env.example`.
