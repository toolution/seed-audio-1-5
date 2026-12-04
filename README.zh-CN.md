# 豆包 Seed Audio 1.5 使用指南、试听案例与 API 接入

[English](README.md) · [效果试听](docs/demos.md) · [API 快速开始](docs/api.md) · [场景与提示词](docs/use-cases.md) · [开发者实践](docs/projects.md)

Seed Audio 1.5 是字节跳动 Seed 团队发布的音频创作模型。可以根据文字、参考音频或视频生成对白、环境声与音效，也可以给视频做跨语种翻配，或从混音里拆出可编辑的音轨。这里是独立的使用指南。 [Seed Audio Wiki](https://seedaudio.wiki/)（英文） · [模型发布页](https://seed.bytedance.com/seedaudio1_5)

| 你想做什么 | 从哪里开始 | 试听时重点检查 |
| --- | --- | --- |
| 用脚本生成旁白、播客、有声书或多角色对话 | [文生音频代码](docs/api.md#fal-python-and-nodejs) | 台词有没有漏读，角色是否好区分 |
| 给无声视频补对白、拟音和环境声 | [产品视频配声模板](docs/use-cases.md#sound-for-a-product-video) | 音效有没有踩中画面动作，对白是否清楚 |
| 把中英文视频翻配成其他语种 | [视频翻配试听和接入](docs/demos.md#video-translation) | 人名术语、说话停顿、字幕和画面时间 |
| 从成品混音中提取人声、音乐和音效 | [音频拆轨试听和接入](docs/demos.md#stem-separation) | 每条轨残留了多少其他声音 |
| 接到剪辑、节点或 Agent 工具里 | [达芬奇、ComfyUI、MCP 实践](docs/projects.md) | 能否预览、保留分轨、回到原剪点 |

## 怎么开始

1. 先听[官方样例和平台示例](docs/demos.md)。翻配和拆轨适合先听原始输入，再听输出。
2. 不写代码可以打开 [fal Playground](https://fal.ai/models/bytedance/seed-audio-1.5/text-to-audio) 试短台词。官方发布文同时列出 Dreamina。 [官方发布说明](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)
3. 需要接入时，从[API 快速开始](docs/api.md)复制 Python、Node.js 或 cURL 示例。没有密钥时，可以先用 Python 的 `--dry-run` 看请求结构。

官方公布单次最长 6 分钟、最多 6 条参考音频。时长、文件规格和输出字段要按所用平台的接口核对。建议先跑一段短素材，检查对白、事件时间点和轨道，再处理完整项目。 [模型能力与评测](https://seed.bytedance.com/seedaudio1_5)

欢迎通过 [GitHub Issue](https://github.com/toolution/seed-audio-1-5/issues/new?template=showcase.yml) 提交可公开试听的案例或可复现的项目。
