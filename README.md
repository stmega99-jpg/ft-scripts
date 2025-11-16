# ft-scripts - Fine-Tuning Scripts for Google Colab

[English](#english) | [日本語](#japanese)

---

## <a name="english"></a>English

### Overview

**ft-scripts** is a comprehensive toolkit for running fine-tuning jobs on Google Colab. It provides an easy-to-use Python script with automatic dependency management, data validation, job creation, and real-time monitoring.

### Features

- ✅ **Automatic Dependency Installation** - No manual setup required
- ✅ **Data Validation** - Ensures your training data is in the correct format
- ✅ **File Upload** - Seamlessly upload training data to OpenAI
- ✅ **Job Management** - Create, monitor, and cancel fine-tuning jobs
- ✅ **Real-time Monitoring** - Track job progress with automatic status updates
- ✅ **Error Handling** - Comprehensive error messages and validation
- ✅ **Sample Data Included** - Get started immediately with example datasets

### Quick Start

#### Option 1: Use the Example Notebook (Recommended)

1. Download the notebook: [`examples/colab_finetuning_example.ipynb`](examples/colab_finetuning_example.ipynb)
2. Upload it to [Google Colab](https://colab.research.google.com/)
3. Follow the step-by-step instructions in the notebook

#### Option 2: Manual Setup

1. **Download the script in Colab:**

```python
!wget -q https://raw.githubusercontent.com/stmega99-jpg/ft-scripts/main/src/colab_finetuning.py
```

2. **Set up your API key:**

```python
import os
os.environ['OPENAI_API_KEY'] = 'your-api-key-here'
```

3. **Initialize and run:**

```python
from colab_finetuning import ColabFineTuner

# Initialize (automatically installs dependencies)
finetuner = ColabFineTuner()

# Upload training data
file_id = finetuner.upload_file('training_data.jsonl')

# Create fine-tuning job
job_id = finetuner.create_fine_tuning_job(
    training_file_id=file_id,
    model='gpt-3.5-turbo',
    suffix='my-model',
    hyperparameters={'n_epochs': 3}
)

# Monitor until completion
final_status = finetuner.monitor_job(job_id)
```

### Data Format

Your training data must be in JSONL format (one JSON object per line):

```json
{"messages": [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What is AI?"}, {"role": "assistant", "content": "AI stands for Artificial Intelligence..."}]}
{"messages": [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What is ML?"}, {"role": "assistant", "content": "ML stands for Machine Learning..."}]}
```

### Requirements

- OpenAI API key
- Google Colab account (free tier works)
- Training data in JSONL format (minimum 10 examples recommended)

### Project Structure

```
ft-scripts/
├── src/
│   └── colab_finetuning.py       # Main fine-tuning script
├── examples/
│   └── colab_finetuning_example.ipynb  # Complete example notebook
├── data/
│   ├── sample_training_data.jsonl      # Japanese sample data
│   └── sample_training_data_en.jsonl   # English sample data
├── CLAUDE.md                      # AI assistant guide
└── README.md                      # This file
```

### API Reference

#### `ColabFineTuner` Class

**Initialization:**
```python
finetuner = ColabFineTuner(api_key='your-api-key')
```

**Methods:**

- `upload_file(file_path, purpose='fine-tune')` - Upload training data
- `create_fine_tuning_job(training_file_id, model, suffix, hyperparameters, validation_file_id)` - Create job
- `get_job_status(job_id)` - Get current status
- `monitor_job(job_id, check_interval, verbose)` - Monitor until completion
- `list_jobs(limit)` - List recent jobs
- `cancel_job(job_id)` - Cancel a running job

### Supported Models

- `gpt-3.5-turbo` (default)
- `gpt-4o-mini-2024-07-18`
- `gpt-4` (if available in your account)
- Other OpenAI fine-tunable models

### Troubleshooting

**API Key Error:**
- Ensure `OPENAI_API_KEY` is set correctly
- Check your API key is valid at [OpenAI Platform](https://platform.openai.com/)

**Data Format Error:**
- Validate your JSONL file format
- Each line must be valid JSON
- Required fields: `messages` array with `role` and `content`

**Quota Error:**
- Check your OpenAI account usage limits
- Verify billing is set up

### Examples

See the [`data/`](data/) folder for sample training data in both English and Japanese.

### Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

### License

MIT License

### Resources

- [OpenAI Fine-tuning Guide](https://platform.openai.com/docs/guides/fine-tuning)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference/fine-tuning)
- [Google Colab](https://colab.research.google.com/)

---

## <a name="japanese"></a>日本語

### 概要

**ft-scripts** は、Google Colab上でファインチューニングジョブを実行するための包括的なツールキットです。自動依存関係管理、データ検証、ジョブ作成、リアルタイム監視機能を備えた使いやすいPythonスクリプトを提供します。

### 機能

- ✅ **自動依存関係インストール** - 手動セットアップ不要
- ✅ **データ検証** - トレーニングデータが正しい形式であることを保証
- ✅ **ファイルアップロード** - OpenAIへのトレーニングデータのシームレスなアップロード
- ✅ **ジョブ管理** - ファインチューニングジョブの作成、監視、キャンセル
- ✅ **リアルタイム監視** - 自動ステータス更新によるジョブ進捗追跡
- ✅ **エラーハンドリング** - 包括的なエラーメッセージと検証
- ✅ **サンプルデータ付属** - サンプルデータセットですぐに開始可能

### クイックスタート

#### オプション1: サンプルノートブックを使用（推奨）

1. ノートブックをダウンロード: [`examples/colab_finetuning_example.ipynb`](examples/colab_finetuning_example.ipynb)
2. [Google Colab](https://colab.research.google.com/)にアップロード
3. ノートブック内のステップバイステップの手順に従う

#### オプション2: 手動セットアップ

1. **Colabでスクリプトをダウンロード:**

```python
!wget -q https://raw.githubusercontent.com/stmega99-jpg/ft-scripts/main/src/colab_finetuning.py
```

2. **APIキーを設定:**

```python
import os
os.environ['OPENAI_API_KEY'] = 'your-api-key-here'
```

3. **初期化して実行:**

```python
from colab_finetuning import ColabFineTuner

# 初期化（自動的に依存関係をインストール）
finetuner = ColabFineTuner()

# トレーニングデータをアップロード
file_id = finetuner.upload_file('training_data.jsonl')

# ファインチューニングジョブを作成
job_id = finetuner.create_fine_tuning_job(
    training_file_id=file_id,
    model='gpt-3.5-turbo',
    suffix='my-model',
    hyperparameters={'n_epochs': 3}
)

# 完了まで監視
final_status = finetuner.monitor_job(job_id)
```

### データ形式

トレーニングデータはJSONL形式（1行に1つのJSONオブジェクト）である必要があります:

```json
{"messages": [{"role": "system", "content": "あなたは親切なアシスタントです。"}, {"role": "user", "content": "AIとは?"}, {"role": "assistant", "content": "AIは人工知能の略です..."}]}
{"messages": [{"role": "system", "content": "あなたは親切なアシスタントです。"}, {"role": "user", "content": "MLとは?"}, {"role": "assistant", "content": "MLは機械学習の略です..."}]}
```

### 必要要件

- OpenAI APIキー
- Google Colabアカウント（無料版で動作）
- JSONL形式のトレーニングデータ（最低10例を推奨）

### プロジェクト構成

```
ft-scripts/
├── src/
│   └── colab_finetuning.py       # メインファインチューニングスクリプト
├── examples/
│   └── colab_finetuning_example.ipynb  # 完全なサンプルノートブック
├── data/
│   ├── sample_training_data.jsonl      # 日本語サンプルデータ
│   └── sample_training_data_en.jsonl   # 英語サンプルデータ
├── CLAUDE.md                      # AIアシスタントガイド
└── README.md                      # このファイル
```

### APIリファレンス

#### `ColabFineTuner` クラス

**初期化:**
```python
finetuner = ColabFineTuner(api_key='your-api-key')
```

**メソッド:**

- `upload_file(file_path, purpose='fine-tune')` - トレーニングデータをアップロード
- `create_fine_tuning_job(training_file_id, model, suffix, hyperparameters, validation_file_id)` - ジョブを作成
- `get_job_status(job_id)` - 現在のステータスを取得
- `monitor_job(job_id, check_interval, verbose)` - 完了まで監視
- `list_jobs(limit)` - 最近のジョブを一覧表示
- `cancel_job(job_id)` - 実行中のジョブをキャンセル

### サポートされているモデル

- `gpt-3.5-turbo`（デフォルト）
- `gpt-4o-mini-2024-07-18`
- `gpt-4`（アカウントで利用可能な場合）
- その他のOpenAIファインチューン可能モデル

### トラブルシューティング

**APIキーエラー:**
- `OPENAI_API_KEY`が正しく設定されているか確認
- [OpenAI Platform](https://platform.openai.com/)でAPIキーが有効か確認

**データ形式エラー:**
- JSONLファイル形式を検証
- 各行が有効なJSONである必要があります
- 必須フィールド: `role`と`content`を含む`messages`配列

**クォータエラー:**
- OpenAIアカウントの使用制限を確認
- 請求設定が完了しているか確認

### サンプル

英語と日本語のサンプルトレーニングデータについては、[`data/`](data/)フォルダを参照してください。

### コントリビューション

コントリビューションを歓迎します！issueやpull requestをお気軽に送信してください。

### ライセンス

MIT License

### リソース

- [OpenAI ファインチューニングガイド](https://platform.openai.com/docs/guides/fine-tuning)
- [OpenAI APIリファレンス](https://platform.openai.com/docs/api-reference/fine-tuning)
- [Google Colab](https://colab.research.google.com/)

---

## Author

**ft-scripts**
Repository: [stmega99-jpg/ft-scripts](https://github.com/stmega99-jpg/ft-scripts)

## Support

For issues, questions, or contributions, please visit the [GitHub repository](https://github.com/stmega99-jpg/ft-scripts).
