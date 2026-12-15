# lazylex

[打开英语摘词本](https://wordwizard-reading.stripylemur64.chatgpt.site)

拍照识别英文课文或直接粘贴文字。自动推荐可按 A1 到 C2 筛选，等级根据词频及常见用法估算。指定模式保留全部目标词。每个词只摘录一句，长句用省略号标明节选。照片与收藏留在浏览器中。

## 本地构建

在此目录使用 Python 3.10 或更高版本运行 `python -X utf8 build.py`。首次构建需要联网下载 ECDICT、Tesseract.js 和英文识别模型，脚本会校验文件的 SHA-256。完成后用浏览器打开 `index.html`，可离线使用。

编辑 `ui.html` 后重新构建。该模板包含资源占位符，不能直接运行。第三方许可随生成的页面提供。当前线上版本托管在 ChatGPT Sites，修改此仓库不会自动部署。