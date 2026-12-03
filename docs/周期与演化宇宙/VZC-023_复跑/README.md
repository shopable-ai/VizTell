# VZC-023 · 呼叫中心等待复跑

输入固定为 [Technion 课程归档](https://serveng.technion.ac.il/homeworks/call-center-data/) 的 [NovemberTxt.ZIP](https://serveng.technion.ac.il/files/Homeworks/callcenterdata/NovemberTxt.ZIP)，从 1999 年 11 月的 41,019 行记录中，以 1999-11-01 当地 10:00:00 至 11:00:00（左闭右开）退出语音系统的 PS 呼叫为观察队列。保留跨窗服务及弃呼。实验字节已校验，原始记录由归档方分发。

| 对象 | SHA-256 |
| --- | --- |
| 归档 NovemberTxt.ZIP | 8b14fdc9e0d0bbead85575069aeea75991b9839a0ac2601f3f5b0b6b77b5094b |
| 成员 november.txt | 20df9fc55b894fd8695540e5060e0ed74dc0c6c7ad596d4a97113932e2483511 |

于仓库根目录执行，仅需 curl 与 Python 3.8+ 标准库。

```bash
replay_dir='docs/周期与演化宇宙/VZC-023_复跑'
sample_dir=$(mktemp -d)
curl -fL --retry 2 'https://serveng.technion.ac.il/files/Homeworks/callcenterdata/NovemberTxt.ZIP' -o "$sample_dir/NovemberTxt.ZIP"
python3 "$replay_dir/replay.py" "$sample_dir/NovemberTxt.ZIP" > "$sample_dir/results.json"
cmp "$replay_dir/results.json" "$sample_dir/results.json"
```

如果课程链接变动，从上方归档导航重新定位同月 ZIP 并校验两个散列。若重新打包导致归档校验失败，先核对 ZIP 内成员散列。仅在成员一致或完成输入差异审计后登记新的归档版本。缺原始数据时，汇总可供查阅，实际原始复算待重新取得相同成员。

[结果](results.json) 的 real 含等待、通话与退出分布。synthetic 含确定性排队演算。优先级、队列和服务时钟的口径、容量缺失以及重启条件见[专业正文](../03_服务排队与容量.md)。
