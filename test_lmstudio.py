#!/usr/bin/env python3
"""
LM Studio 集成测试脚本
用于验证 webnovel-writer 与 LM Studio 的集成是否正常工作
"""

import sys
import os
import asyncio
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "webnovel-writer" / "scripts"))

from data_modules.config import get_config
from data_modules.api_client import get_client


async def test_lmstudio_connection():
    """测试 LM Studio 连接和基本功能"""
    print("=" * 60)
    print("LM Studio 集成测试")
    print("=" * 60)
    
    # 加载配置
    print("\n[1/4] 加载配置...")
    try:
        config = get_config()
        print(f"✓ 配置加载成功")
        print(f"  - Embedding API: {config.embed_base_url}")
        print(f"  - Embedding 模型: {config.embed_model}")
        print(f"  - Rerank API: {config.rerank_base_url}")
    except Exception as e:
        print(f"✗ 配置加载失败: {e}")
        return False
    
    # 创建 API 客户端
    print("\n[2/4] 创建 API 客户端...")
    try:
        client = get_client(config)
        print("✓ API 客户端创建成功")
    except Exception as e:
        print(f"✗ API 客户端创建失败: {e}")
        return False
    
    # 测试 Embedding 功能
    print("\n[3/4] 测试 Embedding 功能...")
    test_texts = ["这是一个测试句子", "用于验证 LM Studio 集成", "webnovel-writer 项目"]
    
    try:
        print(f"  正在嵌入 {len(test_texts)} 个文本...")
        embeddings = await client.embed(test_texts)
        
        if embeddings:
            print(f"✓ Embedding 成功！")
            print(f"  - 嵌入数量: {len(embeddings)}")
            if embeddings and len(embeddings) > 0:
                print(f"  - 每个嵌入维度: {len(embeddings[0])}")
        else:
            print(f"✗ Embedding 失败，返回空结果")
            return False
    except Exception as e:
        print(f"✗ Embedding 测试失败: {e}")
        print("\n提示:")
        print("  1. 请确保 LM Studio 已启动并且 Local Server 正在运行")
        print("  2. 请检查 LM Studio 中是否已加载 embedding 模型")
        print(f"  3. 请确认配置的模型名称 '{config.embed_model}' 是否正确")
        print("  4. 可以通过访问 http://localhost:1234/v1/models 查看可用模型")
        return False
    
    # 测试 Rerank 功能
    print("\n[4/4] 测试 Rerank 功能...")
    test_query = "小说创作"
    test_docs = [
        "这是一部关于魔法的奇幻小说",
        "机器学习和人工智能的发展",
        "如何写好一部网络小说",
        "今天的天气真不错"
    ]
    
    try:
        print(f"  正在测试 rerank 功能...")
        results = await client.rerank(test_query, test_docs, top_n=2)
        
        if results is not None:
            print(f"✓ Rerank 成功！")
            print(f"  - 返回结果数: {len(results)}")
            for i, res in enumerate(results):
                idx = res.get('index', -1)
                score = res.get('relevance_score', 0)
                print(f"  {i+1}. [文档{idx}] 得分: {score:.4f} - {test_docs[idx]}")
        else:
            print(f"⚠ Rerank 未返回结果（可能配置了非 LM Studio 的 rerank 服务）")
            print(f"  这是正常的，LM Studio 目前不直接支持 rerank 功能")
    except Exception as e:
        print(f"⚠ Rerank 测试失败: {e}")
        print(f"  提示: LM Studio 不直接支持 rerank，你可以使用 Jina AI 等外部服务")
    
    # 清理
    await client.close()
    
    print("\n" + "=" * 60)
    print("✓ LM Studio 集成测试完成！")
    print("=" * 60)
    return True


if __name__ == "__main__":
    success = asyncio.run(test_lmstudio_connection())
    sys.exit(0 if success else 1)
