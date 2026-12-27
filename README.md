# Howie (Haonan) Wang 的主页

网址：https://haonanwang628.github.io/

在 GitHub 上点开文件 → 点右上角铅笔图标 → 改完点 **Commit changes**，一两分钟后网站自动更新，不需要在电脑上构建。

## 哪个文件管哪一部分

| 文件 | 网站上的哪一部分 |
|---|---|
| `_config.yml` | 左侧栏：名字（`author: name`）、简介（`bio`）、邮箱、头像、社交链接 |
| `_data/navigation.yml` | 顶部导航（News、About Me、Publications、CV、Conference Deadlines） |
| `_pages/includes/news.md` | 🔥 News |
| `_pages/includes/research_interests.md` | 🤔 Research Interests |
| `_pages/includes/intro.md` | 👋 About me |
| `_data/publications.yml` | 📖 Publications 里的论文（标题、作者、会议/期刊、年份、链接、featured） |
| `_pages/includes/pub.md` | 📖 Publications 的排版（一般不用改） |
| `_pages/includes/talk.md` | 📋 Invited Talks |
| `_pages/includes/service.md` | 🛫 Professional Service |
| `_pages/includes/teaching.md` | 👨‍⚖️ Teaching Experience |
| `_pages/includes/employment.md` | 🛎 Employment |
| `_pages/includes/education.md` | 📖 Educations |
| `_pages/includes/honers.md` | 🎖 Honors and Awards |
| `_pages/includes/software.md` | 🖥️ Software & Intellectual Property、UniteMind AI、Selected Competition Awards |
| `_pages/includes/mentoring.md` | 👨‍💻 Mentoring Experience |
| `_pages/includes/collaborate.md` | 🤝 Collaborators |
| `_pages/about.md` | 各部分的先后顺序（现在是 News → Research Interests → About me → Publications → …） |
| `cv/Haonan_Wang_CV.pdf` | 顶部导航的 CV。换简历：上传同名文件覆盖（文件名要写全 `.pdf`） |
| `_data/scholar.yml` | 引用数，由程序每 3 小时自动更新，不用手动改 |

## 小提示

- `.md` 文件是 Markdown：`**粗体**`、`[文字](链接)`、`- ` 开头是列表。
- `publications.yml` 里每篇论文以 `- title:` 开头，下面几行前面空两格，文字放在引号里。
- 改完如果网站没变化：打开仓库的 **Actions**，看最近一次 “pages build and deployment” 是不是红色。红色说明哪里写错了，点进去能看到是哪个文件。

## 来源

模板：[AcadHomepage](https://github.com/RayeRen/acad-homepage.github.io)（MIT License）。
