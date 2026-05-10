# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Environment Setup
```bash
pip install -r requirements.txt
cp .env.example .env  # 复制并配置环境变量
```

### Running the Applications

#### 新版本（推荐）
```bash
# 启动API服务器
python main.py server

# 单条分类
python main.py single "软件工程师" -c "科技公司" -t "risk_assessment"

# 批量处理文件
python main.py batch input.xlsx output.xlsx -t "risk_assessment"

# 列出可用任务
python main.py tasks

# 测试LLM连接
python main.py test
```

#### 旧版本（已归档到archive/）
```bash
# 旧版命令行工具
python archive/batch_risk_classifier.py input.xlsx output.xlsx

# 旧版GUI
python archive/gui_classifier.py

# 原型notebook
jupyter notebook archive/risk_classify.ipynb
```

### API服务
```bash
# 启动开发服务器
uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000

# 访问API文档
# http://localhost:8010/docs
```

## System Architecture v2.0

### 新的模块化架构
The system has been completely refactored into a modular, microservices-ready architecture:

1. **API Layer** (`src/api/`): FastAPI-based REST API
2. **Core Logic** (`src/core/`): Universal classifier and batch processor
3. **LLM Integration** (`src/llm/`): Multi-provider LLM client with pluggable providers
4. **Prompt Management** (`src/prompts/`): Template-based prompt system supporting multiple classification tasks
5. **Configuration** (`config/`): Centralized settings management
6. **Archive** (`archive/`): Original prototype and legacy code

### Multi-Classification Support
The system now supports multiple classification tasks:
- **Risk Assessment**: 6-tier occupational risk classification (1-6类)
- **Industry Classification**: 20-category industry classification (A-T类)
- **Skill Analysis**: 5-level skill requirement analysis (初级-管理级)
- **Custom Tasks**: User-defined classification templates

### LLM Provider Support
- **Local vLLM**: Default local deployment
- **OpenAI**: GPT models via API
- **Qwen/通义千问**: Alibaba's LLM service
- **Custom Providers**: HTTP API compatible services
- **Runtime Switching**: Change providers without restart

## Key Implementation Details

### Core Classes (v2.0)
- **`UniversalClassifier`**: Multi-task classification engine
- **`BatchProcessor`**: Async/sync batch processing with progress tracking
- **`LLMClient`**: Universal LLM interface with provider abstraction
- **`PromptManager`**: Template-based prompt management system

### API Endpoints
- `POST /api/v1/classification/single`: Single job classification
- `POST /api/v1/classification/batch`: Batch classification
- `POST /api/v1/file/upload`: File upload and processing
- `GET /api/v1/file/status/{task_id}`: Processing status
- `GET /api/v1/templates`: List available templates
- `POST /api/v1/templates/custom`: Create custom templates
- `GET /api/v1/llm/config`: Get LLM configuration
- `POST /api/v1/llm/config`: Update LLM configuration

### Async Processing Architecture
- **FastAPI Background Tasks**: File processing in background
- **Concurrent Processing**: Configurable concurrency for batch operations
- **Progress Tracking**: Real-time progress updates for long-running tasks
- **Error Recovery**: Individual item failures don't stop batch processing

### Configuration Management
- **Environment Variables**: `.env` file support with `CLASSIFIER_` prefix
- **Runtime Configuration**: API endpoints for dynamic configuration
- **Multi-Provider Setup**: Easy switching between LLM providers
- **File Storage**: Configurable upload/output directories

## Data Structure

### API Request/Response Models
All API endpoints use Pydantic models for validation:

```python
# Single classification request
{
    "job_title": "软件工程师",
    "company_name": "科技公司",
    "task_type": "risk_assessment"
}

# Response format
{
    "success": true,
    "result": {
        "classification": "1类",
        "reason": "办公室工作，无高风险环境接触",
        "processing_time": 0.5
    }
}
```

### Training Data (Archive)
- Original JSONL datasets moved to `archive/`
- New system supports runtime prompt template creation
- Templates stored in prompt manager, not files

## Prompt Engineering v2.0

### Template System
- **Modular Templates**: Each classification task has its own template class
- **Dynamic Creation**: Custom templates can be created via API
- **Consistent Interface**: All templates implement same base interface
- **Output Parsing**: Automatic response parsing with fallback handling

### Multi-Task Templates
1. **RiskAssessmentPrompt**: Original 6-tier risk classification
2. **IndustryClassificationPrompt**: 20-category industry classification
3. **SkillAnalysisPrompt**: 5-level skill requirement analysis
4. **CustomPromptTemplate**: User-defined classification tasks

### Template Structure
Each template includes:
- System prompt with task definition
- Classification levels with descriptions
- Output format specifications
- Response parsing logic

## Configuration Notes

### Environment Variables
```bash
# Core settings
CLASSIFIER_LLM_PROVIDER=local_vllm|openai|qwen|custom
CLASSIFIER_LLM_BASE_URL=http://localhost:8000/v1
CLASSIFIER_LLM_MODEL=model_name

# API keys for external providers
OPENAI_API_KEY=your_key
QWEN_API_KEY=your_key
```

### Development vs Production
- Development: Set `CLASSIFIER_DEBUG=true` for detailed error messages
- Production: Use environment variables for sensitive configuration
- File Processing: Configure `CLASSIFIER_UPLOAD_PATH` and `CLASSIFIER_OUTPUT_PATH`

### Performance Tuning
- Batch processing: Adjust `max_concurrent` parameter
- API rate limiting: Built-in 0.1s delay between requests
- File size limits: Configurable via `CLASSIFIER_MAX_FILE_SIZE`
