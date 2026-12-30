# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-30）
结论：条件性成立，仅作 post-hoc 描述性配对计数（无 p/CI/bootstrap、不 pool、confirmatory_supported=0）。
实测：五 bank 查询数 24/8/10/12/13=67；P2R31 无 full-100 raw 排除。DB：旧 1241 chunks（title 253/body 988）；P2R28 新 760（title 141/body 619）；P2R31 DB 不参与。五 bank gold acceptable∩title-only=0（44/18/20/28/30）；P2R-11 gold acceptable_if_heading_included 与 acceptable 有 1 处不同（HQ09-B [902] vs [902,903]），沿用 acceptable。
冻结 raw 完整性：五 bank 每 query BASE/RERANK 100 唯一 ID，RERANK 是 BASE 的排列；scores_aligned_to_base 长度 100，按 (-score,chunk_id) 排序恰复现 RERANK（五 bank 全 0 mismatch）；复算冻结 BASE/RERANK/FUSE 指标与 rows 0 mismatch。
字段缺口：仅 RERANK 有 100 分数数组（scores_aligned_to_base）；BASE/FUSE 无冻结分数。正控改为：BASE/dense/BM25/FUSE ID 列表全等（P2R16/24/27/28 有 dense/bm25 组件；P2R13 组件在 p2r12_retrieval_raw，已核 base==p2r12 EN_RRF_B100 0 mismatch）+ RERANK 全 100 分数 maxabs≤1e-4 + 重复/乱序 maxabs≤1e-4、top5 mismatch=0；P2R13 无 frozen FUSE full-100，FUSE 正控比 top5/10。
陷阱：五 bank(n67)非六；旧4同库；13/16共享 doc/chunk632；跨DB同ID(64,275)非同块；body语料≠body输入（dense/BM25仍heading+text、BM25重算IDF/avgdl；RERANK_nf=text）；2units/query；all5=AND、micro=2n、cand_all池须100；方向不预设。
Stop：gold含title-only(现0)；哈希/100ID缺重；正控ID≠冻结或diff>1e-4/不稳；池<100；token>512；改定义/删bank/补指标即停。
禁语：修复/提升/改善/优于/证明/验证/确认/泛化/复现/独立/显著/因果/稳健/有效/可靠/准确率/accuracy/支持/一致；只报post-hoc描述差，无p/CI/bootstrap。
