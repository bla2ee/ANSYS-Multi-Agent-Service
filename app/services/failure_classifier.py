from typing import List, Dict, Tuple


SUGGESTION_MAP = {
    "negative_volume": [
        "局部网格加密或重网格",
        "降低时间步或使用自适应步长",
        "检查材料参数是否导致过度非线性",
    ],
    "nonconvergence": [
        "增加阻尼/松弛因子",
        "减小步长并启用自动步长控制",
        "简化接触或逐步加载",
    ],
    "contact_issue": [
        "调整接触罚因子或接触刚度",
        "检查接触对定义与接触搜索",
        "使用更平滑的加载路径",
    ],
    "timestep_too_small": [
        "降低加载速率或使用多阶段加载",
        "增加数值阻尼",
        "检查网格畸变并加密",
    ],
    "mesh_quality": [
        "优化网格质量（扭曲、长宽比）",
        "在高梯度区域局部加密",
        "修复几何缺陷（小面、裂缝）",
    ],
}


def classify_from_events(events: List[Dict[str, str]]) -> Tuple[str, float, List[str], List[str]]:
    if not events:
        return "unknown", 0.2, [], ["提供更多日志片段"]

    tags = [e["tag"] for e in events]
    top = max(set(tags), key=tags.count)
    confidence = min(0.9, 0.5 + tags.count(top) * 0.1)
    evidence = [e["line"] for e in events if e["tag"] == top][:5]
    suggestions = SUGGESTION_MAP.get(top, ["检查求解器设置与材料参数"])
    return top, confidence, evidence, suggestions
