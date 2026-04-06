下面是一份可直接喂给 Claude Code 的个人版开发计划。定位是：

单人长期维护、优先本地使用、尽量少运维、后续可平滑升级。

我把它写成偏“项目说明书 / 执行规范”的格式，这样你后面可以直接贴给 Claude Code，让它按阶段帮你搭脚手架、写代码、补测试、补文档。

⸻

个人版美国城市研究 / 公共健康空间数据仓库开发计划

1. 项目目标

我要开发一个个人使用为主的地理数据仓库，用于长期收集、整理、查询和复用美国公开的城市研究与公共健康相关空间数据。

这个项目的核心目标不是做企业级平台，也不是一开始就接入所有数据源，而是做一个：
	•	本地可运行
	•	易维护
	•	易扩展
	•	易查询
	•	方便后续做 feature engineering、panel construction、spatial joins
	•	可以大量借助 Claude Code 自动化开发和维护

的个人数据系统。

项目优先服务以下任务：
	1.	下载和保存公开数据原始文件
	2.	将原始数据标准化为 Parquet / GeoParquet
	3.	统一地理主键和年份版本
	4.	构建 tract / block group / county 级主题宽表
	5.	支持后续在 Python、DuckDB、notebook 中快速调用
	6.	为后续 GeoAI / 医疗可及性 / 建成环境 / longitudinal 研究提供稳定底座

⸻

2. 设计原则

2.1 总体原则

系统必须遵循以下原则：
	1.	先做轻量可用版本，不做过度工程化
	2.	Raw 原始数据只追加，不覆盖
	3.	优先文件湖 + DuckDB，不先上复杂数据库
	4.	Geometry 与业务指标分离
	5.	必须保留年份、release、boundary vintage 等版本信息
	6.	Silver 层以标准化 Parquet / GeoParquet 为核心
	7.	Gold 层输出面向实际使用的主题宽表
	8.	优先写确定性脚本，不依赖 agent 临场发挥
	9.	Claude Code 主要负责生成、维护、重构代码，不负责不可控的生产决策
	10.	所有代码必须可复现、可测试、可重跑

2.2 非目标

当前阶段不做以下事项：
	•	不做多用户系统
	•	不做在线产品级 API
	•	不做复杂权限控制
	•	不做分布式集群
	•	不做一开始就全量接入全部数据源
	•	不先引入 Airflow / Dagster / Kubernetes / Spark
	•	不先构建完整 PostGIS 服务层

⸻

3. 技术栈

当前阶段采用以下最小可用技术栈：
	•	Python 3.11+
	•	DuckDB
	•	Pandas 或 Polars
	•	GeoPandas
	•	PyArrow
	•	Shapely
	•	PyYAML
	•	Parquet / GeoParquet
	•	Makefile 或 justfile
	•	pytest
	•	Jupyter Notebook
	•	Claude Code

3.1 当前阶段不引入
	•	PostgreSQL / PostGIS（暂缓，后续按需加入）
	•	对象存储服务（先用本地文件系统）
	•	调度系统（先用 make 命令和 Python CLI）
	•	FastAPI（后续需要时再加）

⸻

4. 项目范围与首批数据集

首批只建设以下 8 类核心数据集：
	1.	Census TIGER/Line
	2.	ACS 5-year
	3.	CDC PLACES
	4.	CDC SVI
	5.	EPA Smart Location Database
	6.	LEHD/LODES
	7.	USDA Food Access Research Atlas
	8.	FEMA NFHL

这些数据集足够覆盖大部分个人研究场景，包括：
	•	人口与社会经济
	•	建成环境与步行性
	•	就业与通勤
	•	健康风险与慢病
	•	食物可及性
	•	洪涝暴露
	•	tract / block group 级跨年面板构建

⸻

5. 目录结构

项目必须采用以下目录结构：

geo_data_hub/
  README.md
  pyproject.toml
  requirements.txt
  Makefile

  data/
    raw/
      census/
      cdc/
      epa/
      usda/
      lehd/
      fema/

    silver/
      boundaries/
      tabular/
      spatial/
      crosswalk/

    gold/
      marts/
      feature_panels/

  catalog/
    datasets.yml
    variables.yml
    geography.yml

  src/
    geo_data_hub/
      __init__.py
      config.py
      paths.py
      logging_utils.py

      ingest/
        census.py
        cdc.py
        epa.py
        usda.py
        lehd.py
        fema.py

      transform/
        standardize_geoid.py
        normalize_columns.py
        build_boundaries.py
        build_crosswalk.py
        build_marts.py

      loaders/
        raw_loader.py
        parquet_loader.py
        catalog_loader.py

      marts/
        demographics.py
        built_env.py
        health.py
        food_access.py
        flood.py

      utils/
        io.py
        geo.py
        validation.py
        dates.py

      cli/
        main.py

  notebooks/
    01_explore_raw_data.ipynb
    02_build_marts.ipynb

  tests/
    test_catalog.py
    test_geoid_standardization.py
    test_crosswalk.py
    test_marts.py

  .claude/
    settings.local.json
    skills/
      ingest-dataset/
        SKILL.md
      normalize-dataset/
        SKILL.md
      build-crosswalk/
        SKILL.md
      refresh-mart/
        SKILL.md


⸻

6. 数据分层规范

6.1 Raw 层

Raw 层用于保存原始下载文件和 API 原始响应。要求：
	1.	不覆盖旧文件
	2.	保留原始文件格式
	3.	路径中保留 source、dataset、release 或年份
	4.	保存下载元信息

推荐路径规范：

/data/raw/{source}/{dataset}/{release_or_year}/...

例如：

/data/raw/census/tiger_line/2024/
/data/raw/census/acs5/2023/
/data/raw/cdc/places/2024/
/data/raw/epa/sld/v3/
/data/raw/lehd/lodes/2022/
/data/raw/fema/nfhl/2025/

6.2 Silver 层

Silver 层是标准化层。所有数据在这里统一为可复用格式。

输出要求：
	•	表格类输出为 Parquet
	•	空间向量输出为 GeoParquet
	•	列名统一为 snake_case
	•	GEOID 标准化
	•	显式包含年份、release、boundary_vintage
	•	字段类型明确

6.3 Gold 层

Gold 层输出我平时真正会使用的主题宽表。

初始目标包括：
	•	mart_tract_demographics_year.parquet
	•	mart_bg_built_env_year.parquet
	•	mart_tract_health_year.parquet
	•	mart_tract_food_access_year.parquet
	•	mart_tract_flood_exposure_year.parquet

⸻

7. Catalog 设计

项目必须使用 YAML catalog 统一管理数据集和变量，而不是把规则散落在代码里。

7.1 datasets.yml

每个数据集至少包含：
	•	dataset_id
	•	source_name
	•	dataset_name
	•	theme
	•	description
	•	official_url
	•	ingest_method
	•	raw_format
	•	primary_geography
	•	temporal_grain
	•	boundary_vintage_rule
	•	update_frequency
	•	raw_path
	•	silver_path
	•	gold_outputs

7.2 variables.yml

每个变量至少包含：
	•	dataset_id
	•	source_variable_name
	•	standard_variable_name
	•	label
	•	definition
	•	unit
	•	value_type
	•	is_additive
	•	default_aggregation_method
	•	recommended_weight_type
	•	denominator_field
	•	notes

关于 is_additive

必须显式标注：
	•	count 类变量通常为 true
	•	median、rate、index 类变量通常为 false

关于 recommended_weight_type

至少支持：
	•	area
	•	population
	•	none

7.3 geography.yml

记录标准 geography 文件与规则，例如：
	•	tract 2020 边界
	•	block group 2020 边界
	•	county 2020 边界
	•	zcta 2020 边界

以及：
	•	geoid 长度
	•	层级关系
	•	上级 geography 对应规则

⸻

8. 地理主键与版本规则

8.1 标准地理单元

项目首期统一支持：
	•	county
	•	tract
	•	block_group
	•	zcta

8.2 每条记录必须尽量具备
	•	geog_type
	•	geoid
	•	year
	•	release
	•	boundary_vintage

8.3 Geometry 管理原则
	•	标准 geography geometry 单独保存为 GeoParquet
	•	指标表默认不重复携带 geometry
	•	只有最终可视化或特殊分析时再 join geometry

⸻

9. Crosswalk 设计

项目必须支持最基础的 crosswalk，以应对不同 geography 或不同边界版本之间的对齐。

首批必须实现：
	1.	block_group -> tract
	2.	tract -> county
	3.	zcta -> tract
	4.	tract_2010 -> tract_2020（如果后续需要历史对齐）

每个 crosswalk 输出至少包含：
	•	from_geog_type
	•	from_geoid
	•	to_geog_type
	•	to_geoid
	•	weight_area
	•	weight_population
	•	source_boundary_vintage
	•	target_boundary_vintage

9.1 聚合规则
	•	面积类、环境暴露类优先使用 weight_area
	•	人口、病例、健康类优先使用 weight_population
	•	若变量 is_additive = true，允许加权求和或直接按上级 geography 聚合
	•	若变量 is_additive = false，必须按变量规则做加权平均或基于分子分母重算

⸻

10. 开发阶段规划

阶段 1：项目脚手架与基础设施

目标

建立可运行的最小项目框架。

任务
	1.	初始化 Python 项目
	2.	建立目录结构
	3.	配置 pyproject.toml / requirements.txt
	4.	编写 config.py 和 paths.py
	5.	编写统一日志工具
	6.	编写基础 CLI 入口
	7.	编写 README
	8.	编写 YAML catalog 样例
	9.	建立 pytest 测试框架
	10.	建立 Makefile 常用命令

产出
	•	项目目录完整可运行
	•	make test 可执行
	•	make lint 或基本格式检查可执行
	•	CLI 可调用空命令

验收标准
	•	新环境一键安装成功
	•	README 写明启动方式
	•	目录和模块命名统一
	•	无硬编码绝对路径

⸻

阶段 2：基础 geography 资源建设

目标

建立标准地理边界文件和 GEOID 规范。

任务
	1.	下载 TIGER/Line 基础边界
	2.	输出 tract / block group / county / zcta 的 GeoParquet
	3.	编写 GEOID 标准化工具函数
	4.	编写 geography catalog
	5.	输出标准 geography 文件到 Silver

产出
	•	silver/boundaries/tract_2020.parquet
	•	silver/boundaries/bg_2020.parquet
	•	silver/boundaries/county_2020.parquet
	•	silver/boundaries/zcta_2020.parquet

验收标准
	•	每个 geography 文件都有合法 geometry
	•	GEOID 长度正确
	•	CRS 统一
	•	测试覆盖 GEOID 标准化逻辑

⸻

阶段 3：数据集接入框架

目标

建立统一 ingest 模板，让新数据集接入尽量标准化。

任务
	1.	设计 ingest base pattern
	2.	为每个 source 建立独立 ingest 模块
	3.	统一下载路径、文件命名、版本记录方式
	4.	在 CLI 中支持：
	•	ingest 单个数据集
	•	ingest 指定年份
	•	list 已配置数据集
	5.	写失败重试和基本异常处理

产出
	•	src/.../ingest/*.py
	•	CLI 命令：python -m geo_data_hub.cli.main ingest ...

验收标准
	•	任一数据集下载可重复执行
	•	不覆盖旧文件
	•	下载日志清晰
	•	错误信息清楚

⸻

阶段 4：标准化处理框架

目标

建立 raw -> silver 的统一转换流程。

任务
	1.	编写字段标准化工具
	2.	编写 GEOID 清洗逻辑
	3.	编写年份字段提取逻辑
	4.	将源数据转换为 Parquet / GeoParquet
	5.	将变量映射到 variables.yml
	6.	统一加入：
	•	dataset_id
	•	year
	•	release
	•	boundary_vintage

产出
	•	normalize_columns.py
	•	standardize_geoid.py
	•	每个数据集的 transform 函数

验收标准
	•	Silver 输出文件字段规范一致
	•	关键变量类型正确
	•	年份和 geography 信息完整
	•	转换后能直接被 DuckDB 读取

⸻

阶段 5：首批 8 个数据集接入

目标

完成 MVP 数据集的 raw 与 silver 层。

数据集顺序建议
	1.	TIGER/Line
	2.	ACS 5-year
	3.	CDC PLACES
	4.	CDC SVI
	5.	EPA Smart Location Database
	6.	USDA Food Access
	7.	LEHD/LODES
	8.	FEMA NFHL

每个数据集任务模板
	1.	配置 datasets.yml
	2.	写 ingest 脚本
	3.	写 transform 脚本
	4.	更新 variables.yml
	5.	输出 silver 文件
	6.	写最小测试

验收标准
	•	每个数据集至少有 1 个 raw 示例和 1 个 silver 输出
	•	每个数据集都能重新跑
	•	每个数据集至少有基础字段说明
	•	至少能在 DuckDB 中完成一次读取和筛选

⸻

阶段 6：Crosswalk 构建

目标

完成最常用 geography 之间的映射文件。

任务
	1.	编写 crosswalk builder
	2.	计算 area-based weights
	3.	预留 population-based weights 字段
	4.	输出到 silver/crosswalk/
	5.	对权重和几何一致性做测试

产出
	•	bg_to_tract.parquet
	•	tract_to_county.parquet
	•	zcta_to_tract.parquet

验收标准
	•	每个 from_geoid 对应权重和接近 1
	•	无明显重复映射错误
	•	支持后续 mart 构建调用

⸻

阶段 7：Gold 主题宽表

目标

生成真正可直接分析使用的主题表。

首批 mart
	1.	tract demographic mart
	2.	block group built environment mart
	3.	tract health mart
	4.	tract food access mart
	5.	tract flood exposure mart

任务
	1.	从 silver 中选取核心变量
	2.	按 geography 和 year 对齐
	3.	执行必要 crosswalk
	4.	输出宽表
	5.	编写变量说明文档

验收标准
	•	每张 mart 可直接供 notebook 调用
	•	列名统一
	•	geography 与 year 明确
	•	可完成一次基础 panel 构建

⸻

阶段 8：查询与分析辅助层

目标

提供个人使用时最常见的调用方式。

任务
	1.	提供 DuckDB 查询模板
	2.	提供 Python helper functions
	3.	提供 notebook 示例
	4.	支持：
	•	根据 geography/year 取变量
	•	读取某个 mart
	•	生成 feature panel
	•	将指标 join 到 geometry

验收标准
	•	通过一个 notebook 完成从 mart 读取到建模前特征表生成
	•	可以在几行代码内取到 tract 级常用变量

⸻

11. Makefile / CLI 规范

系统必须提供固定、可复现的命令，而不是依赖手工点来点去。

建议至少包含：

make install
make test
make ingest_tiger
make ingest_acs
make transform_acs
make build_crosswalk
make build_marts
make refresh_all

CLI 建议至少支持：

python -m geo_data_hub.cli.main ingest tiger
python -m geo_data_hub.cli.main transform acs --year 2023
python -m geo_data_hub.cli.main build-crosswalk bg tract
python -m geo_data_hub.cli.main build-mart demographics --year 2023


⸻

12. 测试与质量要求

12.1 必测内容
	1.	catalog 是否可加载
	2.	GEOID 标准化是否正确
	3.	geography 文件是否存在合法 geometry
	4.	crosswalk 权重和是否合理
	5.	mart 构建是否输出预期字段

12.2 代码要求
	1.	所有函数尽量小而清晰
	2.	尽量避免一个函数承担 ingest + transform + publish 多个职责
	3.	所有路径通过配置文件管理
	4.	不允许硬编码用户本地绝对路径
	5.	尽量写 docstring
	6.	所有异常信息必须可读

⸻

13. Claude Code 的工作方式要求

Claude Code 在本项目中主要负责以下工作：
	1.	生成脚手架代码
	2.	生成和维护 ingest / transform / mart 脚本
	3.	编写和更新 YAML catalog
	4.	编写测试
	5.	重构代码结构
	6.	补充文档
	7.	修复 bug
	8.	给出下一阶段任务建议

Claude Code 不应在没有明确规则的情况下擅自改变：
	•	目录结构
	•	输出文件命名规范
	•	catalog 字段语义
	•	geography 主键规范
	•	现有 mart 命名方式

13.1 Claude Code 的编码规则

Claude Code 生成代码时必须：
	•	优先写简单、可运行、可测试的实现
	•	不做过度抽象
	•	不引入不必要依赖
	•	新增代码前先阅读现有目录和配置
	•	修改文件时尽量保持现有风格
	•	每次改动后同步更新测试与 README
	•	每个阶段都保证代码仍然可运行

⸻

14. Claude Skills 规划

需要建立以下 Claude skills。

14.1 ingest-dataset

用途：给定数据集名，自动补全或更新 ingest 代码、catalog 和测试。

14.2 normalize-dataset

用途：给定数据集名，自动编写标准化逻辑并输出 silver 文件。

14.3 build-crosswalk

用途：构建两个 geography 之间的 crosswalk。

14.4 refresh-mart

用途：刷新某一张主题宽表，并同步更新字段说明。

⸻

15. 每阶段交付要求

每个阶段完成后，Claude Code 都必须输出：
	1.	已完成内容
	2.	新增或修改的文件列表
	3.	如何运行
	4.	如何测试
	5.	当前已知限制
	6.	下一阶段建议

⸻

16. 开发节奏建议

建议按以下顺序推进，不要跳步：

第一周：
	•	完成项目脚手架
	•	完成 geography 基础文件
	•	完成 catalog 初稿

第二周：
	•	完成 ACS、PLACES、SVI 接入
	•	跑通 raw -> silver

第三周：
	•	完成 SLD、Food Access、LODES、NFHL 接入

第四周：
	•	完成 crosswalk
	•	完成首批 marts
	•	输出 notebook 示例

原则是：
每周都要有一个真正可用的结果，而不是只堆“基础设施”。

⸻

17. 成功标准

这个项目的成功不在于“接入了多少数据集”，而在于：
	1.	我能稳定保存原始数据
	2.	我能快速找到和读取标准化数据
	3.	我能按 tract / bg / county 构建分析表
	4.	我能不用每次重新清洗所有原始数据
	5.	我能比较轻松地让 Claude Code 为我新增一个数据集接入流程
	6.	我能在 notebook 中用几行代码拿到可分析的数据

⸻

18. 给 Claude Code 的启动提示词

下面这段可以直接作为你喂给 Claude Code 的初始 prompt：

你正在协助我开发一个个人版美国城市研究 / 公共健康空间数据仓库。这个项目以本地单机使用为主，目标是轻量、长期可维护、方便后续做空间分析和 feature engineering。

请严格遵守以下要求：

1. 优先做简单、可运行、可测试的实现，不要过度设计。
2. 项目采用本地文件湖 + DuckDB + Parquet/GeoParquet 方案，不先引入复杂数据库或调度系统。
3. Raw 层文件只追加不覆盖。
4. Silver 层统一输出标准化 Parquet / GeoParquet。
5. Gold 层输出我日常直接使用的主题宽表。
6. 必须显式保留 geoid、geog_type、year、release、boundary_vintage 等字段。
7. geometry 与业务指标分开存储。
8. 使用 YAML catalog 管理 datasets、variables、geography。
9. 所有代码都要可复现、可读、可测试。
10. 不要擅自改变目录结构、命名规范和 catalog 语义。

开发顺序请按以下阶段推进：
(1) 项目脚手架
(2) geography 基础文件
(3) ingest 框架
(4) transform 框架
(5) 首批 8 个数据集接入
(6) crosswalk
(7) marts
(8) notebook 示例

每完成一个阶段，请输出：
- 修改了哪些文件
- 如何运行
- 如何测试
- 当前限制
- 下一阶段建议

先从“项目脚手架和目录初始化”开始。


⸻

如果你愿意，我下一条可以继续帮你把这份计划再压缩成一个更适合 Claude Code 的 CLAUDE.md 版本。
