# Antibody–Antigen Interface Workflow

从抗原–抗体复合物 PDB 开始，完成界面接触筛选、残基对汇总、CDR/paratope 映射、hotspot 候选筛选和 ChimeraX 可视化的可重复工作流。

> 本仓库提供通用脚本、模板和方法说明，不包含特定研究项目的 PDB、密度图、分析结果或出版图件。上传数据前请确认公开权限，并检查是否含未发表或受限信息。

## 分析流程

```text
复合物结构与链注释
        ↓
重原子接触（src/01_find_contacts.py）
        ↓
候选相互作用注释和残基对汇总（src/02_annotate_contacts.py）
        ↓
抗体编号 / CDR 映射（可选，docs/cdr-hotspot-mapping.md）
        ↓
结合结构背景、几何和独立证据筛选 hotspot 候选
        ↓
ChimeraX 整体图、界面图、互作细节图
        ↓
人工核验、结果记录和可发布文件审查
```

完整操作步骤见 [docs/analysis-workflow.md](docs/analysis-workflow.md)，CDR/IMGT 映射见 [docs/cdr-hotspot-mapping.md](docs/cdr-hotspot-mapping.md)，ChimeraX 制图见 [docs/chimerax-figures.md](docs/chimerax-figures.md)。每个项目可从 [templates/analysis_record_template.md](templates/analysis_record_template.md) 建立分析记录。

## 快速开始

需要 Python 3.10+。在仓库目录下运行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 示例：A、B 是抗原链；E、G 是抗体链；4.0 Å 是初筛阈值
python src/01_find_contacts.py data/my_complex.pdb \
  --antigen-chains AB --antibody-chains EG --cutoff 4.0 \
  --outdir results/my_complex

python src/02_annotate_contacts.py results/my_complex/atom_contacts.csv \
  --antibodies "mAb-1:E,G" --outdir results/my_complex
```

链 ID 必须按输入 PDB 中的实际链标识填写；运行前先核对抗原、抗体重/轻链与模型/生物学组装。当前脚本读取 PDB `ATOM` 记录，不读取 mmCIF，也不自动判断链身份。

## 主要输出

| 文件 | 内容 |
| --- | --- |
| `atom_contacts.csv` | 截断距离内的抗原–抗体重原子对 |
| `residue_contacts.csv` | 去重的抗原–抗体残基对 |
| `annotated_contacts.csv` | 原子接触及启发式候选类型 |
| `residue_pair_summary.csv` | 按抗体和残基对汇总的最短距离、候选类型和原子对计数 |

这些结果是几何筛选和候选注释，不等同于结合能、因果热点或实验验证。解释边界和质量控制要求见工作流文档。

## 仓库内容

```text
src/                 PDB 接触筛选与候选类型注释脚本
templates/           ChimeraX 命令模板、分析记录模板
docs/                标准流程、CDR 映射、制图和 GitHub 发布说明
data/                本地输入目录（默认忽略）
results/             本地输出目录（默认忽略）
```

最终图件如需随仓库发布，请只加入已获准公开、体积适当且经过人工检查的文件；不要把完整 ChimeraX session、原始 map 或未经脱敏的项目结果直接提交。

## 适用范围与限制

- 当前接触脚本面向 PDB 格式蛋白质复合物，不支持 mmCIF、配体介导界面或自动生物学组装生成。
- 相互作用标签由原子名称、残基类型和距离规则启发式生成；请在 ChimeraX 或专门分析工具中核验几何。
- hotspot 是综合证据支持的候选位点，需结合序列保守性、结构质量、溶剂可及性、独立计算或突变/结合实验评估。
- 比较不同复合物时统一输入结构处理、链定义、截断值、编号方案和软件版本。

## 引用与许可

请在使用时引用 UCSF ChimeraX，以及输入结构、抗体编号工具和其他分析软件的原始来源。代码按 [MIT License](LICENSE) 发布；这不替代结构数据及第三方软件各自的许可要求。
