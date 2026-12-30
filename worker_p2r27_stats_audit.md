# Worker/统计审计（运行前；由本会话子代理返回，2026-12-30）
只读未改。1) 分母/损耗/并列：已核255−70−32=153；20对=40独立doc零重叠；cos .854–.874（低于24的.875–.921）。n=实际eligible clean；all@5 primary；all/any/docrep/cand_all分母n，micro分母2n，转移分母n。损耗20→usable→det→audit→eligible逐因列数闭合。cos≥.90为空集，敏感性阈值须事前冻结（改用cos≥.86），另报LOO/multi子集；cand_all是池上界。与P2R-24仅并列，注明n/作者家族/cos带/异质性不同、同corpus同栈非独立；低cos≠跨域；不pool/合分母/比差值。
2) chunk/翻译：0命中或跨chunk/doc整query判ineligible计损耗，不记0覆盖；multi按acceptable集合并报告/敏感性；不得预设单chunk（24恰1块仅观察）。翻译验收事前冻结：JSON/pid、query_en非空、无CJK、实体数字保留、无新数字；重试败即Stop；无回译，不称验证。
3) Stop/禁语：文档重叠/泄漏、非40独立doc、cos越带、调用/解析重试败、<8 eligible不补题、clean批次/判定未冻/分歧、hash/栈/prompt漂移、token>512/NaN/非100 unique、事后改题/指标/分母。禁语：复现、验证/确认、显著、优于/提升、独立审计、无偏、金标准、因果、泛化、accuracy、趋势、代表池、随机；称同族审计/探索性描述，confirmatory_supported=0。
4) 易误读：同corpus同栈、greedy续取下一档cos、P2R-24可见（post-hoc）⇒非独立，不得称复现/验证/泛化；作者家族与cos/难度共变不可归因；单条5–12.5pp、无p/CI；DeepSeek兼作者/审计/翻译≠独立；cand_all≠recall、any必要非充分；0命中排除后分母为选择后样本；answer按实际n不套10。
