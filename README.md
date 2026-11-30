# 王政 · 项目作品集

这是为 `learningcathd.github.io` 准备的静态个人作品集。

## 更新项目

在 `projects.json` 中维护项目亮点、个人角色、领域、技术关键词和公开来源。每个条目的 `id` 是公开网址的一部分。新增或修改项目后运行：

```sh
python3 build.py
python3 -m http.server 8080 --directory docs
```

在浏览器打开 `http://localhost:8080`。生成的 `docs/index.html` 可以直接浏览。JavaScript 为索引提供搜索、筛选和详情定位。

## GitHub Pages

发布来源为 `main` 分支的 `/docs` 目录。提交 `projects.json` 与重新生成的 `docs/index.html`，一起推送到发布分支。
