"""Author's scope assignments. Each six-hex prefix is checked for uniqueness.

The scan verifies identities and coverage. The mathematics of each assignment
is an explicit hypothesis comparison and is not inferred by keyword matching.
"""
from collections import Counter, defaultdict

from store import RR, DR, changes, digest


def assignments(reviews):
    groups = {}
    prefix = {did[3:9]: did for did in reviews}
    assert len(prefix) == len(reviews)

    def mark(keys, kind, selectors, note):
        for key in keys.split():
            did = prefix[key]
            assert did not in groups, did
            groups[did] = dict(classification=kind, selectors=selectors, scope=note)

    partial = "PARTIAL_CONSTRAINT"
    context = "CONTEXT_ONLY"
    reject = "TYPE_MAP_REJECTED"
    mark("1A2838", partial, [2],
         "E2/E3 的有源作用图像阶为 2/3。在既定有限比较类内排除唯一强迫，未在原生类别中选出作用。")
    mark("7EA147", reject, [2, 9, 11],
         "对已给配对复形的 C2 平坦联络取顶点规范商。S4 到 S3 的截面仍须选择，无细胞到支撑的等变同一或跨尺度箭头。")
    mark("741015", reject, [0, 4, 8],
         "预给十二带符号端口上的三元超图。分量度数与行平衡的等价不选超图，也不把响应关系变成接触、排斥或细胞支撑关联。")
    mark("BBFDEE", reject, [2, 9],
         "Gen12/K2222 有提升，P4 的投影非满，核自同构阻断 K2222 上的自然截面。有限约化不是物理旋转或细胞支撑范畴。")
    mark("541D10", reject, [1, 8],
         "返回边相关量作用于给定图。相同轮廓及其分离不提供局部尺度或细胞与支撑的关联定义。")
    mark("3248EF", reject, [1, 6, 11],
         "反向融合的三环测试比较固定组合数据。缺少物理尺度系和其上的支撑传输。")
    mark("AFE6DF", reject, [2, 7, 11],
         "扭子上的隐耦合平行移动以既给路径和纤维为前提，不定义混向族、旋转闭包或物理细化函子。")
    mark("012A9B EB92CA", reject, [1, 8],
         "冻结返回轮廓初始化的普通 1-WL 仅在指定有限图类到 n=12/13 验证图级单射。未给物理细胞及其关联或细化。")
    mark("B36C80 4187E7", context, [4, 5, 6, 7],
         "铺球与 Kakeya 既有工作的集合核对。两份源审查以合议为准，保留问题定义，无新原生选择规律。")
    mark("5AD599 8D0277", reject, [9, 11],
         "固定复形上的相对 V4 规范类不提供跨尺度传输。两份审查方向不同，合议要求修订，未接受。")
    mark("661167", context, [11],
         "A3 壳层载体缺陷与带标签状态的等价还需分离字母表。修订中，不能拿来解释支撑传输。")
    mark("E5B855 EBE829 77A9E6 2F8053 87CC4E 2E05A1 25501B 1D6507 17EE25", reject, [2, 7, 9],
         "P11 六坐标算术与其整合、审查。C1/C2 配对、椭圆纤维及条件选择位不能指定原生定向、混向细化或细胞支撑对应。")
    mark("59C48E 94FD58 9554ED", reject, [4, 8, 10],
         "N 耦合、支持集或可计算的模大小依赖具体算术接口。该支持和代价未与细胞排斥、支撑或几何复杂度函子对齐。")
    mark("AFDE2D AC1151 8D5946 610CB2 2EA60F 835110 5384A7 7D7025 EBB9B3 5AE912", context, [],
         "超几何、CM 或有限域算术中的映射、对称与截断。没有从其底环到带物理尺度和支撑的对象的函子。")
    mark("A1CDCE B819FB 7D38DB 4558F5 E001B0 51103D A833B5 EA5EFB", context, [],
         "因子、平方壳、素坐标、CRT 与相关既有工作。其输入和可辨识成本均属算术观察器。")
    mark("6FAD20 A8E01D 053D71 43341B 5DF571", context, [],
         "AP 表的余子式、协方差与正性。相应参数与矩阵不带原生平移或几何支撑语义。")
    mark("3989A9 2ADE17", context, [],
         "Weil 类的代数循环或变形对象。没有将代数几何中的对偶或变形解释为本题的细胞与物理尺度。")
    mark("0253D8 7EAFB9", context, [],
         "Joukowski 算术或外部文献边界。双曲线的参数变换不赋予原生几何作用。")
    mark("B02CEB 9766FC 8C4DDD A550BA 7605C2 FE4AE5", context, [],
         "形状矩或离散缺额的特定证书与预算，未把预算等同于原生几何复杂度。")
    mark("9BDDF6 9B7229", context, [], "控制恢复或公共数学再进入的范围记录，未提供新的选择公理。")

    # Original accepted evidence and retained background are explicit too.
    mark("B84D90", partial, [2],
         "FCC 载体上的 K4 星与 S4 作用给出必要的代数约束，不给全原生旋转群。")
    mark("BFFACB", partial, [2, 7],
         "带符号 K4 的二重提升可分裂，冻结原生接口仍阻断所需提升。保留障碍的精确语言范围。")
    mark("6E76AE 8F7328", context, [0, 2], "首壳多面体分类不选择原生接触或旋转作用，使用两审查合议。")
    mark("A43FBD", reject, [1, 6, 11], "效果合成的中性细分没有独立给定几何尺度或支撑在其上的作用。")
    mark("082CBB", reject, [8, 9], "隐藏载体的条件规范性仍需附加公理，不导出细胞支撑关联或其等变同一。")
    mark("835217 BE8CEE 036CC4 B09B83", context, [2, 7],
         "旧载体的分块构造语言、克隆积、图册读出或既有工作对照。作为背景保留，不在这里提升历史作用范围。")
    mark("CE3F00 595420 693347 FFC405", context, [0, 1, 2, 3],
         "第一组先行问题、外部接触图和覆盖等提供目标或比较对象，没有直接给原生选择。")
    mark("523AA0 F69279", context, [4, 5, 6, 7],
         "铺球与方向覆盖的单项比较不增补其后整合所缺的原生接口。")
    mark("537325 6A6587", context, [8, 9, 10, 11],
         "Mahler 对偶支撑比较及整合保留最后一组目标，不把外部对偶自动搬到细胞。")
    mark("A4DD8E EE08E8 27BDB9 B3540B 27874C 2AF035 0E83D9 212624 856992 8D7B10 67A98D 2BB5D1",
         reject, [1, 6, 8, 11],
         "形式模型、图和返回探针上的可表示性、下降或分离。物理尺度、细胞关联及其传输仍缺类型映射。")
    mark("0406E8 58E2B5 515260 136693 7FFF5E A09122", reject, [2, 7],
         "三轴或六轴导出的观测代数不规定原生旋转作用和随尺度变化的混向族。")
    mark("B25F4F E4C529 5172DE 5F2D4A 7B6798 42C1D2 AA8EF9 4FB0B2 CF0435",
         reject, [0, 8, 9, 11], "Seed6 固定配对、装饰与拼接的可行性需要预给载体，不能代入整套物理关联与细化契约。")
    mark("329853 1792FF 19F816", context, [0, 4, 8],
         "给定链接、闭包或 FCC/HCP 复形上的局部或全局可实现性，不在这里反推原生关系公理。")
    mark("00BD83 9C519B", context, [9, 11], "对角规范或整数关系格上的同构没有跨物理尺度的细胞支撑函子。")
    mark("674A8E A5FE74 FDE232 731EAD 938D0D 483F90 5B359F DDE3AE 289F11 9AD827 FCD1AD 4BB891 "
         "C096BE 9965FC 3E7A17 7019EA 98ED3B 78A3B9 6D005A 325B95 617164 C61B1B FAAE32 FB2EA1 "
         "EED673 37DE65 7AF6B6", context, [], "既有算术、计数或信息读出背景，未给出原生几何契约的输入输出映射。")
    mark("B3FA3B BE84D7 6517F9 519221 9291E2 1EAA7A ED785B", context, [],
         "既有有限域或 p 进算术背景，无细胞、物理平移与支撑映射。")
    return groups


def survey(db, results, reviews, summary):
    groups = assignments(reviews)
    decisions = summary["decisions"]
    additions = changes(db)
    fresh = set(additions[DR])
    rows = {}
    active = []
    by_index = defaultdict(set)
    cross = Counter()
    for did, (name, raw) in reviews.items():
        rid = raw["result_id"]
        verdict = decisions.get(rid, {})
        ruling = verdict.get("disposition")
        admitted = did in verdict.get("reviews", [])
        is_positive = admitted and ruling == "ACCEPTED"
        why = summary["excluded_reviews"].get(did, [])
        assert admitted != bool(why)
        if is_positive:
            assert did in groups and raw["disposition"] == "ACCEPTED"
            active.append(did)
            claim = groups[did]
            assert set(claim["selectors"]) <= set(range(12))
            if claim["classification"] == "PARTIAL_CONSTRAINT":
                for index in claim["selectors"]:
                    by_index[index].add(rid)
            if did in fresh:
                cross[claim["classification"]] += 1
        rows[did] = dict(result=rid, task=raw["task_id"], added=did in fresh,
                         result_added=rid in additions[RR], recorded=raw.get("disposition"),
                         excluded_for=why, counted=is_positive,
                         result_ruling=ruling, effective_authority=verdict.get("authority"),
                         record=db.bound(name), raw_result=db.bound(results[rid][0]))
        if did in groups:
            rows[did]["type_test"] = groups[did]
        if admitted:
            assert raw["result_record_path"] == results[rid][0]
            rows[did]["review"] = db.bound(raw["review_path"])
    assert len(active) == 142 and len({rows[i]["result"] for i in active}) == 139
    assert set(by_index) == {2, 7} and len(by_index[2]) == 3 and len(by_index[7]) == 1
    assert cross == dict(CONTEXT_ONLY=36, TYPE_MAP_REJECTED=20, PARTIAL_CONSTRAINT=1)
    added_yes = [did for did in fresh if rows[did]["recorded"] == "ACCEPTED"]
    visible = [did for did in added_yes if not rows[did]["excluded_for"]]
    contributing = [did for did in added_yes if rows[did]["counted"]]
    new_targets = {rows[did]["result"] for did in contributing}
    assert [len(t) for t in (added_yes, visible, contributing, new_targets)] == [83, 58, 57, 56]
    old = sorted(rows[did]["result"] for did in contributing if not rows[did]["result_added"])
    assert [rid[3:9] for rid in old] == ["13ED25", "2D43CC", "3C5E7A", "B5DB25", "C5769D"]
    all_counts = Counter(groups[i]["classification"] for i in active)
    return dict(records=rows, positive_review_inputs=all_counts,
                added_positive_inputs=cross, added_positive_inputs_on_old_results=old,
                effective_partial_inputs={i: sorted(ids) for i, ids in by_index.items()},
                added_accepted_source_rows=len(added_yes), admitted_among_added_accepted=len(visible),
                contributing_among_added_accepted=len(contributing),
                distinct_results_of_contributing_additions=len(new_targets))
