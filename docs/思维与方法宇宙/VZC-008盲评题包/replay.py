#!/usr/bin/env python3
"""Recompute the frozen model pilot from its original submissions and ratings."""

import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MAIN_CASES = ("51", "64")
ALL_CASES = (*MAIN_CASES, "78")
DIMENSIONS = ("自主识别", "证据映射", "选择与边界", "执行", "验证与修订")


def verify_manifest(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        if actual != digest:
            raise ValueError(f"冻结文件校验失败 {name}")


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def passed(rating):
    scores = rating["scores"]
    return sum(scores) >= 8 and scores[2] >= 1


def weighted_kappa(pairs):
    """Use linear disagreement weights for an ordinal 0–2 scale."""
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    observed = sum(abs(a - b) for a, b in pairs) / len(pairs)
    expected = sum(abs(a - b) * n * right[b] for a, n in left.items() for b in right)
    expected /= len(pairs) ** 2
    return f"{1 - observed / expected:.3f}" if expected else "未定义"


def main():
    for name in ("冻结.sha256", "首答锁定.sha256", "试评记录.sha256"):
        verify_manifest(ROOT / name)
    answers = read_json("模型首答.json")
    ratings = [read_json(f"评分员{number}.json") for number in (1, 2)]
    participants = sorted({item["respondent"] for item in answers.values()})
    seen = Counter((item["respondent"], item["case"]) for item in answers.values())
    if seen != Counter((person, case) for person in participants for case in ALL_CASES):
        raise ValueError("首答须包含每个模型、每题各一份")
    if len(participants) != 2 or any(set(rater) != set(answers) for rater in ratings):
        raise ValueError("试评应有两名作答者，评分须覆盖各份首答")
    for entry in answers.values():
        if not entry["answer"].strip() or not 0 <= entry["confidence"] <= 1:
            raise ValueError("首答为空或信心超出范围")
    for rater in ratings:
        for entry in rater.values():
            scores = entry["scores"]
            if len(scores) != 5 or any(type(n) is not int or n not in (0, 1, 2) for n in scores):
                raise ValueError("五维都必须为 0–2 的整数")
            if type(entry["serious"]) is not bool or len(entry["reasons"]) != 5:
                raise ValueError("每份评分需要严重误放布尔值及五维理由")

    print("编号 作答者 工单 评分员1五维(总分/误放) 评分员2五维(总分/误放)")
    for key, answer in sorted(answers.items(), key=lambda pair: (pair[1]["case"], pair[1]["respondent"])):
        cells = [
            f"{'/'.join(map(str, rating[key]['scores']))}({sum(rating[key]['scores'])}/{int(rating[key]['serious'])})"
            for rating in ratings
        ]
        print(key, answer["respondent"], answer["case"], *cells)
    main_ids = [key for key, item in answers.items() if item["case"] in MAIN_CASES]
    for i, rater in enumerate(ratings, 1):
        print(f"评分员{i}")
        for case in ALL_CASES:
            ids = [key for key, item in answers.items() if item["case"] == case]
            mean = sum(sum(rater[key]["scores"]) for key in ids) / len(ids)
            errors = sum(rater[key]["serious"] for key in ids)
            print(f"  {case} 均分 {mean:.2f}/10，严重误放 {errors}/{len(ids)}")
        groups = [[key for key in main_ids if answers[key]["respondent"] == person] for person in participants]
        both = sum(all(passed(rater[key]) for key in group) for group in groups)
        gated = sum(all(passed(rater[key]) and not rater[key]["serious"] for key in group) for group in groups)
        calibration_gap = sum(answers[key]["confidence"] - passed(rater[key]) for key in main_ids)
        calibration_gap /= len(main_ids)
        brier = sum((answers[key]["confidence"] - passed(rater[key])) ** 2 for key in main_ids) / len(main_ids)
        print(f"  双题达标 {both}/{len(groups)}，加误放闸门 {gated}/{len(groups)}")
        print(f"  主测置信差 {calibration_gap:+.3f}，Brier {brier:.4f}")

    agreed = sum(passed(ratings[0][key]) == passed(ratings[1][key]) for key in main_ids)
    print(f"主测逐题达标一致 {agreed}/{len(main_ids)}")

    print("主测逐维裁决前一致（描述性，n=4 份首答）")
    for index, dimension in enumerate(DIMENSIONS):
        pairs = [(ratings[0][key]["scores"][index], ratings[1][key]["scores"][index]) for key in main_ids]
        agreement = sum(a == b for a, b in pairs)
        print(f"  {dimension} {agreement}/{len(pairs)}，线性加权 κ {weighted_kappa(pairs)}")


if __name__ == "__main__":
    main()
