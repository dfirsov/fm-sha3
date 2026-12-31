# EasyCrypt to Lean declaration map

Use the file headings and source line numbers to navigate the
[EasyCrypt proof](https://gitlab.com/easycrypt/sha3/-/tree/4315ef7/proof).
The last section covers the shared switching theory in the pinned Gaudí package.
Unless fully qualified, Lean names are relative to the namespace above each
table. An EasyCrypt section need not introduce a namespace in Lean.

Repeated Lean targets indicate a shared proof or definition. An omitted
entry has no separate Lean declaration. The [E numbers](Exceptions.md)
explain differences in representation or assumptions. The
[declaration report](../../scripts/ec_fidelity.py) reads the tables and
checks the Lean targets of `lemma`, `equiv`, `hoare` and `phoare` rows, including
local forms. Give one exact name per proof row or mark the row `omitted`.
Use `--check` to reject unresolved targets. The report does not compare
theorem statements.

## `proof/Common.ec`

Lean: `SHA3/Common.lean`, namespace `GaudisCrypt.SHA3.Common`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 11 | op | `r` |  | `r` | declaration |
| 12 | op | `c` |  | `c` | declaration |
| 16 | lemma | `gt0_r` |  | `gt0_r` | proof |
| 19 | lemma | `ge0_r` |  | `ge0_r` | proof |
| 22 | lemma | `ge0_c` |  | `ge0_c` | proof |
| 26 | clone export | `BitWord` |  | `Capacity` | specialization |
| 36 | clone export | `BitWord` |  | `Block` | specialization |
| 46 | op | `cdistr` |  | `cdistr` | declaration |
| 47 | op | `bdistr` |  | `bdistr` | declaration |
| 52 | lemma | `dvdz_close` |  | `dvdz_close` | proof |
| 67 | lemma | `chunk_nil'` |  | `chunk_nil'` | proof |
| 70 | lemma | `chunk_sing'` |  | `chunk_sing'` | proof |
| 78 | lemma | `b0P` |  | `b0P` | proof |
| 85 | lemma | `bits2w_inj_eq` |  | `bits2w_inj_eq` | proof |
| 89 | lemma | `last_drop_all_but_last` |  | `last_drop_all_but_last` | proof |
| 102 | clone export | `PRP` |  | `PRPt` | clone |
| 105 | clone export | `StrongPRP` |  | `PRPSec` | clone |
| 107 | clone export | `RP` |  | `Perm` | clone |
| 119 | lemma | `needed_blocks0` |  | `needed_blocks0` | proof |
| 124 | lemma | `needed_blocks_non_pos` |  | `needed_blocks_non_pos` | proof |
| 133 | lemma | `needed_blocks_suff` |  | `needed_blocks_suff` | proof |
| 142 | lemma | `needed_blocks_correct` |  | `needed_blocks_correct` | proof |
| 156 | lemma | `needed_blocks_prod_r` |  | `needed_blocks_prod_r` | proof |
| 163 | lemma | `needed_blocks_eq_div_r` |  | `needed_blocks_eq_div_r` | proof |
| 181 | lemma | `needed_blocks_succ_eq_div_r` |  | `needed_blocks_succ_eq_div_r` | proof |
| 211 | lemma | `needed_blocks_rel_div_r` |  | `needed_blocks_rel_div_r` | proof |
| 221 | op | `num0` |  | `num0` | declaration |
| 223 | op | `mkpad` |  | `mkpad` | declaration |
| 225 | op | `pad` |  | `pad` | declaration |
| 227 | op | `unpad` |  | `unpad` | declaration |
| 234 | lemma | `rev_mkpad` |  | `rev_mkpad` | proof |
| 237 | lemma | `last_mkpad` |  | `last_mkpad` | proof |
| 240 | lemma | `head_mkpad` |  | `head_mkpad` | proof |
| 243 | lemma | `last_pad` |  | `last_pad` | proof |
| 246 | lemma | `size_mkpad` |  | `size_mkpad` | proof |
| 252 | lemma | `size_pad_equiv` |  | `size_pad_equiv` | proof |
| 259 | lemma | `size_padE` |  | `size_padE` | proof |
| 263 | lemma | `size_pad` |  | `size_pad` | proof |
| 267 | lemma | `size_pad_dvd_r` |  | `size_pad_dvd_r` | proof |
| 270 | lemma | `dvd_r_num0` |  | `dvd_r_num0` | proof |
| 273 | lemma | `num0_ge0` |  | `num0_ge0` | proof |
| 276 | lemma | `num0_ltr` |  | `num0_ltr` | proof |
| 279 | lemma | `index_true_behead_mkpad` |  | `index_true_behead_mkpad` | proof |
| 286 | lemma | `padE` |  | `padE` | proof |
| 294 | lemma | `padK` |  | `padK` | proof |
| 315 | lemma | `unpadK` |  | `unpadK` | proof |
| 342 | inductive | `unpad_spec` |  | `unpad_spec` | declaration |
| 348 | lemma | `unpadP` |  | `unpadP` | proof |
| 361 | op | `chunk` |  | `chunk` | declaration |
| 363 | lemma | `size_chunk` |  | `size_chunk` | proof |
| 366 | lemma | `in_chunk_size` |  | `in_chunk_size` | proof |
| 369 | lemma | `chunkK` |  | `chunkK` | proof |
| 372 | lemma | `chunk_nil` |  | `chunk_nil` | proof |
| 375 | lemma | `chunk_sing` |  | `chunk_sing` | proof |
| 378 | lemma | `chunk_cat` |  | `chunk_cat` | proof |
| 382 | lemma | `chunk_padK` |  | `chunk_padK` | proof |
| 385 | lemma | `flattenK` |  | `flattenK` | proof |
| 391 | op | `blocks2bits` |  | `blocks2bits` | declaration |
| 393 | lemma | `blocks2bits_nil` |  | `blocks2bits_nil` | proof |
| 396 | lemma | `blocks2bits_sing` |  | `blocks2bits_sing` | proof |
| 399 | lemma | `blocks2bits_cat` |  | `blocks2bits_cat` | proof |
| 403 | lemma | `size_blocks2bits` |  | `size_blocks2bits` | proof |
| 411 | lemma | `size_blocks2bits_dvd_r` |  | `size_blocks2bits_dvd_r` | proof |
| 414 | op | `bits2blocks` |  | `bits2blocks` | declaration |
| 416 | lemma | `bits2blocks_nil` |  | `bits2blocks_nil` | proof |
| 419 | lemma | `bits2blocks_sing` |  | `bits2blocks_sing` | proof |
| 423 | lemma | `bits2blocks_cat` |  | `bits2blocks_cat` | proof |
| 430 | lemma | `blocks2bitsK` |  | `blocks2bitsK` | proof |
| 438 | lemma | `bits2blocksK` |  | `bits2blocksK` | proof |
| 454 | op | `pad2blocks` |  | `pad2blocks` | declaration |
| 455 | op | `unpad_blocks` |  | `unpad_blocks` | declaration |
| 457 | lemma | `pad2blocksK` |  | `pad2blocksK` | proof |
| 463 | lemma | `unpadBlocksK` |  | `unpadBlocksK` | proof |
| 476 | lemma | `pad2blocks_inj` |  | `pad2blocks_inj` | proof |
| 481 | lemma | `size_pad2blocks` |  | `size_pad2blocks` | proof |
| 492 | op | `extend` |  | `extend` | declaration |
| 495 | op | `strip` |  | `strip` | declaration |
| 499 | lemma | `strip_ge0` |  | `strip_ge0` | proof |
| 503 | lemma | `extendK` |  | `extendK` | proof |
| 521 | lemma | `stripK` |  | `stripK` | proof |
| 545 | op | `valid_toplevel` |  | `valid_toplevel` | declaration |
| 549 | op | `valid_block` |  | `valid_block` | declaration |
| 551 | lemma | `valid_pad2blocks` |  | `valid_pad2blocks` | proof |
| 557 | inductive | `valid_block_spec` |  | `valid_block_spec` | declaration |
| 562 | lemma | `valid_blockP` |  | `valid_blockP` | proof |
| 575 | lemma | `valid_block_ends_not_b0` |  | `valid_block_ends_not_b0` | proof |
| 598 | inductive | `valid_block_struct_spec` |  | `valid_block_struct_spec` | declaration |
| 608 | lemma | `valid_block_structP` |  | `valid_block_structP` | proof |
| 718 | op | `valid_absorb` |  | `valid_absorb` | declaration |
| 720 | inductive | `valid_absorb_spec` |  | `valid_absorb_spec` | declaration |
| 726 | lemma | `valid_absorbP` |  | `valid_absorbP` | proof |

## `proof/Indifferentiability.eca`

Lean: `SHA3/Indifferentiability.lean`, namespace `GaudisCrypt.SHA3.Indifferentiability`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 2 | type | `p` |  | `p` | declaration |
| 4 | module type | `PRIMITIVE` |  | `PRIMITIVE` | declaration |
| 10 | module type | `DPRIMITIVE` |  | `DPRIMITIVE` | declaration |
| 16 | type | `f_in`, `f_out` |  | `f_in`, `f_out` | declaration |
| 18 | module type | `FUNCTIONALITY` |  | `FUNCTIONALITY` | declaration |
| 23 | module type | `DFUNCTIONALITY` |  | `DFUNCTIONALITY` | declaration |
| 33 | module type | `CONSTRUCTION` |  | `CONSTRUCTION` | declaration |
| 38 | module type | `SIMULATOR` |  | `SIMULATOR` | declaration |
| 44 | module type | `DISTINGUISHER` |  | `DISTINGUISHER` | declaration |
| 48 | module | `Indif` |  | `Indif` | declaration |
| 60 | module | `GReal` |  | `GReal` | declaration |
| 61 | module | `GIdeal` |  | `GIdeal` | declaration |

## `proof/OptionIndifferentiability.eca`

Lean: `SHA3/OptionIndifferentiability.lean`, namespace `GaudisCrypt.SHA3.OptionIndifferentiability`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 2 | type | `p` |  | `p` | declaration |
| 4 | module type | `OPRIMITIVE` |  | `OPRIMITIVE` | declaration |
| 10 | module type | `ODPRIMITIVE` |  | `ODPRIMITIVE` | declaration |
| 16 | type | `f_in`, `f_out` |  | `f_in`, `f_out` | declaration |
| 18 | module type | `OFUNCTIONALITY` |  | `OFUNCTIONALITY` | declaration |
| 23 | module type | `ODFUNCTIONALITY` |  | `ODFUNCTIONALITY` | declaration |
| 33 | module type | `OCONSTRUCTION` |  | `OCONSTRUCTION` | declaration |
| 38 | module type | `OSIMULATOR` |  | `OSIMULATOR` | declaration |
| 44 | module type | `ODISTINGUISHER` |  | `ODISTINGUISHER` | declaration |
| 48 | module | `OIndif` |  | `OIndif` | declaration |
| 60 | module | `OGReal` |  | `OGReal` | declaration |
| 61 | module | `OGIdeal` |  | `OGIdeal` | declaration |

## `proof/IRO.eca`

Lean: `SHA3/IRO.lean`, namespace `GaudisCrypt.SHA3.IRO`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 8 | type | `to`, `from` |  | `«to»`, `«from»` | declaration |
| 10 | op | `valid` |  | `valid` | declaration |
| 11 | op | `dto` |  | `dto` | declaration |
| 13 | module type | `IRO` |  | `IRO_T` | declaration (exc E3) |
| 20 | pred | `prefix_closed` |  | `prefix_closed` | declaration |
| 26 | pred | `prefix_closed'` |  | `prefix_closed'` | declaration |
| 32 | lemma | `prefix_closed_equiv` |  | `prefix_closed_equiv` | proof |
| 37 | module | `IRO` |  | `IRO` | declaration |
| 73 | module | `IRO'` |  | `IRO'` | declaration |

## `proof/smart_counter/SLCommon.ec`

Lean: `SHA3/SmartCounter/SLCommonCore.lean`, namespace `GaudisCrypt.SHA3.SLCommon`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 17 | type | `state` |  | `state` | declaration |
| 18 | op | `dstate` |  | `dstate` | declaration |
| 29 | op | `max_size` |  | `max_size` | declaration |
| 32 | clone export | `Tuple` |  | `TupleBl` | specialization |
| 37 | op | `bl_enum` |  | `bl_enum` | declaration |
| 38 | op | `bl_univ` |  | `bl_univ` | declaration |
| 84 | clone export | `DProd.ProdSampling` |  | `Sample2` | specialization |
| 91 | op | `incl` |  | `incl` | declaration |
| 97 | type | `handle` |  | `handle` | declaration |
| 99 | type | `hstate` |  | `hstate` | declaration |
| 101 | type | `ccapacity` |  | `ccapacity` | declaration |
| 103 | type | `smap` |  | `smap` | declaration |
| 104 | type | `hsmap` |  | `hsmap` | declaration |
| 105 | type | `handles` |  | `handles` | declaration |
| 107 | pred | `is_pre_permutation` |  | `is_pre_permutation` | declaration |
| 111 | lemma | `half_permutation_set` |  | `half_permutation_set` | proof |
| 122 | lemma | `pre_permutation_set` |  | `pre_permutation_set` | proof |
| 131 | op | `step_hpath` |  | `step_hpath` | declaration |
| 138 | op | `build_hpath` |  | `build_hpath` | declaration |
| 141 | inductive | `build_hpath_spec` |  | `build_hpath_spec` | declaration |
| 149 | lemma | `build_hpathP` |  | `build_hpathP` | proof |
| 169 | lemma | `build_hpath_map0` |  | `build_hpath_map0` | proof |
| 177 | theory | `Prefix` | theory Prefix | `Prefix` | declaration |
| 179 | op | `prefix` | theory Prefix | `Prefix.«prefix»` | declaration |
| 185 | lemma | `prefix0s` | theory Prefix | `Prefix.prefix0s` | proof |
| 188 | lemma | `prefixs0` | theory Prefix | `Prefix.prefixs0` | proof |
| 191 | lemma | `prefix_eq` | theory Prefix | `Prefix.prefix_eq` | proof |
| 195 | lemma | `prefixC` | theory Prefix | `Prefix.prefixC` | proof |
| 203 | lemma | `prefix_ge0` | theory Prefix | `Prefix.prefix_ge0` | proof |
| 211 | lemma | `prefix_sizel` | theory Prefix | `Prefix.prefix_sizel` | proof |
| 219 | lemma | `prefix_sizer` | theory Prefix | `Prefix.prefix_sizer` | proof |
| 225 | lemma | `prefix_take` | theory Prefix | `Prefix.prefix_take` | proof |
| 234 | lemma | `take_take` | theory Prefix | `Prefix.take_take` | proof |
| 250 | lemma | `prefix_take_leq` | theory Prefix | `Prefix.prefix_take_leq` | proof |
| 257 | lemma | `prefix_nth` | theory Prefix | `Prefix.prefix_nth` | proof |
| 268 | op | `max_prefix` | theory Prefix | `Prefix.max_prefix` | declaration |
| 274 | op | `get_max_prefix` | theory Prefix | `Prefix.get_max_prefix` | declaration |
| 278 | pred | `prefix_inv` | theory Prefix | `Prefix.prefix_inv` | declaration |
| 289 | pred | `all_prefixes` | theory Prefix | `Prefix.all_prefixes` | declaration |
| 292 | lemma | `aux_mem_get_max_prefix` | theory Prefix | `Prefix.aux_mem_get_max_prefix` | proof |
| 301 | lemma | `mem_get_max_prefix` | theory Prefix | `Prefix.mem_get_max_prefix` | proof |
| 308 | lemma | `take_get_max_prefix` | theory Prefix | `Prefix.take_get_max_prefix` | proof |
| 317 | lemma | `take_get_max_prefix2` | theory Prefix | `Prefix.take_get_max_prefix2` | proof |
| 328 | lemma | `prefix_cat` | theory Prefix | `Prefix.prefix_cat` | proof |
| 332 | lemma | `prefix_leq_take` | theory Prefix | `Prefix.prefix_leq_take` | proof |
| 342 | lemma | `prefix0` | theory Prefix | `Prefix.prefix0` | proof |
| 350 | lemma | `head_nth0` | theory Prefix | `Prefix.head_nth0` | proof |
| 353 | lemma | `get_prefix` | theory Prefix | `Prefix.get_prefix` | proof |
| 386 | lemma | `get_max_prefix_leq` | theory Prefix | `Prefix.get_max_prefix_leq` | proof |
| 390 | lemma | `get_max_prefix_is_max` | theory Prefix | `Prefix.get_max_prefix_is_max` | proof |
| 397 | lemma | `get_max_prefix_max` | theory Prefix | `Prefix.get_max_prefix_max` | proof |
| 402 | lemma | `all_take_in` | theory Prefix | `Prefix.all_take_in` | proof |
| 416 | lemma | `prefix_inv_leq` | theory Prefix | `Prefix.prefix_inv_leq` | proof |
| 434 | lemma | `max_prefix_eq` | theory Prefix | `Prefix.max_prefix_eq` | proof |
| 440 | lemma | `prefix_max_prefix_eq_size` | theory Prefix | `Prefix.prefix_max_prefix_eq_size` | proof |
| 456 | lemma | `prefix_get_max_prefix_eq_size` | theory Prefix | `Prefix.prefix_get_max_prefix_eq_size` | proof |
| 463 | lemma | `get_max_prefix_exists` | theory Prefix | `Prefix.get_max_prefix_exists` | proof |
| 473 | lemma | `prefix_geq` | theory Prefix | `Prefix.prefix_geq` | proof |
| 482 | lemma | `prefix_take_prefix` | theory Prefix | `Prefix.prefix_take_prefix` | proof |
| 491 | lemma | `prefix_leq_prefix_cat` | theory Prefix | `Prefix.prefix_leq_prefix_cat` | proof |
| 498 | lemma | `prefix_take_leq_prefix` | theory Prefix | `Prefix.prefix_take_leq_prefix` | proof |
| 506 | lemma | `prefix_take_geq_prefix` | theory Prefix | `Prefix.prefix_take_geq_prefix` | proof |
| 519 | lemma | `get_max_prefix_take` | theory Prefix | `Prefix.get_max_prefix_take` | proof |
| 534 | lemma | `drop_prefix_neq` | theory Prefix | `Prefix.drop_prefix_neq` | proof |
| 541 | lemma | `prefix_prefix_prefix` | theory Prefix | `Prefix.prefix_prefix_prefix` | proof |
| 548 | lemma | `prefix_lt_size` | theory Prefix | `Prefix.prefix_lt_size` | proof |
| 574 | lemma | `asfadst` | theory Prefix | `Prefix.asfadst` | proof |
| 589 | lemma | `prefix_exchange_prefix_inv` | theory Prefix | `Prefix.prefix_exchange_prefix_inv` | proof |
| 606 | lemma | `prefix_inv_nil` | theory Prefix | `Prefix.prefix_inv_nil` | proof |
| 616 | lemma | `aux_prefix_exchange` | theory Prefix | `Prefix.aux_prefix_exchange` | proof |
| 634 | lemma | `prefix_exchange` | theory Prefix | `Prefix.prefix_exchange` | proof |
| 654 | pred | `all_prefixes_fset` | theory Prefix | `Prefix.all_prefixes_fset` | declaration |
| 657 | pred | `inv_prefix_block` | theory Prefix | `Prefix.inv_prefix_block` | declaration |
| 664 | lemma | `prefix_gt0_mem` | theory Prefix | `Prefix.prefix_gt0_mem` | proof |
| 673 | lemma | `inv_prefix_block_mem_take` | theory Prefix | `Prefix.inv_prefix_block_mem_take` | proof |
| 686 | lemma | `prefix_cat_leq_prefix_size` | theory Prefix | `Prefix.prefix_cat_leq_prefix_size` | proof |
| 694 | lemma | `prefix_cat1` | theory Prefix | `Prefix.prefix_cat1` | proof |
| 707 | lemma | `prefix_leq_prefix_cat_size` | theory Prefix | `Prefix.prefix_leq_prefix_cat_size` | proof |
| 753 | lemma | `diff_size_prefix_leq_cat` | theory Prefix | `Prefix.diff_size_prefix_leq_cat` | proof |
| 787 | pred | `invm` | theory Prefix | `Prefix.invm` | declaration |
| 790 | lemma | `invm_set` | theory Prefix | `Prefix.invm_set` | proof |
| 1014 | op | `hinv` |  | `hinv` | declaration |
| 1017 | op | `hinvK` |  | `hinvK` | declaration |
| 1020 | op | `huniq` |  | `huniq` | declaration |
| 1026 | lemma | `hinvP` |  | `hinvP` | proof |
| 1036 | lemma | `huniq_hinv` |  | `huniq_hinv` | proof |
| 1048 | lemma | `hinvKP` |  | `hinvKP` | proof |
| 1058 | lemma | `huniq_hinvK` |  | `huniq_hinvK` | proof |
| 1065 | lemma | `huniq_hinvK_h` |  | `huniq_hinvK_h` | proof |

Lean: `SHA3/SmartCounter/SLCommon.lean`, namespace `GaudisCrypt.SHA3.SLCommon`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 20 | clone include | `Indifferentiability` |  | `Indifferentiability` | included |
| 43 | clone import | `FullRO` |  | `F` | clone |
| 51 | module | `Redo` |  | `Redo` | declaration |
| 60 | module | `SqueezelessSponge` |  | `SqueezelessSponge` | declaration |
| 807 | module | `C` |  | `C` | declaration |
| 816 | module | `PC` |  | `PC` | declaration |
| 839 | module | `DPRestr` |  | `DPRestr` | declaration |
| 861 | module | `PRestr` |  | `PRestr` | declaration |
| 874 | module | `FC` |  | `FC` | declaration |
| 893 | module | `DFRestr` |  | `DFRestr` | declaration |
| 910 | module | `FRestr` |  | `FRestr` | declaration |
| 923 | module | `DRestr` |  | `DRestr` | declaration |
| 932 | lemma | `rp_ll` |  | `rp_ll` | proof |
| 935 | lemma | `rpi_ll` |  | `rpi_ll` | proof |
| 938 | lemma | `rf_ll` |  | `rf_ll` | proof |
| 941 | lemma | `DRestr_ll` |  | `DRestr_ll` | proof |
| 957 | declare module | `F` | section RESTR | `F` | parameter |
| 958 | declare module | `P` | section RESTR | `P` | parameter |
| 959 | declare module | `D` | section RESTR | `D` | parameter |
| 961 | lemma | `swap_restr` | section RESTR | `swap_restr` | proof |
| 974 | declare module | `P` | section COUNT | `P` | parameter |
| 975 | declare module | `CO` | section COUNT | `CO` | parameter |
| 976 | declare module | `D` | section COUNT | `D` | parameter |
| 978 | declare axiom | `f_ll` | section COUNT | `f_ll` | parameter |
| 979 | declare axiom | `fi_ll` | section COUNT | `fi_ll` | parameter |
| 981 | declare axiom | `CO_ll` | section COUNT | `CO_ll` | parameter |
| 983 | declare axiom | `D_ll` | section COUNT | `D_ll` | parameter |
| 987 | lemma | `Pr_restr` | section COUNT | `Pr_restr` | proof |
| 1073 | module | `GReal` |  | `GReal` | declaration |

## `proof/smart_counter/ConcreteF.eca`

Lean: `SHA3/SmartCounter/ConcreteF.lean`, namespace `GaudisCrypt.SHA3.ConcreteF`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 8 | module | `PF` |  | `PF` | declaration |
| 42 | module | `CF` |  | `CF` | declaration |
| 45 | declare module | `D` |  | `D` | parameter |
| 47 | declare axiom | `D_ll` |  | `D_ll` | parameter |
| 51 | local module | `GReal'` |  | `GReal'` | declaration |
| 53 | local clone import | `Strong_RP_RF` |  | `Switching` | clone |
| 77 | lemma | `size_behead` |  | `size_behead` | proof |
| 80 | local module | `D'` |  | `D'` | declaration |
| 88 | local lemma | `DoubleBounding` |  | `DoubleBounding` | proof |
| 220 | local clone import | `ProdSampling` |  | — | omitted |
| 224 | lemma | `Real_Concrete` |  | `Real_Concrete` | proof (exc E6, E14) |

## `proof/smart_counter/Handle.eca`

Lean: `SHA3/SmartCounter/Handle.lean`, namespace `GaudisCrypt.SHA3.Handle`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 10 | clone export | `PROM.FullRO` |  | `ROhandle` | clone |
| 18 | clone export | `ConcreteF` |  | `ConcreteF1` | clone |
| 20 | module | `G1` |  | `G1` | declaration |
| 27 | module | `M` | module G1 | `G1.M` | declaration |
| 58 | module | `S` | module G1 | `G1.S` | declaration |
| 179 | inductive | `m_mh` |  | `m_mh` | declaration |
| 195 | inductive | `m_p` |  | `m_p` | declaration |
| 210 | inductive | `ro_p` |  | `ro_p` | declaration |
| 214 | inductive | `mh_spec` |  | `mh_spec` | declaration |
| 237 | inductive | `pi_spec` |  | `pi_spec` | declaration |
| 245 | inductive | `hs_spec` |  | `hs_spec` | declaration |
| 251 | inductive | `inv_spec` |  | `inv_spec` | declaration |
| 255 | inductive | `INV_CF_G1` |  | `INV_CF_G1` | declaration |
| 272 | lemma | `m_mh_of_INV` |  | `m_mh_of_INV` | proof |
| 281 | lemma | `mi_mhi_of_INV` |  | `mi_mhi_of_INV` | proof |
| 290 | lemma | `incl_of_INV` |  | `incl_of_INV` | proof |
| 299 | lemma | `incli_of_INV` |  | `incli_of_INV` | proof |
| 308 | lemma | `mh_of_INV` |  | `mh_of_INV` | proof |
| 316 | lemma | `pi_of_INV` |  | `pi_of_INV` | proof |
| 324 | lemma | `hs_of_INV` |  | `hs_of_INV` | proof |
| 332 | lemma | `inv_of_INV` |  | `inv_of_INV` | proof |
| 338 | lemma | `invG_of_INV` |  | `invG_of_INV` | proof |
| 348 | lemma | `m_p_of_INV` |  | `m_p_of_INV` | proof |
| 353 | lemma | `all_prefixes_of_m_p` |  | `all_prefixes_of_m_p` | proof |
| 364 | lemma | `all_prefixes_of_INV` |  | `all_prefixes_of_INV` | proof |
| 375 | lemma | `ch_gt0` |  | `ch_gt0` | proof |
| 378 | lemma | `ch_neq0` |  | `ch_neq0` | proof |
| 381 | lemma | `ch_notdomE_hs` |  | `ch_notdomE_hs` | proof |
| 386 | lemma | `Sch_notdomE_hs` |  | `Sch_notdomE_hs` | proof |
| 391 | lemma | `ch_notdomE2_mh` |  | `ch_notdomE2_mh` | proof |
| 401 | lemma | `Sch_notdomE2_mh` |  | `Sch_notdomE2_mh` | proof |
| 411 | lemma | `dom_hs_neq_ch` |  | `dom_hs_neq_ch` | proof |
| 417 | lemma | `dom_hs_neq_Sch` |  | `dom_hs_neq_Sch` | proof |
| 423 | lemma | `notin_m_notin_mh` |  | `notin_m_notin_mh` | proof |
| 433 | lemma | `notin_m_notin_Gm` |  | `notin_m_notin_Gm` | proof |
| 439 | lemma | `notin_hs_notdomE2_mh` |  | `notin_hs_notdomE2_mh` | proof |
| 449 | lemma | `m_mh_addh` |  | `m_mh_addh` | proof |
| 465 | lemma | `m_mh_updh` |  | `m_mh_updh` | proof |
| 487 | lemma | `m_mh_addh_addm` |  | `m_mh_addh_addm` | proof |
| 508 | lemma | `mi_mhi_addh_addmi` |  | `mi_mhi_addh_addmi` | proof |
| 529 | lemma | `inv_mh_inv_Pm` |  | `inv_mh_inv_Pm` | proof |
| 544 | lemma | `inv_incl_none` |  | `inv_incl_none` | proof |
| 563 | lemma | `huniq_addh` |  | `huniq_addh` | proof |
| 576 | lemma | `hs_addh` |  | `hs_addh` | proof |
| 591 | lemma | `hs_updh` |  | `hs_updh` | proof |
| 610 | lemma | `mh_addh` |  | `mh_addh` | proof |
| 623 | lemma | `inv_addm` |  | `inv_addm` | proof |
| 637 | lemma | `incl_addm` |  | `incl_addm` | proof |
| 643 | op | `getflag` |  | `getflag` | declaration |
| 646 | lemma | `getflagP_none` |  | `getflagP_none` | proof |
| 650 | lemma | `getflagP_some` |  | `getflagP_some` | proof |
| 666 | lemma | `build_hpath_prefix` |  | `build_hpath_prefix` | proof |
| 676 | lemma | `build_hpath_up` |  | `build_hpath_up` | proof |
| 688 | lemma | `build_hpath_down` |  | `build_hpath_down` | proof |
| 702 | lemma | `known_path_uniq` |  | `known_path_uniq` | proof |
| 716 | lemma | `path_split` |  | `path_split` | proof |
| 742 | lemma | `lemma1` |  | `lemma1` | proof |
| 849 | lemma | `lemma1'` |  | `lemma1'` | proof |
| 955 | lemma | `lemma2` |  | `lemma2` | proof |
| 1053 | lemma | `lemma2'` |  | `lemma2'` | proof |
| 1165 | lemma | `lemma3` |  | `lemma3` | proof |
| 1247 | lemma | `m_mh_None` |  | `m_mh_None` | proof |
| 1257 | lemma | `build_hpath_None` |  | `build_hpath_None` | proof |
| 1261 | lemma | `build_hpath_upd_ch` |  | `build_hpath_upd_ch` | proof |
| 1282 | lemma | `build_hpath_up_None` |  | `build_hpath_up_None` | proof |
| 1309 | lemma | `build_hpath_upd_ch_iff` |  | `build_hpath_upd_ch_iff` | proof |
| 1326 | lemma | `lemma4` |  | `lemma4` | proof |
| 1349 | equiv | `eq_fi` |  | `eq_fi` | proof |
| 1488 | equiv | `eq_f` |  | `eq_f` | proof |
| 1815 | lemma | `head_nth` |  | `head_nth` | proof |
| 1818 | lemma | `drop_add` |  | `drop_add` | proof |
| 1824 | lemma | `behead_drop` |  | `behead_drop` | proof |
| 1827 | lemma | `incl_upd_nin` |  | `incl_upd_nin` | proof |
| 1836 | lemma | `lemma5` |  | `lemma5` | proof |
| 1863 | lemma | `lemma5'` |  | `lemma5'` | proof |
| 1895 | equiv | `PFf_Cf` |  | `PFf_Cf` | proof |
| 2589 | declare module | `D` | section AUX | `D` | parameter |
| 2591 | declare axiom | `D_ll` | section AUX | `D_ll` | parameter |
| 2595 | equiv | `CF_G1` | section AUX | `CF_G1` | proof (exc E14) |
| 2697 | declare module | `D` |  | `D` | parameter |
| 2699 | declare axiom | `D_ll` |  | `D_ll` | parameter |
| 2703 | lemma | `Real_G1` |  | `Real_G1` | proof (exc E14) |

## `proof/smart_counter/Gcol.eca`

Lean: `SHA3/SmartCounter/Gcol.lean`, namespace `GaudisCrypt.SHA3.Gcol`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 9 | clone export | `Handle` |  | `Handle0` | clone |
| 14 | lemma | `c_gt0r` |  | `c_gt0r` | proof |
| 17 | lemma | `c_ge0r` |  | `c_ge0r` | proof |
| 20 | lemma | `eps_ge0` |  | — | omitted |
| 27 | declare module | `D` | section PROOF | `D` | parameter |
| 29 | declare axiom | `D_ll` | section PROOF | `D_ll` | parameter |
| 33 | local module | `Gcol` | section PROOF | `Gcol` | declaration |
| 49 | module | `M` | section PROOF | `Gcol.M` | declaration |
| 78 | module | `S` | section PROOF | `Gcol.S` | declaration |
| 181 | lemma | `card_rng_set` | section PROOF | `card_rng_set` | proof |
| 190 | lemma | `hinv_image` | section PROOF | `hinv_image` | proof |
| 199 | local lemma | `Pr_col` | section PROOF | `Pr_col` | proof |
| 220 | local equiv | `G1_col` | section PROOF | `G1_col` | proof |
| 348 | lemma | `Pr_G1col` | section PROOF | `Pr_G1col` | proof |

## `proof/smart_counter/Gext.eca`

Lean: `SHA3/SmartCounter/Gext.lean`, namespace `GaudisCrypt.SHA3.Gext`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 9 | clone export | `Gcol` |  | `Gcol0` | clone |
| 11 | op | `bad_ext` |  | `bad_ext` | declaration |
| 15 | op | `hinvc` |  | `hinvc` | declaration |
| 18 | module | `G2` |  | `G2` | declaration |
| 20 | module | `M` |  | `G2.M` | declaration |
| 48 | module | `S` |  | `G2.S` | declaration |
| 156 | clone include | `EagerCore` |  | `Eager` | clone |
| 160 | declare module | `D` |  | `D` | parameter |
| 162 | op | `inv_ext` |  | `inv_ext` | declaration |
| 165 | op | `inv_ext1` |  | `inv_ext1` | declaration |
| 168 | lemma | `rng_restr` |  | `rng_restr` | proof |
| 175 | equiv | `G1_G2` |  | `G1_G2` | proof |
| 318 | declare module | `D` | section EXT | `D` | parameter |
| 320 | local module | `ReSample` | section EXT | `ReSample` | declaration |
| 345 | local module | `Gext` | section EXT | `Gext` | declaration |
| 351 | module | `M` | section EXT | `Gext.M` | declaration |
| 379 | module | `S` | section EXT | `Gext.S` | declaration |
| 492 | op | `inv_lt` | section EXT | `inv_lt` | declaration |
| 497 | op | `inv_le` | section EXT | `inv_le` | declaration |
| 502 | lemma | `fset0_eqP` | section EXT | `fset0_eqP` | proof |
| 508 | lemma | `size_set` | section EXT | `size_set` | proof |
| 518 | lemma | `size_set_le` | section EXT | `size_set_le` | proof |
| 521 | lemma | `size_rem` | section EXT | `size_rem` | proof |
| 529 | lemma | `size_rem_le` | section EXT | `size_rem_le` | proof |
| 532 | lemma | `size_ge0` | section EXT | `size_ge0` | proof |
| 535 | lemma | `size0` | section EXT | `size0` | proof |
| 538 | local equiv | `RROset_inv_lt` | section EXT | `RROset_inv_lt` | proof (exc E6) |
| 546 | local lemma | `Pr_ext` | section EXT | `Pr_ext` | proof |
| 585 | local equiv | `EG2_Gext` | section EXT | `EG2_Gext` | proof (exc E6) |
| 698 | declare axiom | `D_ll` | section EXT | `D_ll` | parameter |
| 702 | lemma | `Real_G2` | section EXT | `Real_G2` | proof |

## `proof/smart_counter/Gconcl.ec`

Lean: `SHA3/SmartCounter/Gconcl.lean`, namespace `GaudisCrypt.SHA3.Gconcl`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 9 | module | `IF` |  | `IF` | declaration |
| 14 | module | `S` |  | `S` | declaration |
| 67 | declare module | `D` |  | `D` | parameter |
| 68 | local clone import | `Gext` |  | `Gext` | open (exc E13) |
| 71 | local module | `G3` |  | `G3` | declaration |
| 73 | module | `M` |  | `G3.M` | declaration |
| 104 | module | `S` |  | `G3.S` | declaration |
| 206 | local equiv | `G2_G3` |  | `G2_G3` | proof (exc E13) |
| 253 | local module | `G4` |  | `G4` | declaration |
| 255 | module | `C` |  | `G4.C` | declaration |
| 270 | module | `S` |  | `G4.S` | declaration |
| 326 | local equiv | `G3_G4` |  | `G3_G4` | proof (exc E13) |
| 350 | local equiv | `G4_Ideal` |  | `G4_Ideal` | proof (exc E13) |
| 363 | declare axiom | `D_ll` |  | `D_ll` | parameter |
| 369 | lemma | `Real_Ideal` |  | `Real_Ideal` | proof (exc E13, E14) |

## `proof/BlockSponge.ec`

Lean: `SHA3/BlockSponge.lean`, namespace `GaudisCrypt.SHA3.BlockSponge`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 9 | clone include | `Indifferentiability` |  | `Indifferentiability` | included |
| 21 | clone import | `IRO` |  | `BIRO` | clone |
| 29 | op | `format` |  | `format` | declaration |
| 30 | op | `parse` |  | `parse` | declaration |
| 32 | axiom | `formatK` |  | `formatK` | assumption |
| 33 | axiom | `parseK` |  | `parseK` | assumption |
| 34 | axiom | `parse_nil` |  | — | omitted (exc E15) |
| 36 | lemma | `parse_injective` |  | `parse_injective` | proof |
| 41 | lemma | `parse_valid` |  | `parse_valid` | proof |
| 56 | module | `C` |  | `C` | declaration |
| 63 | module | `FC` |  | `FC` | declaration |
| 76 | module | `PC` |  | `PC` | declaration |
| 98 | module | `DRestr` |  | `DRestr` | declaration |
| 110 | module | `Last` |  | `Last` | declaration |
| 119 | module | `Sim` |  | `Sim` | declaration |
| 123 | module | `Sponge` |  | `Sponge` | declaration |

## `proof/smart_counter/Gconcl_list.ec`

Lean: `SHA3/SmartCounter/Gconcl_list.lean`, namespace `GaudisCrypt.SHA3.Gconcl_list`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 11 | op | `valid` |  | `valid` | declaration |
| 12 | axiom | `valid_spec` |  | `valid_spec` | assumption |
| 13 | axiom | `parse_gt0` |  | `parse_gt0` | assumption |
| 14 | axiom | `parse_not_valid` |  | `parse_not_valid` | assumption |
| 17 | axiom | `parse_twice` |  | `parse_twice` | assumption |
| 19 | axiom | `valid_uniq` |  | — | omitted (exc E15) |
| 23 | clone export | `Handle` |  | `Handle0` | clone |
| 25 | module | `DSqueeze` |  | `DSqueeze` | declaration |
| 46 | module | `Squeeze` |  | `Squeeze` | declaration |
| 55 | module | `A` |  | `A` | declaration |
| 67 | module | `NIndif` |  | `NIndif` | declaration |
| 80 | module | `P` |  | `P` | declaration |
| 82 | clone | `IRO` |  | `BIRO2` | clone |
| 88 | module | `Valid` |  | `Valid` | declaration |
| 102 | module | `SimLast` |  | `SimLast` | declaration |
| 111 | clone | `F` |  | `F2` | clone |
| 116 | op | `(<=)` | section Ideal | `«<=»` | declaration |
| 119 | local lemma | `leq_add_nin` | section Ideal | `leq_add_nin` | proof |
| 128 | local lemma | `leq_add_in` | section Ideal | `leq_add_in` | proof |
| 136 | local lemma | `leq_nin_dom` | section Ideal | `leq_nin_dom` | proof |
| 141 | local lemma | `prefix_leq1` | section Ideal | `prefix_leq1` | proof |
| 159 | local lemma | `prefix_le1` | section Ideal | `prefix_le1` | proof |
| 171 | local lemma | `leq_add2` | section Ideal | `leq_add2` | proof |
| 177 | local equiv | `ideal_equiv` | section Ideal | `ideal_equiv` | proof |
| 296 | local module | `IF'` | section Ideal | `IF'` | declaration |
| 315 | local module | `L` | section Ideal | `L` | declaration |
| 319 | local module | `Valid2` | section Ideal | `Valid2` | declaration |
| 330 | local module | `L2` | section Ideal | `L2` | declaration |
| 334 | local equiv | `Ideal_equiv_valid` | section Ideal | `Ideal_equiv_valid` | proof |
| 365 | local equiv | `ideal_equiv2` | section Ideal | `ideal_equiv2` | proof |
| 388 | inductive | `inv_L_L3` | section Ideal | `inv_L_L3` | declaration |
| 393 | local module | `IF2` | section Ideal | `IF2` | declaration |
| 421 | local module | `L3` | section Ideal | `L3` | declaration |
| 425 | local lemma | `lemma1` | section Ideal | `lemma1` | proof |
| 440 | local lemma | `lemma2` | section Ideal | `inv_L_L3.lemma2` | proof |
| 452 | local lemma | `incl_dom` | section Ideal | `incl_dom` | proof |
| 461 | local lemma | `lemma3` | section Ideal | `lemma3` | proof |
| 476 | local equiv | `Ideal_equiv3` | section Ideal | `Ideal_equiv3` | proof |
| 599 | local module | `D2` | section Ideal | `D2` | declaration |
| 603 | local module | `D3` | section Ideal | `D3` | declaration |
| 608 | module | `DSqueeze2` | section Ideal | `DSqueeze2` | declaration |
| 647 | local module | `FValid` | section Ideal | `FValid` | declaration |
| 657 | local module | `DValid` | section Ideal | `DValid` | declaration |
| 659 | local module | `S2` | section Ideal | `S2` | declaration |
| 661 | local module | `L4` | section Ideal | `L4` | declaration |
| 665 | local equiv | `equiv_L3_L4` | section Ideal | `equiv_L3_L4` | proof |
| 788 | op | `inv_map` | section Ideal | `inv_map` | declaration |
| 794 | inductive | `INV_L4_ideal` | section Ideal | `INV_L4_ideal` | declaration |
| 801 | local lemma | `lemma5` | section Ideal | `lemma5` | proof |
| 819 | local lemma | `lemma5bis` | section Ideal | `lemma5bis` | proof |
| 843 | local equiv | `equiv_L4_ideal` | section Ideal | `equiv_L4_ideal` | proof |
| 916 | local module | `D5` | section Ideal | `D5` | declaration |
| 919 | local module | `D6` | section Ideal | `D6` | declaration |
| 922 | lemma | `equiv_ideal` | section Ideal | `equiv_ideal` | proof |
| 973 | inductive | `m_p` | section Real | `m_p` | declaration |
| 979 | inductive | `INV_Real` | section Real | `INV_Real` | declaration |
| 987 | local lemma | `INV_Real_incr` | section Real | `INV_Real_incr` | proof |
| 992 | local lemma | `INV_Real_addm_mi` | section Real | `INV_Real_addm_mi` | proof |
| 1004 | local lemma | `invmC'` | section Real | — | omitted |
| 1008 | local lemma | `invmC` | section Real | `invmC` | proof |
| 1012 | local lemma | `invm_dom_rng` | section Real | `invm_dom_rng` | proof |
| 1021 | local lemma | `all_prefixes_of_INV_real` | section Real | `all_prefixes_of_INV_real` | proof |
| 1029 | local lemma | `lemma2'` | section Real | `lemma2'` | proof |
| 1075 | local lemma | `take_nseq` | section Real | `take_nseq` | proof |
| 1086 | local lemma | `take_format` | section Real | `take_format` | proof |
| 1100 | local lemma | `equiv_sponge` | section Real | `equiv_sponge` | proof |
| 1437 | local lemma | `lemma4` | section Real | `lemma4` | proof |
| 1463 | local lemma | `lemma_3` | section Real | `lemma_3` | proof |
| 1493 | local lemma | `squeeze_squeezeless` | section Real | `squeeze_squeezeless` | proof |
| 1748 | lemma | `pr_real` | section Real | `pr_real` | proof |
| 1763 | declare module | `D` | section Real_Ideal | `D` | parameter |
| 1765 | declare axiom | `D_lossless` | section Real_Ideal | `D_lossless` | parameter |
| 1770 | lemma | `A_lossless` | section Real_Ideal | `A_lossless` | proof |
| 1786 | lemma | `concl` | section Real_Ideal | `concl` | proof (exc E13, E14) |
| 1809 | declare module | `D` | section Real_Ideal_Abs | `D` | parameter |
| 1811 | declare axiom | `D_lossless` | section Real_Ideal_Abs | `D_lossless` | parameter |
| 1816 | local module | `Neg_D` | section Real_Ideal_Abs | `Neg_D` | declaration |
| 1825 | local lemma | `Neg_D_lossless` | section Real_Ideal_Abs | `Neg_D_lossless` | proof |
| 1833 | local lemma | `useful` | section Real_Ideal_Abs | — | omitted |
| 1853 | local lemma | `invmC` | section Real_Ideal_Abs | `invmC` | proof |
| 1858 | local lemma | `Real_lossless` | section Real_Ideal_Abs | `Real_lossless` | proof (exc E14) |
| 1887 | local lemma | `Ideal_lossless` | section Real_Ideal_Abs | `Ideal_lossless` | proof |
| 1905 | local lemma | `neg_D_concl` | section Real_Ideal_Abs | `neg_D_concl` | proof (exc E13, E14) |
| 1924 | lemma | `Inefficient_Real_Ideal` | section Real_Ideal_Abs | `Inefficient_Real_Ideal` | proof (exc E13, E14) |
| 1946 | module | `Simulator` |  | `Simulator` | declaration |
| 2010 | declare module | `D` | section Simplify_Simulator | `D` | parameter |
| 2012 | declare axiom | `D_lossless` | section Simplify_Simulator | `D_lossless` | parameter |
| 2016 | local clone import | `PROM.FullRO` | section Simplify_Simulator | `Simplify_Simulator.IRO2` | clone |
| 2024 | local module | `Simu` | section Simplify_Simulator | `Simplify_Simulator.Simu` | declaration |
| 2081 | local module | `L` | section Simplify_Simulator | `Simplify_Simulator.L` | declaration |
| 2085 | local lemma | `equal1` | section Simplify_Simulator | `Simplify_Simulator.equal1` | proof |
| 2155 | local lemma | `equal2` | section Simplify_Simulator | `Simplify_Simulator.equal2` | proof |
| 2158 | local lemma | `equal2` | section Simplify_Simulator | `Simplify_Simulator.equal2` | proof |
| 2186 | lemma | `Simplify_simulator` | section Simplify_Simulator | `Simplify_Simulator.Simplify_simulator` | proof |
| 2202 | declare module | `D` | section Real_Ideal | `D` | parameter |
| 2204 | declare axiom | `D_lossless` | section Real_Ideal | `D_lossless` | parameter |
| 2209 | lemma | `Real_Ideal` | section Real_Ideal | `Real_Ideal` | proof (exc E13, E14) |

## `proof/Sponge.ec`

Lean: `SHA3/Sponge.lean`, namespace `GaudisCrypt.SHA3.Sponge`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 10 | clone include | `Indifferentiability` |  | `Indifferentiability` | included |
| 22 | clone import | `IRO` |  | `BIRO` | clone |
| 30 | module | `StdSponge` |  | `StdSponge` | declaration |
| 58 | module | `Sponge` |  | `Sponge` | declaration |
| 85 | lemma | `loop_cond` |  | `loop_cond` | proof |
| 99 | equiv | `Sponge_is_StdSponge` |  | `Sponge_is_StdSponge` | proof |
| 131 | module | `LowerFun` |  | `LowerFun` | declaration |
| 146 | module | `RaiseFun` |  | `RaiseFun` | declaration |
| 155 | module | `LowerDist` |  | `LowerDist` | declaration |
| 158 | module | `RaiseSim` |  | `RaiseSim` | declaration |
| 258 | module type | `HYBRID_IRO` |  | `HybridIRO.HYBRID_IRO` | declaration |
| 268 | module type | `HYBRID_IRO_DIST` |  | `HybridIRO.HYBRID_IRO_DIST` | declaration |
| 274 | module | `HybridIROExper` |  | `HybridIRO.HybridIROExper` | declaration |
| 285 | module | `HybridIROLazy` |  | `HybridIRO.HybridIROLazy` | declaration |
| 320 | module | `HybridIROEager` |  | `HybridIRO.HybridIROEager` | declaration |
| 369 | declare module | `D` |  | `D` | parameter |
| 371 | local clone import | `PROM.FullRO` |  | `HybridIRO.ERO` | clone |
| 378 | local module | `EROExper` |  | `HybridIRO.EROExper` | declaration |
| 387 | local lemma | `LRO_RO` |  | `HybridIRO.LRO_RO` | proof (exc E7) |
| 398 | local module | `HIRO` |  | `HybridIRO.HIRO` | declaration |
| 424 | local lemma | `HybridIROLazy_HIRO_LRO_init` |  | `HybridIRO.HybridIROLazy_HIRO_LRO_init` | proof |
| 429 | local lemma | `HybridIROLazy_fill_in_LRO_get` |  | `HybridIRO.HybridIROLazy_fill_in_LRO_get` | proof |
| 442 | local lemma | `HybridIROLazy_HIRO_LRO_f` |  | `HybridIRO.HybridIROLazy_HIRO_LRO_f` | proof |
| 456 | local lemma | `HIRO_RO_HybridIROEager_init` |  | `HybridIRO.HIRO_RO_HybridIROEager_init` | proof |
| 461 | local lemma | `RO_get_HybridIROEager_fill_in` |  | `HybridIRO.RO_get_HybridIROEager_fill_in` | proof |
| 474 | local lemma | `RO_sample_HybridIROEager_fill_in` |  | `HybridIRO.RO_sample_HybridIROEager_fill_in` | proof |
| 487 | local lemma | `HIRO_RO_HybridIROEager_f` |  | `HybridIRO.HIRO_RO_HybridIROEager_f` | proof |
| 503 | local module | `RODist` |  | `HybridIRO.RODist` | declaration |
| 511 | local lemma | `Exper_HybridIROLazy_LRO` |  | `HybridIRO.Exper_HybridIROLazy_LRO` | proof (exc E2) |
| 522 | local lemma | `Exper_RO_HybridIROEager` |  | `HybridIRO.Exper_RO_HybridIROEager` | proof (exc E2) |
| 533 | lemma | `HybridIROExper_Lazy_Eager'` |  | `HybridIRO.HybridIROExper_Lazy_Eager'` | proof (exc E2, E6) |
| 544 | lemma | `HybridIROExper_Lazy_Eager` |  | `HybridIRO.HybridIROExper_Lazy_Eager` | proof (exc E2, E6) |
| 553 | module | `RaiseHybridIRO` |  | `HybridIRO.RaiseHybridIRO` | declaration |
| 568 | module | `LowerHybridIRO` |  | `HybridIRO.LowerHybridIRO` | declaration |
| 579 | pred | `lazy_invar` |  | `HybridIRO.lazy_invar` | declaration |
| 590 | lemma | `lazy_invar0` |  | `HybridIRO.lazy_invar0` | proof |
| 597 | lemma | `lazy_invar_mem_pad2blocks_l2r` |  | `HybridIRO.lazy_invar_mem_pad2blocks_l2r` | proof |
| 605 | lemma | `lazy_invar_mem_pad2blocks_r2l` |  | `HybridIRO.lazy_invar_mem_pad2blocks_r2l` | proof |
| 613 | lemma | `lazy_invar_vb` |  | `HybridIRO.lazy_invar_vb` | proof |
| 621 | lemma | `lazy_invar_lookup_eq` |  | `HybridIRO.lazy_invar_lookup_eq` | proof |
| 629 | lemma | `lazy_invar_upd_mem_dom_iff` |  | `HybridIRO.lazy_invar_upd_mem_dom_iff` | proof |
| 648 | lemma | `lazy_invar_upd2_vb` |  | `HybridIRO.lazy_invar_upd2_vb` | proof |
| 662 | lemma | `lazy_invar_upd_lu_eq` |  | `HybridIRO.lazy_invar_upd_lu_eq` | proof |
| 685 | lemma | `LowerFun_IRO_HybridIROLazy_f` |  | `HybridIRO.LowerFun_IRO_HybridIROLazy_f` | proof |
| 729 | lemma | `IRO_RaiseHybridIRO_HybridIROLazy_f` |  | `HybridIRO.IRO_RaiseHybridIRO_HybridIROLazy_f` | proof |
| 765 | pred | `eager_invar` |  | `HybridIRO.eager_invar` | declaration |
| 777 | pred | `block_bits_all_in_dom` |  | `HybridIRO.block_bits_all_in_dom` | declaration |
| 781 | pred | `block_bits_all_out_dom` |  | `HybridIRO.block_bits_all_out_dom` | declaration |
| 785 | pred | `block_bits_dom_all_in_or_out` |  | `HybridIRO.block_bits_dom_all_in_or_out` | declaration |
| 789 | lemma | `eager_inv_mem_mp1_ge0` |  | `HybridIRO.eager_inv_mem_mp1_ge0` | proof |
| 796 | lemma | `eager_inv_mem_mp2_ge0` |  | `HybridIRO.eager_inv_mem_mp2_ge0` | proof |
| 808 | lemma | `eager_invar0` |  | `HybridIRO.eager_invar0` | proof |
| 811 | lemma | `eager_inv_imp_block_bits_dom` |  | `HybridIRO.eager_inv_imp_block_bits_dom` | proof |
| 835 | lemma | `eager_inv_mem_dom1` |  | `HybridIRO.eager_inv_mem_dom1` | proof |
| 848 | lemma | `eager_inv_not_mem_dom1` |  | `HybridIRO.eager_inv_not_mem_dom1` | proof |
| 865 | lemma | `block_bits_dom_first_in_imp_all_in` |  | `HybridIRO.block_bits_dom_first_in_imp_all_in` | proof |
| 871 | lemma | `block_bits_dom_first_out_imp_all_out` |  | `HybridIRO.block_bits_dom_first_out_imp_all_out` | proof |
| 877 | lemma | `Lower_HybridIROEager_f` |  | `HybridIRO.Lower_HybridIROEager_f` | proof |
| 904 | module | `HybridIROEagerTrans` |  | `HybridIRO.HybridIROEagerTrans` | declaration |
| 962 | pred | `eager_eq_except` |  | `HybridIRO.eager_eq_except` | declaration |
| 968 | lemma | `eager_eq_except_mem_iff` |  | `HybridIRO.eager_eq_except_mem_iff` | proof |
| 976 | lemma | `eager_eq_except_upd1_eq_in` |  | `HybridIRO.eager_eq_except_upd1_eq_in` | proof |
| 987 | lemma | `eager_eq_except_upd2_eq_in` |  | `HybridIRO.eager_eq_except_upd2_eq_in` | proof |
| 998 | lemma | `eager_eq_except_maps_eq` |  | `HybridIRO.eager_eq_except_maps_eq` | proof |
| 1012 | lemma | `eager_invar_eq_except_upd1` |  | `HybridIRO.eager_invar_eq_except_upd1` | proof |
| 1079 | lemma | `HybridIROEagerTrans_next_block_split` |  | `HybridIRO.HybridIROEagerTrans_next_block_split` | proof |
| 1188 | module | `BlockSpongeTrans` |  | `HybridIRO.BlockSpongeTrans` | declaration |
| 1215 | clone | `Program` |  | `HybridIRO.Prog` | clone |
| 1221 | lemma | `PrLoopSnoc_sample` |  | `HybridIRO.PrLoopSnoc_sample` | proof |
| 1235 | lemma | `iter_mul_one_half_pos` |  | `HybridIRO.iter_mul_one_half_pos` | proof |
| 1250 | module | `BlockGen` |  | `HybridIRO.BlockGen` | declaration |
| 1269 | lemma | `BlockGen_loop_direct` |  | `HybridIRO.BlockGen_loop_direct` | proof |
| 1307 | lemma | `HybridIROEagerTrans_BlockSpongeTrans_next_block` |  | `HybridIRO.HybridIROEagerTrans_BlockSpongeTrans_next_block` | proof |
| 1507 | lemma | `HybridIROEagerTrans_BlockSpongeTrans_loop` |  | `HybridIRO.HybridIROEagerTrans_BlockSpongeTrans_loop` | proof |
| 1614 | lemma | `HybridIROEager_f_BlockIRO_f` |  | `HybridIRO.HybridIROEager_f_BlockIRO_f` | proof |
| 1873 | lemma | `HybridIROEager_BlockIRO_f` |  | `HybridIRO.HybridIROEager_BlockIRO_f` | proof |
| 1915 | declare module | `BlockSim` |  | `BlockSim` | parameter |
| 1916 | declare module | `Dist` |  | `Dist` | parameter |
| 1918 | local clone | `HybridIRO` |  | `HybridIRO` | clone |
| 1922 | local lemma | `Sponge_Raise_BlockSponge_f` |  | `Sponge_Raise_BlockSponge_f` | proof |
| 1953 | local lemma | `RealIndif_Sponge_BlockSponge` |  | `RealIndif_Sponge_BlockSponge` | proof |
| 1970 | local lemma | `Ideal_IRO_Experiment_HybridLazy` |  | `Ideal_IRO_Experiment_HybridLazy` | proof |
| 2008 | local module | `HybridIRODist` |  | `HybridIRODist` | declaration |
| 2021 | local lemma | `Experiment_HybridIROExper_Lazy` |  | `Experiment_HybridIROExper_Lazy` | proof |
| 2036 | local lemma | `HybridIROExper_Experiment_Eager` |  | `HybridIROExper_Experiment_Eager` | proof |
| 2053 | local lemma | `Experiment_Hybrid_Lazy_Eager` |  | `Experiment_Hybrid_Lazy_Eager` | proof |
| 2070 | local lemma | `RaiseHybridIRO_HybridIROEager_RaiseFun_BlockIRO_f` |  | `RaiseHybridIRO_HybridIROEager_RaiseFun_BlockIRO_f` | proof |
| 2094 | local lemma | `Experiment_HybridEager_Ideal_BlockIRO` |  | `Experiment_HybridEager_Ideal_BlockIRO` | proof |
| 2128 | local lemma | `IdealIndif_IRO_BlockIRO` |  | `IdealIndif_IRO_BlockIRO` | proof |
| 2138 | lemma | `conclu` |  | `conclu` | proof |
| 2153 | lemma | `conclusion` |  | `conclusion` | proof (exc E2) |

## `proof/SHA3Indiff.ec`

Lean: `SHA3/SHA3Indiff.lean`, namespace `GaudisCrypt.SHA3.SHA3Indiff`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 12 | op | `limit` |  | `limit` | declaration |
| 17 | type | `state` |  | `state` | declaration |
| 18 | op | `parse` |  | `parse` | declaration |
| 19 | op | `valid` |  | `valid` | declaration |
| 22 | module | `Simulator` |  | `Simulator` | declaration |
| 88 | module | `Cntr` |  | `Cntr` | declaration |
| 96 | module | `FC` |  | `FC` | declaration |
| 116 | module | `PC` |  | `PC` | declaration |
| 137 | module | `DRestr` |  | `DRestr` | declaration |
| 148 | declare module | `Dist` |  | `Dist` | parameter |
| 151 | declare axiom | `Dist_lossless` |  | `Dist_lossless` | parameter |
| 155 | lemma | `drestr_commute1` |  | `drestr_commute1` | proof |
| 185 | lemma | `drestr_commute2` |  | `drestr_commute2` | proof |
| 223 | op | `wit_pair` |  | `wit_pair` | declaration |
| 225 | local equiv | `equiv_sim_f` |  | `equiv_sim_f` | proof |
| 245 | local equiv | `equiv_sim_fi` |  | `equiv_sim_fi` | proof |
| 255 | local lemma | `replace_simulator` |  | `replace_simulator` | proof |
| 270 | lemma | `security` |  | `security` | proof (exc E13, E14) |
| 309 | lemma | `SHA3Indiff` |  | `SHA3Indiff` | proof (exc E13, E14) |

## `proof/SHA3_OIndiff.ec`

Lean: `SHA3/SHA3_OIndiff.lean`, namespace `GaudisCrypt.SHA3.SHA3_OIndiff`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 16 | clone import | `OptionIndifferentiability` |  | `OIndif` | clone |
| 23 | module | `FSome` |  | `FSome` | declaration |
| 32 | module | `PSome` |  | `PSome` | declaration |
| 46 | module | `Poget` |  | `Poget` | declaration |
| 59 | module | `CSome` |  | `CSome` | declaration |
| 61 | module | `OSimulator` |  | `OSimulator` | declaration |
| 115 | module | `Counter` |  | `Counter` | declaration |
| 122 | op | `increase_counter` |  | `increase_counter` | declaration |
| 126 | module | `OFC` |  | `OFC` | declaration |
| 140 | module | `OPC` |  | `OPC` | declaration |
| 161 | module | `ODRestr` |  | `ODRestr` | declaration |
| 171 | declare module | `Dist` |  | `Dist` | parameter |
| 175 | local module | `DFSome` |  | `DFSome` | declaration |
| 183 | module | `DPSome` |  | `DPSome` | declaration |
| 196 | local module | `OD` |  | `OD` | declaration |
| 205 | lemma | `SHA3OIndiff` |  | `SHA3OIndiff` | proof (exc E13, E14) |

## `proof/SecureHash.eca`

Lean: `SHA3/SecureHash.lean`, namespace `GaudisCrypt.SHA3.SecureHash`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 4 | type | `from`, `to`, `block` |  | `«from»`, `«to»`, `block` | declaration |
| 7 | clone import | `OptionIndifferentiability` |  | `OIndif` | clone |
| 14 | op | `sampleto` |  | `sampleto` | declaration |
| 16 | op | `bound` |  | `bound` | declaration |
| 17 | axiom | `bound_ge0` |  | `bound_ge0` | assumption |
| 19 | axiom | `sampleto_ll` |  | `sampleto_ll` | assumption |
| 20 | axiom | `sampleto_full` |  | `sampleto_full` | assumption |
| 21 | axiom | `sampleto_fu` |  | `sampleto_fu` | assumption |
| 29 | op | `increase_counter` |  | `increase_counter` | declaration |
| 30 | axiom | `increase_counter_spec` |  | `increase_counter_spec` | assumption |
| 49 | module | `Bounder` |  | `Bounder` | declaration |
| 56 | module | `FBounder` |  | `FBounder` | declaration |
| 72 | module | `PBounder` |  | `PBounder` | declaration |
| 95 | module type | `AdvPreimage` |  | `AdvPreimage` | declaration |
| 99 | module | `Preimage` |  | `Preimage` | declaration |
| 113 | module type | `AdvSecondPreimage` |  | `AdvSecondPreimage` | declaration |
| 117 | module | `SecondPreimage` |  | `SecondPreimage` | declaration |
| 131 | module type | `AdvCollision` |  | `AdvCollision` | declaration |
| 135 | module | `Collision` |  | `Collision` | declaration |

## `proof/SecureRO.eca`

Lean: `SHA3/SecureRO.lean`, namespace `GaudisCrypt.SHA3.SecureRO`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 7 | type | `from`, `to` |  | `«from»`, `«to»` | declaration |
| 9 | op | `sampleto` |  | `sampleto` | declaration |
| 11 | op | `bound` |  | `bound` | declaration |
| 12 | axiom | `bound_gt0` |  | `bound_gt0` | assumption |
| 14 | axiom | `sampleto_ll` |  | `sampleto_ll` | assumption |
| 15 | axiom | `sampleto_full` |  | `sampleto_full` | assumption |
| 16 | axiom | `sampleto_fu` |  | `sampleto_fu` | assumption |
| 18 | clone import | `PROM.FullRO` |  | `RO` | clone |
| 26 | op | `increase_counter` |  | `increase_counter` | declaration |
| 27 | axiom | `increase_counter_spec` |  | `increase_counter_spec` | assumption |
| 29 | op | `bound_counter` |  | `bound_counter` | declaration |
| 30 | axiom | `bound_counter_ge0` |  | `bound_counter_ge0` | assumption |
| 32 | module | `Counter` |  | `Counter` | declaration |
| 39 | module type | `RF` |  | `RF` | declaration |
| 44 | module | `Bounder` |  | `Bounder` | declaration |
| 65 | module type | `Oracle` |  | `Oracle` | declaration |
| 69 | module type | `AdvPreimage` |  | `AdvPreimage` | declaration |
| 73 | module | `Preimage` |  | `Preimage` | declaration |
| 89 | declare module | `A` | section Preimage | `A` | parameter |
| 91 | local module | `FEL` | section Preimage | `Preimage.FEL` | declaration |
| 100 | local module | `Preimage2` | section Preimage | `Preimage.Preimage2` | declaration |
| 112 | lemma | `RO_is_preimage_resistant` | section Preimage | `RO_is_preimage_resistant` | proof (exc E8) |
| 189 | module type | `AdvSecondPreimage` |  | `AdvSecondPreimage` | declaration |
| 193 | module | `SecondPreimage` |  | `SecondPreimage` | declaration |
| 215 | declare module | `A` | section SecondPreimage | `A` | parameter |
| 217 | local module | `FEL` | section SecondPreimage | `SecondPreimage.FEL` | declaration |
| 227 | local module | `SecondPreimage2` | section SecondPreimage | `SecondPreimage.SecondPreimage2` | declaration |
| 246 | local module | `D1` | section SecondPreimage | `SecondPreimage.D1` | declaration |
| 255 | local module | `SecondPreimage3` | section SecondPreimage | `SecondPreimage.SecondPreimage3` | declaration |
| 267 | lemma | `RO_is_second_preimage_resistant` | section SecondPreimage | `RO_is_second_preimage_resistant` | proof (exc E6, E8) |
| 370 | module type | `AdvCollision` |  | `AdvCollision` | declaration |
| 374 | module | `Collision` |  | `Collision` | declaration |
| 395 | declare module | `A` | section Collision | `A` | parameter |
| 397 | local module | `FEL` | section Collision | `Collision.FEL` | declaration |
| 406 | local module | `Collision2` | section Collision | `Collision.Collision2` | declaration |
| 424 | op | `collision` | section Collision | `GaudisCrypt.EC.FMap.collision` | library |
| 427 | lemma | `RO_is_collision_resistant` | section Collision | `RO_is_collision_resistant` | proof (exc E8) |

## `proof/SecureORO.eca`

Lean: `SHA3/SecureORO.lean`, namespace `GaudisCrypt.SHA3.SecureORO`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 7 | type | `from`, `to` |  | `«from»`, `«to»` | declaration |
| 9 | op | `sampleto` |  | `sampleto` | declaration |
| 11 | op | `bound` |  | `bound` | declaration |
| 12 | axiom | `bound_ge0` |  | `bound_ge0` | assumption |
| 14 | axiom | `sampleto_ll` |  | `sampleto_ll` | assumption |
| 15 | axiom | `sampleto_full` |  | `sampleto_full` | assumption |
| 16 | axiom | `sampleto_fu` |  | `sampleto_fu` | assumption |
| 18 | clone import | `PROM.FullRO` |  | `RO` | clone |
| 26 | op | `increase_counter` |  | `increase_counter` | declaration |
| 27 | axiom | `increase_counter_spec` |  | `increase_counter_spec` | assumption |
| 29 | module type | `RF` |  | `RF_T` | declaration |
| 35 | module | `RF` |  | `RF` | declaration |
| 45 | module | `Bounder` |  | `Bounder` | declaration |
| 63 | module type | `Oracle` |  | `Oracle` | declaration |
| 67 | module type | `AdvPreimage` |  | `AdvPreimage` | declaration |
| 71 | module | `Preimage` |  | `Preimage` | declaration |
| 84 | declare module | `A` | section Preimage | `A` | parameter |
| 86 | local module | `FEL` | section Preimage | `Preimage.FEL` | declaration |
| 95 | local module | `Preimage2` | section Preimage | `Preimage.Preimage2` | declaration |
| 106 | lemma | `RO_is_preimage_resistant` | section Preimage | `RO_is_preimage_resistant` | proof (exc E6, E8) |
| 185 | module type | `AdvSecondPreimage` |  | `AdvSecondPreimage` | declaration |
| 189 | module | `SecondPreimage` |  | `SecondPreimage` | declaration |
| 203 | declare module | `A` | section SecondPreimage | `A` | parameter |
| 205 | local module | `FEL` | section SecondPreimage | `SecondPreimage.FEL` | declaration |
| 215 | local module | `SecondPreimage2` | section SecondPreimage | `SecondPreimage.SecondPreimage2` | declaration |
| 226 | local module | `D1` | section SecondPreimage | `SecondPreimage.D1` | declaration |
| 235 | local module | `SecondPreimage3` | section SecondPreimage | `SecondPreimage.SecondPreimage3` | declaration |
| 247 | lemma | `RO_is_second_preimage_resistant` | section SecondPreimage | `RO_is_second_preimage_resistant` | proof (exc E6, E8) |
| 349 | module type | `AdvCollision` |  | `AdvCollision` | declaration |
| 353 | module | `Collision` |  | `Collision` | declaration |
| 366 | declare module | `A` | section Collision | `A` | parameter |
| 368 | local module | `FEL` | section Collision | `Collision.FEL` | declaration |
| 377 | local module | `Collision2` | section Collision | `Collision.Collision2` | declaration |
| 387 | op | `collision` | section Collision | `GaudisCrypt.EC.FMap.collision` | library |
| 390 | lemma | `RO_is_collision_resistant` | section Collision | `RO_is_collision_resistant` | proof (exc E8) |

## `proof/IndifRO_is_secure.ec`

Lean: `SHA3/IndifRO_is_secure.lean`, namespace `GaudisCrypt.SHA3.IndifRO_is_secure`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 5 | type | `block` |  | `block` | declaration |
| 6 | type | `f_in` |  | `f_in` | declaration |
| 7 | type | `f_out` |  | `f_out` | declaration |
| 9 | op | `sampleto` |  | `sampleto` | declaration |
| 10 | axiom | `sampleto_ll` |  | `sampleto_ll` | assumption |
| 11 | axiom | `sampleto_fu` |  | `sampleto_fu` | assumption |
| 12 | axiom | `sampleto_full` |  | `sampleto_full` | assumption |
| 14 | op | `limit` |  | `limit` | declaration |
| 15 | axiom | `limit_gt0` |  | `limit_gt0` | assumption |
| 17 | op | `bound` |  | `bound` | declaration |
| 20 | op | `bound_counter` |  | `bound_counter` | declaration |
| 21 | axiom | `bound_counter_ge0` |  | `bound_counter_ge0` | assumption |
| 23 | op | `increase_counter` |  | `increase_counter` | declaration |
| 24 | axiom | `increase_counter_spec` |  | `increase_counter_spec` | assumption |
| 27 | clone import | `SecureRO` |  | `SRO` | clone |
| 40 | clone import | `Indifferentiability` |  | `Indiff0` | clone |
| 45 | module | `RO` |  | `RO` | declaration |
| 50 | module | `FInit` |  | `FInit` | declaration |
| 59 | module | `GetF` |  | `GetF` | declaration |
| 64 | module | `SInit` |  | `SInit` | declaration |
| 75 | module | `FM` |  | `FM` | declaration |
| 88 | module | `DColl` |  | `DColl` | declaration |
| 94 | declare module | `A` | section Collision | `A` | parameter |
| 96 | declare axiom | `D_ll` | section Collision | — | omitted |
| 99 | lemma | `coll_resistant_if_indifferentiable` | section Collision | `coll_resistant_if_indifferentiable` | proof (exc E7, E8) |
| 128 | module | `DPre` |  | `DPre` | declaration |
| 139 | declare module | `A` | section Preimage | `A` | parameter |
| 141 | declare axiom | `D_ll` | section Preimage | — | omitted |
| 144 | lemma | `preimage_resistant_if_indifferentiable` | section Preimage | `preimage_resistant_if_indifferentiable` | proof (exc E7, E8) |
| 174 | module | `D2Pre` |  | `D2Pre` | declaration |
| 185 | declare module | `A` | section SecondPreimage | `A` | parameter |
| 187 | declare axiom | `D_ll` | section SecondPreimage | — | omitted |
| 190 | lemma | `second_preimage_resistant_if_indifferentiable` | section SecondPreimage | `second_preimage_resistant_if_indifferentiable` | proof (exc E6, E7, E8) |

## `proof/SHA3Security.ec`

Lean: `SHA3/SHA3Security.lean`, namespace `GaudisCrypt.SHA3.SHA3Security`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 8 | module | `SHA3` |  | `SHA3` | declaration |
| 17 | op | `size_out` |  | `size_out` | declaration |
| 18 | axiom | `size_out_gt0` |  | `Params.size_out_gt0` | assumption |
| 20 | op | `sigma` |  | `sigma` | declaration |
| 21 | axiom | `sigma_gt0` |  | `Params.sigma_gt0` | assumption |
| 23 | type | `f_out` |  | `f_out` | declaration |
| 25 | op | `dout` |  | `dout` | declaration |
| 26 | axiom | `dout_ll` |  | `Params.dout_ll` | assumption |
| 27 | axiom | `dout_fu` |  | `Params.dout_fu` | assumption |
| 28 | axiom | `dout_full` |  | `Params.dout_full` | assumption |
| 31 | op | `to_list` |  | `to_list` | declaration |
| 32 | op | `of_list` |  | `of_list` | declaration |
| 33 | axiom | `spec_dout` |  | `Params.spec_dout` | assumption |
| 34 | axiom | `spec2_dout` |  | `Params.spec2_dout` | assumption |
| 35 | axiom | `to_list_inj` |  | `Params.to_list_inj` | assumption |
| 36 | axiom | `to_listK` |  | `Params.to_listK` | assumption |
| 38 | axiom | `dout_equal_dlist` |  | `Params.dout_equal_dlist` | assumption |
| 40 | lemma | `doutE1` |  | `doutE1` | proof |
| 62 | module | `CSetSize` |  | `CSetSize` | declaration |
| 71 | module | `FSetSize` |  | `FSetSize` | declaration |
| 80 | clone import | `IndifRO_is_secure` |  | `S` | clone |
| 103 | module | `FGetSize` |  | `FGetSize` | declaration |
| 111 | module | `SimSetSize` |  | `SimSetSize` | declaration |
| 113 | module | `DFSetSize` |  | `DFSetSize` | declaration |
| 121 | module | `DSetSize` |  | `DSetSize` | declaration |
| 127 | declare module | `A` | section Preimage | `A` | parameter |
| 129 | declare axiom | `A_ll` | section Preimage | `A_ll` | parameter |
| 131 | local lemma | `invm_dom_rng` | section Preimage | `Preimage.invm_dom_rng` | proof |
| 140 | local lemma | `invmC'` | section Preimage | `Preimage.invmC'` | proof |
| 144 | local lemma | `invmC` | section Preimage | `Preimage.invmC` | proof |
| 148 | local lemma | `useful` | section Preimage | `Preimage.useful` | proof |
| 169 | local equiv | `equiv_sponge_perm` | section Preimage | `Preimage.equiv_sponge_perm` | proof |
| 194 | op | `same_ro` | section Preimage | `same_ro` | declaration |
| 199 | op | `same_ro2` | section Preimage | `same_ro2` | declaration |
| 204 | clone import | `Program` | section Preimage | `Preimage.Prog` | clone |
| 209 | local equiv | `equiv_ro_iro` | section Preimage | `Preimage.equiv_ro_iro` | proof |
| 393 | lemma | `Sponge_preimage_resistant` | section Preimage | `Preimage.Sponge_preimage_resistant` | proof (exc E13, E14) |
| 481 | declare module | `A` | section SecondPreimage | `A` | parameter |
| 483 | declare axiom | `A_ll` | section SecondPreimage | `A_ll` | parameter |
| 485 | local lemma | `invm_dom_rng` | section SecondPreimage | `Preimage.invm_dom_rng` | proof |
| 494 | local lemma | `invmC'` | section SecondPreimage | `Preimage.invmC'` | proof |
| 498 | local lemma | `invmC` | section SecondPreimage | `Preimage.invmC` | proof |
| 502 | local lemma | `useful` | section SecondPreimage | `Preimage.useful` | proof |
| 523 | local equiv | `equiv_sponge_perm` | section SecondPreimage | `Preimage.equiv_sponge_perm` | proof |
| 548 | clone import | `Program` | section SecondPreimage | `SecondPreimage.Prog2` | clone |
| 553 | local equiv | `equiv_ro_iro` | section SecondPreimage | `Preimage.equiv_ro_iro` | proof |
| 737 | lemma | `Sponge_second_preimage_resistant` | section SecondPreimage | `SecondPreimage.Sponge_second_preimage_resistant` | proof (exc E13, E14) |
| 871 | declare module | `A` | section Collision | `A` | parameter |
| 873 | declare axiom | `A_ll` | section Collision | `A_ll` | parameter |
| 875 | local lemma | `invm_dom_rng` | section Collision | `Preimage.invm_dom_rng` | proof |
| 884 | local lemma | `invmC'` | section Collision | `Preimage.invmC'` | proof |
| 888 | local lemma | `invmC` | section Collision | `Preimage.invmC` | proof |
| 892 | local lemma | `useful` | section Collision | `Preimage.useful` | proof |
| 913 | local equiv | `equiv_sponge_perm` | section Collision | `Preimage.equiv_sponge_perm` | proof |
| 937 | clone import | `Program` | section Collision | `Collision.Prog3` | clone |
| 942 | local equiv | `equiv_ro_iro` | section Collision | `Preimage.equiv_ro_iro` | proof |
| 1126 | lemma | `Sponge_coll_resistant` | section Collision | `Collision.Sponge_coll_resistant` | proof (exc E13, E14) |
| 1241 | module | `X` |  | `X` | declaration |
| 1249 | module | `AdvCollisionSHA3` |  | `AdvCollisionSHA3` | declaration |
| 1259 | declare module | `A` | section SHA3_Collision | `A` | parameter |
| 1261 | declare axiom | `A_ll` | section SHA3_Collision | `A_ll` | parameter |
| 1263 | lemma | `SHA3_coll_resistant` | section SHA3_Collision | `SHA3_Collision.SHA3_coll_resistant` | proof (exc E13, E14) |

## `proof/SHA3OSecurity.ec`

Lean: `SHA3/SHA3OSecurity.lean`, namespace `GaudisCrypt.SHA3.SHA3OSecurity`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 20 | op | `size_out` |  | `size_out` | declaration |
| 21 | axiom | `size_out_gt0` |  | `Params.size_out_gt0` | assumption |
| 23 | op | `sigma` |  | `sigma` | declaration |
| 24 | axiom | `sigma_ge0` |  | `sigma_ge0` | derived from `SLCommon.max_ge0` |
| 26 | op | `limit` |  | `GaudisCrypt.SHA3.SHA3Indiff.limit` | shared |
| 28 | type | `f_out` |  | `f_out` | declaration |
| 30 | op | `dout` |  | `dout` | declaration |
| 31 | axiom | `dout_ll` |  | `Params.dout_ll` | assumption |
| 32 | axiom | `dout_fu` |  | `Params.dout_fu` | assumption |
| 33 | axiom | `dout_full` |  | `Params.dout_full` | assumption |
| 36 | op | `to_list` |  | `to_list` | declaration |
| 37 | op | `of_list` |  | `of_list` | declaration |
| 38 | axiom | `spec_dout` |  | `Params.spec_dout` | assumption |
| 39 | axiom | `spec2_dout` |  | `Params.spec2_dout` | assumption |
| 40 | axiom | `to_list_inj` |  | `Params.to_list_inj` | assumption |
| 41 | axiom | `to_listK` |  | `Params.to_listK` | assumption |
| 43 | axiom | `dout_equal_dlist` |  | `Params.dout_equal_dlist` | assumption |
| 45 | lemma | `doutE1` |  | `doutE1` | proof |
| 88 | clone import | `SecureORO` |  | `SORO` | clone |
| 105 | clone import | `SecureHash` |  | `SH` | clone |
| 143 | module | `FSetSize` |  | `FSetSize` | declaration |
| 154 | module | `DFSetSize` |  | `DFSetSize` | declaration |
| 164 | module | `FIgnoreSize` |  | `FIgnoreSize` | declaration |
| 173 | module | `OSponge` |  | `OSponge` | declaration |
| 177 | clone import | `Program` |  | `PBool` | clone |
| 182 | clone import | `FullRO` |  | `Eager` | clone |
| 192 | declare module | `A` | section Preimage | `A` | parameter |
| 194 | local module | `FInit` | section Preimage | `Preimage.FInit` | declaration |
| 199 | local module | `PInit` | section Preimage | `Preimage.PInit` | declaration |
| 206 | local module | `OF` | section Preimage | `Preimage.OF` | declaration |
| 211 | local module | `Log` | section Preimage | `Preimage.Log.m` | declaration |
| 215 | local module | `ExtendOutputSize` | section Preimage | `Preimage.ExtendOutputSize` | declaration |
| 237 | local module | `OFC2` | section Preimage | `Preimage.OFC2` | declaration |
| 239 | local module | `ExtendOutput` | section Preimage | `Preimage.ExtendOutput` | declaration |
| 248 | local module | `Dist_of_P1Adv` | section Preimage | `Preimage.Dist_of_P1Adv` | declaration |
| 260 | local module | `SORO_P1` | section Preimage | `Preimage.SORO_P1` | declaration |
| 271 | local module | `RFList` | section Preimage | `Preimage.RFList` | declaration |
| 287 | local module | `RFWhile` | section Preimage | `Preimage.RFWhile` | declaration |
| 308 | local equiv | `rw_RF_List_While` | section Preimage | `Preimage.rw_RF_List_While` | proof |
| 331 | op | `inv` | section Preimage | `inv` | declaration |
| 337 | local equiv | `eq_IRO_RFWhile` | section Preimage | `Preimage.eq_IRO_RFWhile` | proof |
| 407 | op | `eq_extend_size` | section Preimage | `eq_extend_size` | declaration |
| 415 | local module | `ExtendSample` | section Preimage | `Preimage.ExtendSample` | declaration |
| 430 | local equiv | `eq_extend` | section Preimage | `Preimage.eq_extend` | proof |
| 471 | local lemma | `of_listK` | section Preimage | `Preimage.of_listK` | proof |
| 476 | local module | `Fill_In` | section Preimage | `Preimage.Fill_In` | declaration |
| 496 | local equiv | `eq_eager_ideal` | section Preimage | `Preimage.eq_eager_ideal` | proof |
| 512 | local equiv | `eq_eager_ideal2` | section Preimage | `Preimage.eq_eager_ideal2` | proof |
| 559 | local module | `Dist` | section Preimage | `Preimage.Dist` | declaration |
| 564 | local module | `Game` | section Preimage | `Preimage.Game` | declaration |
| 576 | local lemma | `eager_ideal` | section Preimage | `Preimage.eager_ideal` | proof |
| 652 | local lemma | `rw_ideal_2` | section Preimage | `Preimage.rw_ideal_2` | proof |
| 792 | local lemma | `rw_ideal` | section Preimage | `Preimage.rw_ideal` | proof |
| 870 | local lemma | `leq_ideal` | section Preimage | `Preimage.leq_ideal` | proof |
| 881 | local lemma | `rw_real` | section Preimage | `Preimage.rw_real` | proof |
| 898 | lemma | `Sponge_preimage_resistant` | section Preimage | `Preimage.Sponge_preimage_resistant` | proof |
| 923 | declare module | `A` | section SecondPreimage | `A` | parameter |
| 925 | local module | `FInit` | section SecondPreimage | `Preimage.FInit` | declaration |
| 930 | local module | `PInit` | section SecondPreimage | `Preimage.PInit` | declaration |
| 937 | local module | `OF` | section SecondPreimage | `Preimage.OF` | declaration |
| 942 | local module | `Log` | section SecondPreimage | `Preimage.Log.m` | declaration |
| 946 | local module | `ExtendOutputSize` | section SecondPreimage | `Preimage.ExtendOutputSize` | declaration |
| 968 | local module | `OFC2` | section SecondPreimage | `Preimage.OFC2` | declaration |
| 970 | local module | `ExtendOutput` | section SecondPreimage | `Preimage.ExtendOutput` | declaration |
| 979 | local module | `Dist_of_P2Adv` | section SecondPreimage | `SecondPreimage.Dist_of_P2Adv` | declaration |
| 992 | local module | `SORO_P2` | section SecondPreimage | `SecondPreimage.SORO_P2` | declaration |
| 1004 | local module | `RFList` | section SecondPreimage | `Preimage.RFList` | declaration |
| 1020 | local module | `RFWhile` | section SecondPreimage | `Preimage.RFWhile` | declaration |
| 1042 | local equiv | `rw_RF_List_While` | section SecondPreimage | `Preimage.rw_RF_List_While` | proof |
| 1065 | local equiv | `eq_IRO_RFWhile` | section SecondPreimage | `Preimage.eq_IRO_RFWhile` | proof |
| 1136 | local module | `ExtendSample` | section SecondPreimage | `Preimage.ExtendSample` | declaration |
| 1151 | local equiv | `eq_extend` | section SecondPreimage | `Preimage.eq_extend` | proof |
| 1193 | local lemma | `of_listK` | section SecondPreimage | `Preimage.of_listK` | proof |
| 1198 | local module | `Fill_In` | section SecondPreimage | `Preimage.Fill_In` | declaration |
| 1218 | local equiv | `eq_eager_ideal` | section SecondPreimage | `Preimage.eq_eager_ideal` | proof |
| 1234 | local equiv | `eq_eager_ideal2` | section SecondPreimage | `Preimage.eq_eager_ideal2` | proof |
| 1281 | local module | `Dist` | section SecondPreimage | `SecondPreimage.Dist` | declaration |
| 1286 | local module | `Game` | section SecondPreimage | `SecondPreimage.Game` | declaration |
| 1298 | local lemma | `eager_ideal` | section SecondPreimage | `SecondPreimage.eager_ideal` | proof |
| 1427 | local equiv | `toto` | section SecondPreimage | `SecondPreimage.toto` | proof |
| 1442 | local equiv | `titi` | section SecondPreimage | `SecondPreimage.titi` | proof |
| 1476 | local lemma | `rw_ideal_2` | section SecondPreimage | `SecondPreimage.rw_ideal_2` | proof |
| 1638 | local lemma | `rw_ideal` | section SecondPreimage | `SecondPreimage.rw_ideal` | proof |
| 1727 | local lemma | `leq_ideal` | section SecondPreimage | `SecondPreimage.leq_ideal` | proof |
| 1738 | local lemma | `rw_real` | section SecondPreimage | `SecondPreimage.rw_real` | proof |
| 1771 | local module | `TOTO` | section SecondPreimage | `SecondPreimage.TOTO` | declaration |
| 1780 | lemma | `Sponge_second_preimage_resistant` | section SecondPreimage | `SecondPreimage.Sponge_second_preimage_resistant` | proof |
| 1811 | declare module | `A` | section Collision | `A` | parameter |
| 1813 | local module | `FInit` | section Collision | `Preimage.FInit` | declaration |
| 1818 | local module | `PInit` | section Collision | `Preimage.PInit` | declaration |
| 1825 | local module | `OF` | section Collision | `Preimage.OF` | declaration |
| 1830 | local module | `Log` | section Collision | `Preimage.Log.m` | declaration |
| 1834 | local module | `ExtendOutputSize` | section Collision | `Preimage.ExtendOutputSize` | declaration |
| 1856 | local module | `OFC2` | section Collision | `Preimage.OFC2` | declaration |
| 1858 | local module | `ExtendOutput` | section Collision | `Preimage.ExtendOutput` | declaration |
| 1867 | local module | `Dist_of_CollAdv` | section Collision | `Collision.Dist_of_CollAdv` | declaration |
| 1880 | local module | `SORO_Coll` | section Collision | `Collision.SORO_Coll` | declaration |
| 1891 | local module | `RFList` | section Collision | `Preimage.RFList` | declaration |
| 1907 | local module | `RFWhile` | section Collision | `Preimage.RFWhile` | declaration |
| 1929 | local equiv | `rw_RF_List_While` | section Collision | `Preimage.rw_RF_List_While` | proof |
| 1952 | local equiv | `eq_IRO_RFWhile` | section Collision | `Preimage.eq_IRO_RFWhile` | proof |
| 2023 | local module | `ExtendSample` | section Collision | `Preimage.ExtendSample` | declaration |
| 2038 | local equiv | `eq_extend` | section Collision | `Preimage.eq_extend` | proof |
| 2077 | local lemma | `of_listK` | section Collision | `Preimage.of_listK` | proof |
| 2082 | local module | `Fill_In` | section Collision | `Preimage.Fill_In` | declaration |
| 2102 | local equiv | `eq_eager_ideal` | section Collision | `Preimage.eq_eager_ideal` | proof |
| 2118 | local equiv | `eq_eager_ideal2` | section Collision | `Preimage.eq_eager_ideal2` | proof |
| 2165 | local module | `Dist` | section Collision | `Collision.Dist` | declaration |
| 2170 | local module | `Game` | section Collision | `Collision.Game` | declaration |
| 2182 | local lemma | `eager_ideal` | section Collision | `Collision.eager_ideal` | proof |
| 2310 | local equiv | `toto` | section Collision | `SecondPreimage.toto` | proof |
| 2325 | local equiv | `titi` | section Collision | `SecondPreimage.titi` | proof |
| 2359 | local lemma | `rw_ideal_2` | section Collision | `Collision.rw_ideal_2` | proof |
| 2512 | local lemma | `rw_ideal` | section Collision | `Collision.rw_ideal` | proof |
| 2598 | local lemma | `leq_ideal` | section Collision | `Collision.leq_ideal` | proof |
| 2608 | local lemma | `rw_real` | section Collision | `Collision.rw_real` | proof |
| 2634 | lemma | `Sponge_collision_resistant` | section Collision | `Collision.Sponge_collision_resistant` | proof |

## `theories/crypto/prp_prf/Strong_RP_RF.eca`

Lean: `GaudisCrypt/Lib/EC/Strong_RP_RF.lean`, namespace `GaudisCrypt.EC.Strong_RP_RF`.

| EC line | Kind | EC name | Context | Lean name | Role |
| ---: | --- | --- | --- | --- | --- |
| 29 | module | `ARP` |  | `ARP` | declaration |
| 69 | module type | `Sample_t` |  | `Sample_t` | declaration |
| 73 | module | `Direct` |  | `Direct` | declaration |
| 82 | module | `Indirect` |  | `Indirect` | declaration |
| 94 | module | `PRPi'` |  | `PRPi'` | declaration |
| 122 | lemma | `notin_supportIP` |  | — | omitted |
| 131 | lemma | `excepted_lossless` |  | `excepted_lossless` | proof |
| 141 | phoare | `Indirect_ll` |  | — | omitted |
| 154 | lemma | `PRPi'_Indirect_f_ll` |  | — | omitted |
| 162 | lemma | `PRPi'_Indirect_fi_ll` |  | — | omitted |
| 188 | local module | `PRP_indirect_bad` | section Upto | `PRP_indirect_bad` | declaration |
| 230 | local lemma | `PRPi'_Indirect_eq` | section Upto | `PRPi'_Indirect_eq` | proof |
| 237 | lemma | `pr_PRPi'_Indirect_ARP` | section Upto | `pr_PRPi'_Indirect_ARP` | proof (exc E7, E8, E11) |
| 311 | module | `DBounder` |  | `DBounder` | declaration |
| 354 | local module | `FEL` | section CollisionProbability | — | omitted |
| 392 | lemma | `pr_PRFi_collision` | section CollisionProbability | `pr_PRFi_collision` | proof (exc E8) |
| 494 | lemma | `PartialConclusion` |  | `PartialConclusion` | proof (exc E6, E7, E8) |
| 512 | local clone | `Dexcepted.TwoStepSampling` | section PRPi_PRPi'_Indirect | `dexcepted_indirect` | clone |
| 532 | equiv | `eq_Direct_Indirect` | section PRPi_PRPi'_Indirect | `eq_Direct_Indirect` | proof |
| 544 | local equiv | `eq_PRPi_PRPi'_f_Indirect` | section PRPi_PRPi'_Indirect | `eq_PRPi_PRPi'_f_Indirect` | proof |
| 555 | local equiv | `eq_PRPi_PRPi'_fi_Indirect` | section PRPi_PRPi'_Indirect | `eq_PRPi_PRPi'_fi_Indirect` | proof |
| 556 | lemma | `pr_PRPi_PRPi'_Indirect` | section PRPi_PRPi'_Indirect | `pr_PRPi_PRPi'_Indirect` | proof (exc E8) |
| 568 | lemma | `Conclusion` |  | `Conclusion` | proof (exc E6, E7, E8) |
