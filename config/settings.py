"""
应用配置管理模块
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional
from pydantic_settings import BaseSettings
from pydantic import field_validator
from enum import Enum


BASE_DIR = Path(__file__).resolve().parent.parent

class LLMProvider(str, Enum):
    """LLM服务提供商枚举"""
    LOCAL_VLLM = "local_vllm"
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    QWEN = "qwen"
    CUSTOM = "custom"

class ClassificationTask(str, Enum):
    """分类任务类型枚举"""
    RISK_ASSESSMENT = "risk_assessment"
    INDUSTRY_CLASSIFICATION = "industry_classification"
    SKILL_ANALYSIS = "skill_analysis"
    CUSTOM = "custom"

class Settings(BaseSettings):
    """应用配置类"""
    
    # 应用基本配置
    app_name: str = "智能分类器"
    app_version: str = "2.0.0"
    debug: bool = False
    
    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8010
    
    # LLM配置
    llm_provider: LLMProvider = LLMProvider.CUSTOM
    llm_api_key: str = "EMPTY"
    llm_base_url: str = "http://127.0.0.1:8081/v1"
    llm_model: str = "Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf"
    llm_temperature: float = 0.7
    llm_max_tokens: int = 4096
    llm_timeout: int = 180
    
    # 分类任务配置
    default_task: ClassificationTask = ClassificationTask.RISK_ASSESSMENT
    batch_max_concurrent: int = 1
    
    # 文件处理配置
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_file_types: list = [".xlsx", ".xls", ".csv"]
    upload_path: str = "uploads"
    output_path: str = "outputs"
    
    # 数据库配置（预留）
    database_url: Optional[str] = None
    
    # 缓存配置
    enable_cache: bool = True
    cache_ttl: int = 3600  # 1小时
    
    @field_validator('upload_path', 'output_path')
    def create_directories(cls, v):
        """确保目录存在"""
        path = Path(v)
        if not path.is_absolute():
            path = BASE_DIR / path
        path.mkdir(parents=True, exist_ok=True)
        return str(path)
    
    model_config = {
        "env_file": str(BASE_DIR / ".env"),
        "env_prefix": "CLASSIFIER_",
        "extra": "ignore"  # 忽略额外字段
    }

# 全局配置实例
settings = Settings()

# LLM提供商配置映射
LLM_CONFIGS = {
    LLMProvider.LOCAL_VLLM: {
        "api_key": "EMPTY",
        "base_url": "http://127.0.0.1:8081/v1",
        "model": "Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf",
        "extra_params": {
            "top_p": 0.8,
            "presence_penalty": 1.5,
            "extra_body": {
                "top_k": 20,
                "min_p": 0.0,
                "repetition_penalty": 1.0,
                "enable_thinking": False,
                "preserve_thinking": False,
            },
        },
    },
    LLMProvider.CUSTOM: {
        "api_key": "EMPTY",
        "base_url": "http://127.0.0.1:8081/v1",
        "model": "Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf",
        "extra_params": {
            "top_p": 0.8,
            "presence_penalty": 1.5,
            "extra_body": {
                "top_k": 20,
                "min_p": 0.0,
                "repetition_penalty": 1.0,
                "enable_thinking": False,
                "preserve_thinking": False,
            },
        },
    },
    LLMProvider.OPENAI: {
        "api_key": os.getenv("OPENAI_API_KEY", ""),
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-3.5-turbo"
    },
    LLMProvider.ANTHROPIC: {
        "api_key": os.getenv("ANTHROPIC_API_KEY", ""),
        "base_url": "https://api.anthropic.com/v1",
        "model": "claude-3-haiku-20240307"
    },
    LLMProvider.QWEN: {
        "api_key": os.getenv("QWEN_API_KEY", ""),
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "model": "qwen-turbo"
    }
}

def get_llm_config(provider: LLMProvider) -> Dict[str, Any]:
    """获取指定LLM提供商的配置"""
    return LLM_CONFIGS.get(provider, LLM_CONFIGS[LLMProvider.LOCAL_VLLM])

def update_llm_config(provider: LLMProvider, **kwargs) -> None:
    """更新LLM配置"""
    if provider in LLM_CONFIGS:
        LLM_CONFIGS[provider].update(kwargs)
    else:
        LLM_CONFIGS[provider] = kwargs
