#!/usr/bin/env python3
"""
Create the initial directory/file structure for the karvand-assistant project.

Usage:
    python create_project.py
    python create_project.py --root ./my-project
    python create_project.py --root ./karvand-assistant --force

By default, existing files are preserved. Use --force to overwrite them.
"""

from __future__ import annotations

import argparse
from pathlib import Path


FILES = [
    "README.md",
    "requirements.txt",
    ".env.example",
    ".gitignore",
    "Dockerfile",
    "docker-compose.yml",
    "openapi.json",

    "config/settings.py",
    "config/models.yaml",
    "config/routes.yaml",
    "config/allowed_sources.yaml",
    "config/cache_ttl.yaml",

    "src/__init__.py",
    "src/sources/__init__.py",
    "src/sources/source_register.py",
    "src/sources/permissions.py",
    "src/sources/fixtures.py",

    "src/ingestion/__init__.py",
    "src/ingestion/crawl_sources.py",
    "src/ingestion/document_loaders.py",
    "src/ingestion/ocr_extraction.py",
    "src/ingestion/table_extraction.py",
    "src/ingestion/chunk_metadata.py",
    "src/ingestion/chunk_schema_validation.py",
    "src/ingestion/ingestion_pipeline.py",

    "src/chunking/__init__.py",
    "src/chunking/fixed_size_chunker.py",
    "src/chunking/structure_aware_chunker.py",

    "src/embeddings/__init__.py",
    "src/embeddings/embedding_models.py",

    "src/vectorstore/__init__.py",
    "src/vectorstore/qdrant_collections.py",
    "src/vectorstore/qdrant_indexer.py",

    "src/retrieval/__init__.py",
    "src/retrieval/vector_search.py",
    "src/retrieval/bm25_search.py",
    "src/retrieval/hybrid_search.py",
    "src/retrieval/query_rewriting.py",
    "src/retrieval/sql_retrieval.py",

    "src/reranking/__init__.py",
    "src/reranking/cross_encoder_reranker.py",
    "src/reranking/llm_reranker.py",

    "src/routing/__init__.py",
    "src/routing/route_labels.py",
    "src/routing/rule_based_router.py",
    "src/routing/jev_router.py",
    "src/routing/llm_router.py",

    "src/generation/__init__.py",
    "src/generation/llm_client.py",
    "src/generation/prompt_loader.py",
    "src/generation/rag_answerer.py",
    "src/generation/citation_checker.py",
    "src/generation/refusal_policy.py",

    "src/tools/__init__.py",
    "src/tools/rate_extractor.py",
    "src/tools/rate_quote.py",
    "src/tools/gold_calculator.py",
    "src/tools/divar_search.py",
    "src/tools/gmail_draft.py",

    "src/mcp/__init__.py",
    "src/mcp/mcp_server.py",
    "src/mcp/tool_host.py",
    "src/mcp/divar_mcp_client.py",
    "src/mcp/gmail_mcp_client.py",

    "src/security/__init__.py",
    "src/security/untrusted_context.py",
    "src/security/sensitive_data_redaction.py",
    "src/security/tool_authorization.py",

    "src/cache/__init__.py",
    "src/cache/cache_keys.py",
    "src/cache/ttl_policy.py",
    "src/cache/cache_store.py",

    "src/orchestration/__init__.py",
    "src/orchestration/chat_pipeline.py",

    "src/evaluation/__init__.py",
    "src/evaluation/benchmark_loader.py",
    "src/evaluation/routing_metrics.py",
    "src/evaluation/retrieval_metrics.py",
    "src/evaluation/answer_metrics.py",
    "src/evaluation/llm_judge.py",
    "src/evaluation/latency_cost.py",
    "src/evaluation/report_writer.py",

    "src/api/__init__.py",
    "src/api/main.py",
    "src/api/request_response_schemas.py",
    "src/api/chat_routes.py",
    "src/api/quote_routes.py",
    "src/api/calculate_routes.py",
    "src/api/divar_routes.py",
    "src/api/email_draft_routes.py",
    "src/api/health_routes.py",

    "prompts/system-v1.md",
    "prompts/system-v2.md",
    "prompts/llm-judge-v1.md",

    "schemas/mcp/quote-request.schema.json",
    "schemas/mcp/quote-response.schema.json",
    "schemas/mcp/calculate-request.schema.json",
    "schemas/mcp/calculate-response.schema.json",
    "schemas/mcp/divar-search-request.schema.json",
    "schemas/mcp/divar-search-response.schema.json",
    "schemas/mcp/gmail-draft-request.schema.json",
    "schemas/mcp/gmail-draft-response.schema.json",

    "data/processed/phase0-vector-kb.sample.jsonl",
    "data/processed/chunks.sample.jsonl",
    "data/processed/chunks.jsonl",
    "data/benchmark/benchmark_v1.jsonl",

    "notebooks/00_feasibility_and_sources.ipynb",
    "notebooks/01_router_comparison.ipynb",
    "notebooks/02_ingestion_and_chunking.ipynb",
    "notebooks/03_baseline_rag.ipynb",
    "notebooks/04_rag_experiments.ipynb",
    "notebooks/05_tools_and_mcp.ipynb",
    "notebooks/06_cache_api_and_load.ipynb",
    "notebooks/07_final_evaluation.ipynb",

    "reports/traces/runs.jsonl",

    "docs/PROJECT_PLAN.md",
    "docs/ARCHITECTURE.md",
    "docs/MODEL_SELECTION.md",

    "images/architecture.svg",
    "images/architecture.mmd",

    "tests/test_routing.py",
    "tests/test_tools_and_calculator.py",
    "tests/test_chunk_schema.py",
    "tests/test_safety_rules.py",
    "tests/test_api_endpoints.py",
]

DIRECTORIES = [
    "data/raw",
    "data/fixtures",
    "reports",
]


def create_project(root: Path, force: bool = False) -> None:
    """Create all project directories and files beneath root."""
    root.mkdir(parents=True, exist_ok=True)

    for directory in DIRECTORIES:
        (root / directory).mkdir(parents=True, exist_ok=True)

    created = 0
    preserved = 0
    overwritten = 0

    for relative_path in FILES:
        file_path = root / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)

        if file_path.exists() and not force:
            preserved += 1
            continue

        # Give Python package initializers a short useful module docstring.
        if relative_path.endswith("__init__.py"):
            content = '"""Package initializer."""\n'
        elif relative_path == "openapi.json":
            content = "{}\n"
        elif relative_path.endswith(".schema.json"):
            content = '{\n  "$schema": "https://json-schema.org/draft/2020-12/schema"\n}\n'
        elif relative_path.endswith(".yaml") or relative_path == ".env.example":
            content = "# TODO: Add configuration values.\n"
        elif relative_path == ".gitignore":
            content = (
                ".env\n"
                "__pycache__/\n"
                "*.py[cod]\n"
                ".pytest_cache/\n"
                ".venv/\n"
                "venv/\n"
                ".ipynb_checkpoints/\n"
                "data/raw/*\n"
                "data/processed/*\n"
                "!data/processed/*.sample.jsonl\n"
                "qdrant_storage/\n"
            )
        elif relative_path == "README.md":
            content = "# Karvand Assistant\n\nProject workspace.\n"
        else:
            content = ""

        existed = file_path.exists()
        file_path.write_text(content, encoding="utf-8")
        if existed:
            overwritten += 1
        else:
            created += 1

    print(f"Project structure ready: {root.resolve()}")
    print(f"Files created: {created}")
    print(f"Existing files preserved: {preserved}")
    print(f"Files overwritten: {overwritten}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create the karvand-assistant project structure."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("karvand-assistant"),
        help="Project directory (default: ./karvand-assistant)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite files that already exist.",
    )
    args = parser.parse_args()
    create_project(args.root, force=args.force)


if __name__ == "__main__":
    main()
