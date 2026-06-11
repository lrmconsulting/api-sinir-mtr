# Tabelas de Referencia — Codigos SINIR MTR Nacional

Valores reais coletados em producao via `Try it out` do Swagger. Use estes codigos para montar o corpo de `salvarManifestoLote`.

## Unidades de Medida (`uniCodigo`)
| uniCodigo | Descricao | Sigla |
|---|---|---|
| 1 | Unidade | UN |
| 2 | Quilograma | KG |
| 3 | Tonelada | TON |
| 20 | M³ | M³ |
| 21 | Litro | Lt |

## Estados Fisicos (`tieCodigo`)
| tieCodigo | Descricao |
|---|---|
| 1 | SEMISSÓLIDO |
| 2 | LÍQUIDO |
| 3 | GASOSO |
| 4 | SÓLIDO |

## Classes (`claCodigo`)
| claCodigo | Descricao | Resolucao |
|---|---|---|
| 1 | CLASSE I | NBR 10.004 |
| 2 | OUTROS | NBR 10.004 |
| 11 | CLASSE A (RCC) | Resíduos Construção Civil (RCC) |
| 12 | CLASSE B (RCC) | Resíduos Construção Civil (RCC) |
| 13 | CLASSE C (RCC) | Resíduos Construção Civil (RCC) |
| 14 | CLASSE D (RCC) | Resíduos Construção Civil (RCC) |
| 21 | GRUPO A1 (RSS) | Resíduos Serviços de Saúde (RSS) |
| 22 | GRUPO A2 (RSS) | Resíduos Serviços de Saúde (RSS) |
| 23 | GRUPO A3 (RSS) | Resíduos Serviços de Saúde (RSS) |
| 24 | GRUPO A4 (RSS) | Resíduos Serviços de Saúde (RSS) |
| 25 | GRUPO A5 (RSS) | Resíduos Serviços de Saúde (RSS) |
| 32 | GRUPO B (RSS) | Resíduos Serviços de Saúde (RSS) |
| 33 | GRUPO C (RSS) | Resíduos Serviços de Saúde (RSS) |
| 34 | GRUPO D (RSS) | Resíduos Serviços de Saúde (RSS) |
| 35 | GRUPO E (RSS) | Resíduos Serviços de Saúde (RSS) |
| 41 | GRUPO A (RSS) | Resíduos Serviços de Saúde (RSS) |
| 42 | CLASSE II B | NBR 10.004 |
| 43 | CLASSE II A | NBR 10.004 |

## Acondicionamentos (`tiaCodigo`)
| tiaCodigo | Descricao |
|---|---|
| 2 | SACO PLÁSTICO |
| 3 | CONTEINER |
| 4 | CAÇAMBA ABERTA |
| 5 | CAÇAMBA FECHADA |
| 8 | GRANEL |
| 9 | TAMBOR |
| 11 | TANQUE |
| 13 | OUTROS |
| 14 | BOMBONA PLÁSTICA |
| 21 | CAIXA |
| 22 | CAIXA DE PAPELÃO |
| 23 | CILINDRO |
| 24 | FARDO |
| 25 | PALETE |
| 26 | BIG BAG |

## Tratamentos (`traCodigo`)
| traCodigo | Descricao |
|---|---|
| 4 | Aterro Resíduos Classe I |
| 17 | Aterro Resíduos Classes  IIA e IIB |
| 23 | Tratamento de Efluentes |
| 24 | Descontaminação de Lâmpadas |
| 25 | Autoclave |
| 26 | Incineração |
| 27 | Biodigestão |
| 28 | Desmontagem de Veículos |
| 29 | Blendagem para Coprocessamento |
| 30 | Barragem de Rejeitos |
| 31 | Biometanização |
| 32 | Biorremediação |
| 33 | Desativação de Fosfina |
| 34 | Disposição em Cava de Mineração |
| 36 | Estação de Transbordo - RSU |
| 38 | Fins Didáticos/Pesquisa |
| 39 | Gaseificação |
| 40 | Microondas |
| 41 | Pilha de Estéril |
| 42 | Pirólise |
| 43 | Reciclagem |
| 44 | Rerrefino |
| 45 | Recuperação Energética |
| 46 | Triagem com Armazenamento |
| 47 | Uso Agrícola |
| 48 | Uso Alimentação Animal |
| 49 | Tratamento Térmico - outros |
| 50 | Compostagem |
| 51 | Aterro de Reservação - RCC |
| 52 | Aterro Sanitário - RSU |
| 53 | Outros |
| 60 | Coprocessamento |
| 61 | Triagem e Transbordo |
| 72 | Fertirrigação |
| 73 | Blendagem para Incineração |

## Residuos IBAMA (`resCodigoIbama`)

Total: **895 residuos**. Lista completa em [`data/residuos.json`](../data/residuos.json). Codigos com `(*)` sao residuos perigosos (exigem numero ONU, classe de risco, nome de embarque e grupo de embalagem na emissao). Amostra:

| resCodigoIbama | Descricao |
|---|---|
| 150202(*) | Absorventes, materiais filtrantes (incluindo filtros de óleo não anteriormente especificados), panos de limpeza e vestuário de proteção, contaminados por substâncias perigosas |
| 150203 | Absorventes, materiais filtrantes, panos de limpeza e vestuário de proteção não abrangidos em 15 02 02 (*) |
| 070209(*) | Absorventes usados e tortas de filtro halogenados |
| 070409(*) | Absorventes usados e tortas de filtro halogenados |
| 070109(*) | Absorventes usados e tortas de filtro halogenados |
| 070309(*) | Absorventes usados e tortas de filtro halogenados |
| 070709(*) | Absorventes usados e tortas de filtro halogenados e halogenados |
| 070609(*) | Absorventes usados e tortas de filtro halogenados e halogenados |
| 070510(*) | Absorventes usados e tortas de filtro halogenados e não halogenados |
| 060102(*) | Acido clorídrico |
| 060103(*) | Acido fluorídrico |
| 060104(*) | Acido fosfórico e acido fosforoso |
| 060105(*) | Acido nítrico e acido nitroso |
| 200114(*) | Ácidos |
| 110105(*) | Ácidos de decapagem |

> **Pendente:** `/retornaListaClassePorResiduo/{resCodigoIbama}` nao foi coletado — depende de cada um dos 895 codigos. Veja `scripts/coletar_classes_por_residuo.py` para gerar este mapeamento.
