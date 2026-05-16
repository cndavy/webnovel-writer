# 使用 LM Studio 本地模型配置指南

本指南将帮助你将 webnovel-writer 项目配置为使用 LM Studio 本地运行的大模型，实现完全离线的小说创作体验。

## 前置条件

- 已安装 [LM Studio](https://lmstudio.ai/)
- 已安装 webnovel-writer 项目及其依赖

## 步骤 1：配置 LM Studio

### 1.1 下载和安装 LM Studio

访问 [LM Studio 官网](https://lmstudio.ai/) 下载并安装适合你操作系统的版本。

### 1.2 下载 Embedding 模型

1. 启动 LM Studio
2. 进入 **Models** 标签页
3. 搜索并下载适合的 embedding 模型：
   - **推荐**：`nomic-ai/nomic-embed-text-v1.5`（平衡性能和质量）
   - 轻量级：`sentence-transformers/all-MiniLM-L6-v2`
   - 高质量：`BAAI/bge-small-en-v1.5`

### 1.3 启动本地服务器

1. 进入 **Local Server** 标签页
2. 在左侧选择你下载的 embedding 模型并点击 **Load**
3. 点击 **Start Server** 按钮启动服务
4. 确认服务器运行在 `http://localhost:1234`（默认端口）

### 1.4 验证服务器运行

你可以通过以下命令验证 LM Studio 服务器是否正常运行：

```bash
curl http://localhost:1234/v1/models
```

如果成功，你应该能看到你加载的模型信息。

## 步骤 2：配置 webnovel-writer

### 2.1 创建配置文件

在项目根目录下，复制 LM Studio 配置示例文件：

```bash
cp .env.lmstudio.example .env
```

### 2.2 修改配置

打开 `.env` 文件，根据你的 LM Studio 配置进行修改：

```bash
# Embedding 配置（使用 LM Studio 本地）
EMBED_BASE_URL=http://localhost:1234/v1
EMBED_MODEL=text-embedding-nomic-embed-text-v1.5  # 替换为你实际加载的模型名称
EMBED_API_KEY=local

# Rerank 配置（LM Studio 不支持，使用 Jina AI 免费服务）
RERANK_BASE_URL=https://api.jina.ai/v1
RERANK_MODEL=jina-reranker-v3
RERANK_API_KEY=your_jina_api_key  # 替换为你的 Jina AI API Key
```

**注意**：
- `EMBED_MODEL` 的值需要与 LM Studio 中显示的模型名称完全一致
- 你可以通过 `http://localhost:1234/v1/models` 查看准确的模型名称

### 2.3 获取 Jina AI API Key（用于 Rerank）

由于 LM Studio 目前不支持 rerank 功能，我们推荐使用 Jina AI 的免费 rerank 服务：

1. 访问 [Jina AI 官网](https://jina.ai/) 注册账号
2. 在控制台中创建 API Key
3. 将 API Key 填入 `.env` 文件的 `RERANK_API_KEY`

## 步骤 3：验证配置

完成配置后，你可以通过以下方式验证：

1. 确保 LM Studio 服务器正在运行
2. 初始化一个新的小说项目或使用现有项目
3. 运行 `/webnovel-write` 等命令测试功能

## 备选方案：不使用 Rerank

如果你希望完全离线运行（不使用任何外部 API），可以修改代码以禁用 rerank 功能，只使用 BM25 和向量检索。

## Troubleshooting

### 问题 1：无法连接到 LM Studio

- 确认 LM Studio 的 Local Server 已启动
- 检查端口是否正确（默认是 1234）
- 确认防火墙没有阻止连接

### 问题 2：Embedding 模型加载失败

- 确认模型名称正确
- 在 LM Studio 中重新加载模型
- 检查 LM Studio 日志查看详细错误信息

### 问题 3：检索效果下降

- 尝试使用更高质量的 embedding 模型
- 调整 `vector_top_k` 等检索参数
- 考虑仍使用 Jina AI 的 rerank 服务提升效果

## 推荐模型配置

### 平衡型（推荐）
- Embedding: `nomic-ai/nomic-embed-text-v1.5`
- Rerank: `jina-reranker-v3`

### 轻量型
- Embedding: `sentence-transformers/all-MiniLM-L6-v2`
- Rerank: `jina-reranker-v3`

### 高质量型
- Embedding: `BAAI/bge-large-en-v1.5`
- Rerank: `jina-reranker-v3`

## 总结

通过以上配置，你现在可以：
- 使用本地 LM Studio 运行的 embedding 模型
- 保持大部分功能的离线运行
- 节省 API 费用并保护隐私
