# Decorated Carrier 冻结检查器的实际计数

一代交付的短返回和长证明都记录 `PASS checks=8384`。二代维护刊要求保持原检查器字节并重现这一行。我们从历史物化提交取出原件执行，退出码为零，实际首字段为 **`PASS checks=8193`**。后续字段逐项符合记录。复算得到五组断言数 25、29、3484、4577、78，合计 8193，与原记载差 191。五个固定哈希种子和三次随机种子得到相同计数。现有证据支持保存数学输出，也支持保留这个可复现的计数差异。[历史检查器](https://github.com/awdawmip/enterprise-math/blob/5cdcfaae75881b057c3c992f1d4f0b67cb1c47bd/research_checks/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_CHECK_20260901.py) · [短返回的记录值](https://github.com/awdawmip/enterprise-math/blob/5cdcfaae75881b057c3c992f1d4f0b67cb1c47bd/research_returns/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_RETURN_20260901.md#L47) · [长证明的记录值](https://github.com/awdawmip/enterprise-math/blob/5cdcfaae75881b057c3c992f1d4f0b67cb1c47bd/research_artifacts/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT/full_research_return_20260901.md#L676)

在含该提交的仓库中运行下列命令即可复现。原检查器的 Git blob 为 `173b84f3855b98a52c87bcbb9898b7fa1396723f`。

```sh
git show 5cdcfaae75881b057c3c992f1d4f0b67cb1c47bd:research_checks/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_CHECK_20260901.py | python -I -S -B -
```

一代结果的原始输出清单只登记了短返回。9 月 1 日审阅将修订送往二代以补齐证据绑定，9 月 2 日审阅接受数学内容并指向已经关闭的父目标。两份签名记录均应保留。它们已经按确切集合登记；接收记录不选择操作性结论。下一次合议可以直接检验上述 191 次差异对二代严格复现条件的影响。[要求修订的审阅](https://github.com/awdawmip/enterprise-math/blob/d45d716ff0dd19ecf3969af36d12ec9f728ecab1/research_result_reviews/RR-AA2C14AA62C19342EB97/DR-8D02777A882DB5E95E45.json) · [接受数学内容的审阅](https://github.com/awdawmip/enterprise-math/blob/d45d716ff0dd19ecf3969af36d12ec9f728ecab1/research_result_reviews/RR-AA2C14AA62C19342EB97/DR-5AD5991225D69E8C1F56.json) · [双审接收记录](../../../research_review_intakes/RR-AA2C14AA62C19342EB97/RVI-EC79C9B76C6F859F5F62.json)
