# learningCatHD.github.io

王政个人主页。纯静态单页，无构建步骤。

```
docs/index.html       页面（样式与脚本内联）；GitHub Pages 从 main 的 /docs 发布
docs/assets/awards/   证书照片（已压缩）
docs/p/               旧版详情页链接的跳转页
```

## 本地预览

    python3 -m http.server 8765 --directory docs

## 发布

推送到 main 分支即可，Pages 发布源为 main /docs。

## 维护约定

- 数字一律注明测量口径；实验数据与线上数据分开写。
- 客户、合作方名称和合同金额不上站，用行业 + 规模描述。
- 奖项名次以证书 / 奖牌原文为准。
