"""
Google Colab Fine-tuning Script
================================

This script provides a complete workflow for fine-tuning models on Google Colab.
Supports OpenAI API fine-tuning with automatic library installation, data upload,
job creation, and status monitoring.

Author: ft-scripts
License: MIT
"""

import os
import time
import json
from typing import Optional, Dict, Any, List
from pathlib import Path


class ColabFineTuner:
    """
    A comprehensive class for managing fine-tuning jobs on Google Colab.

    Features:
    - Automatic library installation
    - Data validation and upload
    - Job creation and management
    - Real-time status monitoring
    - Error handling and retry logic
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the ColabFineTuner.

        Args:
            api_key: OpenAI API key. If not provided, will look for OPENAI_API_KEY env variable.
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = None
        self._ensure_dependencies()
        self._initialize_client()

    def _ensure_dependencies(self):
        """Install required dependencies if not already installed."""
        print("📦 Checking and installing dependencies...")

        try:
            import openai
            print("✓ openai library already installed")
        except ImportError:
            print("Installing openai library...")
            import subprocess
            subprocess.check_call(['pip', 'install', '-q', 'openai'])
            print("✓ openai installed successfully")

        try:
            import pandas
            print("✓ pandas library already installed")
        except ImportError:
            print("Installing pandas library...")
            import subprocess
            subprocess.check_call(['pip', 'install', '-q', 'pandas'])
            print("✓ pandas installed successfully")

        print("✓ All dependencies installed\n")

    def _initialize_client(self):
        """Initialize the OpenAI client."""
        if not self.api_key:
            raise ValueError(
                "API key not provided. Please set OPENAI_API_KEY environment variable "
                "or pass api_key parameter to constructor."
            )

        from openai import OpenAI
        self.client = OpenAI(api_key=self.api_key)
        print("✓ OpenAI client initialized\n")

    def validate_jsonl_file(self, file_path: str) -> bool:
        """
        Validate that the file is in proper JSONL format for fine-tuning.

        Args:
            file_path: Path to the JSONL file

        Returns:
            True if valid, raises ValueError if invalid
        """
        print(f"🔍 Validating file: {file_path}")

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if len(lines) == 0:
            raise ValueError("File is empty")

        print(f"  Found {len(lines)} lines")

        # Validate each line is valid JSON
        for i, line in enumerate(lines, 1):
            try:
                data = json.loads(line)

                # Check for required fields (OpenAI chat format)
                if 'messages' not in data:
                    raise ValueError(
                        f"Line {i}: Missing 'messages' field. "
                        "Expected format: {{'messages': [...]}}"
                    )

                # Validate messages structure
                if not isinstance(data['messages'], list):
                    raise ValueError(f"Line {i}: 'messages' must be a list")

                for msg in data['messages']:
                    if 'role' not in msg or 'content' not in msg:
                        raise ValueError(
                            f"Line {i}: Each message must have 'role' and 'content' fields"
                        )

            except json.JSONDecodeError as e:
                raise ValueError(f"Line {i}: Invalid JSON - {str(e)}")

        print("✓ File validation passed\n")
        return True

    def upload_file(self, file_path: str, purpose: str = "fine-tune") -> str:
        """
        Upload a file to OpenAI for fine-tuning.

        Args:
            file_path: Path to the file to upload
            purpose: Purpose of the file (default: "fine-tune")

        Returns:
            File ID from OpenAI
        """
        print(f"📤 Uploading file: {file_path}")

        # Validate file first
        self.validate_jsonl_file(file_path)

        # Upload file
        with open(file_path, 'rb') as f:
            response = self.client.files.create(
                file=f,
                purpose=purpose
            )

        file_id = response.id
        print(f"✓ File uploaded successfully")
        print(f"  File ID: {file_id}\n")

        return file_id

    def create_fine_tuning_job(
        self,
        training_file_id: str,
        model: str = "gpt-3.5-turbo",
        suffix: Optional[str] = None,
        hyperparameters: Optional[Dict[str, Any]] = None,
        validation_file_id: Optional[str] = None
    ) -> str:
        """
        Create a fine-tuning job.

        Args:
            training_file_id: ID of the uploaded training file
            model: Base model to fine-tune (default: "gpt-3.5-turbo")
            suffix: Custom suffix for the fine-tuned model name
            hyperparameters: Dict of hyperparameters (e.g., {"n_epochs": 3})
            validation_file_id: Optional validation file ID

        Returns:
            Fine-tuning job ID
        """
        print(f"🚀 Creating fine-tuning job...")
        print(f"  Base model: {model}")
        print(f"  Training file: {training_file_id}")

        # Prepare job parameters
        job_params = {
            "training_file": training_file_id,
            "model": model
        }

        if suffix:
            job_params["suffix"] = suffix
            print(f"  Model suffix: {suffix}")

        if hyperparameters:
            job_params["hyperparameters"] = hyperparameters
            print(f"  Hyperparameters: {hyperparameters}")

        if validation_file_id:
            job_params["validation_file"] = validation_file_id
            print(f"  Validation file: {validation_file_id}")

        # Create job
        response = self.client.fine_tuning.jobs.create(**job_params)

        job_id = response.id
        print(f"✓ Fine-tuning job created")
        print(f"  Job ID: {job_id}\n")

        return job_id

    def get_job_status(self, job_id: str) -> Dict[str, Any]:
        """
        Get the current status of a fine-tuning job.

        Args:
            job_id: Fine-tuning job ID

        Returns:
            Dict containing job status information
        """
        response = self.client.fine_tuning.jobs.retrieve(job_id)

        status_info = {
            "id": response.id,
            "status": response.status,
            "model": response.model,
            "fine_tuned_model": response.fine_tuned_model,
            "created_at": response.created_at,
            "finished_at": response.finished_at,
            "trained_tokens": getattr(response, 'trained_tokens', None),
            "error": getattr(response, 'error', None)
        }

        return status_info

    def monitor_job(
        self,
        job_id: str,
        check_interval: int = 60,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Monitor a fine-tuning job until completion.

        Args:
            job_id: Fine-tuning job ID
            check_interval: Seconds between status checks (default: 60)
            verbose: Print status updates (default: True)

        Returns:
            Final job status information
        """
        if verbose:
            print(f"👀 Monitoring job: {job_id}")
            print(f"  Checking every {check_interval} seconds...\n")

        start_time = time.time()

        while True:
            status = self.get_job_status(job_id)
            elapsed = int(time.time() - start_time)

            if verbose:
                print(f"[{elapsed}s] Status: {status['status']}")

                if status['trained_tokens']:
                    print(f"       Trained tokens: {status['trained_tokens']}")

            # Check if job is complete
            if status['status'] in ['succeeded', 'failed', 'cancelled']:
                if verbose:
                    print(f"\n✓ Job {status['status']}")

                    if status['status'] == 'succeeded':
                        print(f"  Fine-tuned model: {status['fine_tuned_model']}")
                    elif status['error']:
                        print(f"  Error: {status['error']}")

                return status

            # Wait before next check
            time.sleep(check_interval)

    def list_jobs(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        List recent fine-tuning jobs.

        Args:
            limit: Maximum number of jobs to return

        Returns:
            List of job information dicts
        """
        print(f"📋 Listing recent fine-tuning jobs (limit: {limit})\n")

        response = self.client.fine_tuning.jobs.list(limit=limit)

        jobs = []
        for job in response.data:
            job_info = {
                "id": job.id,
                "status": job.status,
                "model": job.model,
                "fine_tuned_model": job.fine_tuned_model,
                "created_at": job.created_at
            }
            jobs.append(job_info)

            print(f"Job ID: {job_info['id']}")
            print(f"  Status: {job_info['status']}")
            print(f"  Base model: {job_info['model']}")
            print(f"  Fine-tuned model: {job_info['fine_tuned_model']}")
            print()

        return jobs

    def cancel_job(self, job_id: str) -> Dict[str, Any]:
        """
        Cancel a running fine-tuning job.

        Args:
            job_id: Fine-tuning job ID

        Returns:
            Updated job status
        """
        print(f"❌ Cancelling job: {job_id}")

        response = self.client.fine_tuning.jobs.cancel(job_id)

        print(f"✓ Job cancelled")

        return self.get_job_status(job_id)


def quick_start_example():
    """
    Quick start example for Google Colab.
    Run this in a Colab cell to see a complete workflow.
    """
    print("=" * 60)
    print("Fine-Tuning Quick Start Example")
    print("=" * 60)
    print()

    # Step 1: Set up API key
    print("Step 1: Set up your API key")
    print("Run this in a Colab cell:")
    print("  import os")
    print("  os.environ['OPENAI_API_KEY'] = 'your-api-key-here'")
    print()

    # Step 2: Prepare data
    print("Step 2: Prepare your training data")
    print("Your data should be in JSONL format with this structure:")
    print(json.dumps({
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"},
            {"role": "assistant", "content": "The capital of France is Paris."}
        ]
    }, indent=2))
    print()

    # Step 3: Upload and train
    print("Step 3: Upload data and create fine-tuning job")
    print("Example code:")
    print("""
# Initialize fine-tuner
finetuner = ColabFineTuner()

# Upload training file
file_id = finetuner.upload_file('training_data.jsonl')

# Create fine-tuning job
job_id = finetuner.create_fine_tuning_job(
    training_file_id=file_id,
    model='gpt-3.5-turbo',
    suffix='my-model',
    hyperparameters={'n_epochs': 3}
)

# Monitor job until completion
final_status = finetuner.monitor_job(job_id)
    """)
    print()

    print("=" * 60)


if __name__ == "__main__":
    # Show quick start example when run directly
    quick_start_example()
