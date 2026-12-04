# 播客英语精听

用英文播客练听力的学习记录：每集一个会话，精听后整理成复习笔记。

- **复习网站**：https://kokobantz.github.io/podcast-english/ （先听后看：听音频 → 英文 → 中文，默认复习昨天的内容，每张卡片连续听懂 3 次才算过）
- 单集笔记：[episodes/](episodes/README.md)
- 生词总表：[vocab-bank.md](vocab-bank.md)
- 学习者档案：[learner-profile.md](learner-profile.md)

网站源文件在 `docs/`，数据在 `docs/days.json`，音频由 `python scripts/make_audio.py` 生成（Microsoft 语音合成，经 `edge-tts`）。推送到 `main` 后由 GitHub Pages 自动发布。
